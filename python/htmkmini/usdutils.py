from pxr import Usd, UsdRender, Sdf

import fnmatch


def createrendervar(stage, varname, sourcetype='raw', sourcename='color',
                    aovname=None,
                    datatype='color3h', link=True,
                    productpath='/Render/Products/renderproduct'):
    # 1. legalize varname

    # 2. Define the RenderVar prim (typically placed under /Render/Vars)
    varpath = "/Render/Products/Vars/%s" % varname
    rendervar = UsdRender.Var.Define(stage, varpath)

    # 3. Set standard attributes
    rendervar.CreateDataTypeAttr().Set(datatype)
    rendervar.CreateSourceNameAttr().Set(sourcename)       # Renderer-specific AOV/channel name
    rendervar.CreateSourceTypeAttr().Set(sourcetype)      # 'raw', 'primvar', 'lpe', etc.

    # 4. (Optional) Add renderer-specific custom attributes (e.g., for Karma/Houdini or Arnold)
    if not aovname:
        aovname = varname
    prim = rendervar.GetPrim()
    prim.CreateAttribute("driver:parameters:aov:name", Sdf.ValueTypeNames.String).Set(aovname)
    prim.ApplyAPI('HuskRenderVarAPI')

    # 5. Link it to a RenderProduct (so the renderer actually outputs it)
    # linkrendervartoproduct(stage, varpath, productpath)

    return rendervar


def linkrendervartoproduct(stage, rendervarpath, productpath='/Render/Products/renderproduct'):
    product = stage.GetObjectAtPath(productpath + '.orderedVars')
    if not product:
        product = UsdRender.Product.Define(stage, "/Render/Products/renderproduct")
        product.CreateOrderedVarsRel()  # .AddTarget(render_var.GetPath())
        product = stage.GetObjectAtPath(productpath + '.orderedVars')
    product.AddTarget(rendervarpath)
    return product.GetTargets()


def collectlighttags(stage):
    tags = collectarnoldlighttags(stage)
    tags.extend(collectkarmalighttags(stage))
    return tags


def collectkarmalighttags(stage):
    tags = []
    for prim in stage.TraverseAll():
        if fnmatch.fnmatch(prim.GetTypeName(), '*Light*'):  # or fnmatch.fnmatch(prim.GetTypeName(), '*DomeLight*'):
            p = prim.GetProperty('inputs:karma:light:lpetag')
            if p:
                tag = p.Get()
                if tag and tag != '' and tag not in tags:
                    tags.append(tag)
    return tags


def collectarnoldlighttags(stage):
    tags = []
    for prim in stage.TraverseAll():
        if fnmatch.fnmatch(prim.GetTypeName(), '*Light*'):  # or fnmatch.fnmatch(prim.GetTypeName(), '*DomeLight*'):
            p = prim.GetProperty('primvars:arnold:aov')
            if p:
                tag = p.Get()
                if tag and tag != '' and tag not in tags:
                    tags.append(tag)
    return tags


def listvars(stage, prim='/Render/Products/Vars'):
    v = stage.GetPrimAtPath(prim)
    return [i.GetName() for i in v.GetAllChildren() if i.GetTypeName() == 'RenderVar']


def createvarsfortags(stage, renderer='karma', skipexisting=True):
    if renderer == 'karma':
        tags = collectkarmalighttags(stage)
    elif renderer == 'arnold':
        tags = collectarnoldlighttags(stage)
    else:
        return
    tags.sort()
    definedvars = listvars(stage)
    for tag in tags:
        primname = tag
        if not primname.startswith('light_group_'):
            primname = 'light_group_' + primname
        if skipexisting and primname in definedvars:
            # print('Skipping existing %s aov' % primname)
            continue
        rendervar = createrendervar(stage, primname,
                                    sourcetype='lpe',
                                    aovname=primname,
                                    sourcename="C.*<L.'%s'>" % tag)
        linkrendervartoproduct(stage, rendervar.GetPath())

