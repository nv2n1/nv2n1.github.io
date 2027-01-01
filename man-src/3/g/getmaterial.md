---
title: "GetMaterial(3)"
name: "getmaterial"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getmaterial/"
description: "vpGetMaterial – get material properties"
---

<p>vpGetMaterial – get material properties</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpGetMaterial(vpc, material, property, surface_side, r_ptr, g_ptr, b_ptr)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>material;</i></dd> 
 
<dd>int <i>property;</i></dd> 
 
<dd>int <i>surface_side;</i></dd> 
 
<dd>double *<i>r_ptr,</i> *<i>g_ptr,</i> *<i>b_ptr;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>material</i></dt> 
<dd>A constant specifying a particular material number (VP_MATERIAL0, VP_MATERIAL1, ..., VP_MATERIAL5).</dd> 
<dt><i>property</i></dt> 
<dd>A constant specifying one material property (VP_AMBIENT, VP_DIFFUSE, VP_SPECULAR or VP_SHINYNESS).</dd> 
<dt><i>surface_side</i></dt> 
<dd>A constant specifying one side of the material surface (VP_EXTERIOR or VP_INTERIOR).</dd> 
<dt><i>r_ptr, g_ptr, b_ptr</i></dt> 
<dd>Locations to store the RGB components of the color associated with the property. For VP_SHINYNESS, <i>g_ptr</i> and <i>b_ptr</i> are not used.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpGetMaterial</b> is used to get the properties of a material type. The arguments are exactly analogous to <b>vpSetMaterial</b> except that the <i>surface_side</i> argument may not be VP_BOTH_SIDES, and the final three arguments are pointers to locations for storing the material properties.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return values are possible:</p>
<dl> 
<dt>VPERROR_BAD_VALUE</dt> 
<dd>The material number is invalid.</dd> 
<dt>VPERROR_BAD_OPTION</dt> 
<dd>Either the <i>surface_side</i> or <i>property</i> arguments are invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpsetmaterial/">vpSetMaterial</a>(3)</p>
