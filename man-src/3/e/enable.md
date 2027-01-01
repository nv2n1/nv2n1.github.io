---
title: "Enable(3)"
name: "enable"
section: "3"
letter: "e"
url: "/docs/linux/man/3-enable/"
description: "vpEnable – enable or disable options"
---

<p>vpEnable – enable or disable options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpEnable(vpc, option, value)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>option;</i></dd> 
 
<dd>int <i>value;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>option</i></dt> 
<dd>Constant that specifies the option to be adjusted.</dd> 
<dt><i>value</i></dt> 
<dd>New value for the option (boolean: 0 or 1).</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpEnable</b> is used to enable or disable boolean options in a rendering context. If the <i>value</i> option is 0 then the option is disabled; otherwise it is enabled. The following list summarizes all available options:</p>
<dl> 
<dt>VP_LIGHT0</dt> 
 
<dt>VP_LIGHT1</dt> 
 
<dt>VP_LIGHT2</dt> 
 
<dt>VP_LIGHT3</dt> 
 
<dt>VP_LIGHT4</dt> 
 
<dt>VP_LIGHT5</dt> 
<dd>Enable the corresponding light source (see <a href="/docs/linux/man/3-vpsetlight/">vpSetLight</a>(3)). Default: VP_LIGHT0 is enabled, and all others are disabled.</dd> 
<dt>VP_LIGHT_BOTH_SIDES</dt> 
<dd>Enable two-sided lighting (see <a href="/docs/linux/man/3-vpsetlight/">vpSetLight</a>(3)). Default: disabled</dd> 
<dt>VP_REVERSE_SURFACE_SIDES</dt> 
<dd>Reverse the definition of interior and exterior surfaces (see <a href="/docs/linux/man/3-vpsetmaterial/">vpSetMaterial</a>(3)). Default: disabled</dd> 
<dt>VP_DEPTH_CUE</dt> 
<dd>Enable depth cueing (see <a href="/docs/linux/man/3-vpsetdepthcueing/">vpSetDepthCueing</a>(3)). Default: disabled</dd> 
<dt>VP_VIEW_X_AXIS</dt> 
 
<dt>VP_VIEW_Y_AXIS</dt> 
 
<dt>VP_VIEW_Z_AXIS</dt> 
<dd>Enable computing a preclassified volume for the corresponding major viewing axis (see <a href="/docs/linux/man/3-vpclassifyvolume/">vpClassifyVolume</a>(3)). Default: enabled</dd> 
<dt>VP_SHADOW</dt> 
<dd>Enable rendering shadows (see <a href="/docs/linux/man/3-vpsetshadowlookupshader/">vpSetShadowLookupShader</a>(3)). Default: disabled</dd> 
<dt>VP_CLAMP_SHADE_TABLE</dt> 
<dd>Enable clamping the color components in a shade table to the range 0.0-255.0. This option affects vpShadeTable(). Default: enabled</dd>
</dl> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return value is possible:</p>
<dl> 
<dt>VPERROR_BAD_VALUE</dt> 
<dd>The <i>option</i> argument is invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3)</p>
