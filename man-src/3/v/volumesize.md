---
title: "VolumeSize(3)"
name: "volumesize"
section: "3"
letter: "v"
url: "/docs/linux/man/3-volumesize/"
description: "vpSetVolumeSize – define the dimensions of a volume"
---

<p>vpSetVolumeSize – define the dimensions of a volume</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpSetVolumeSize(vpc, xlen, ylen, zlen)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>xlen, ylen, zlen;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>xlen</i></dt> 
<dd>Size of first dimension of the volume in voxels.</dd> 
<dt><i>ylen</i></dt> 
<dd>Size of the second dimension of the volume in voxels.</dd> 
<dt><i>zlen</i></dt> 
<dd>Size of the third dimension of the volume in voxels.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpSetVolumeSize</b> is used to define the dimensions of a volume. It must be called before volume data is loaded into a rendering context. Any existing precomputed volume data structures in the context are destroyed.</p> <h2>STATE VARIABLES</h2>
<p>The current volume dimensions may be retrieved with the following state variable codes (see <a href="/docs/linux/man/3-vpgeti/">vpGeti</a>(3)): VP_XLEN, VP_YLEN, VP_ZLEN.</p> <h2>ERRORS</h2>
<p>The return value is always VP_OK.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3)</p>
