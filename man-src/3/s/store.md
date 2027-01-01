---
title: "Store(3)"
name: "store"
section: "3"
letter: "s"
url: "/docs/linux/man/3-store/"
description: "vpStoreRawVolume, vpStoreMinMaxOctree, vpStoreClassifiedVolume, vpStoreContext – store volume data structures to a file"
---

<p>vpStoreRawVolume, vpStoreMinMaxOctree, vpStoreClassifiedVolume, vpStoreContext – store volume data structures to a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpStoreRawVolume(vpc, fd)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>fd;</i>  </dd>
</dl><p>vpResult</p><pre><code>vpStoreMinMaxOctree(vpc, fd)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>fd;</i>  </dd>
</dl><p>vpResult</p><pre><code>vpStoreClassifiedVolume(vpc, fd)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>fd;</i>  </dd>
</dl><p>vpResult</p><pre><code>vpStoreContext(vpc, fd)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>fd;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>fd</i></dt> 
<dd>File descriptor from <b><a href="/docs/linux/man/2-open/">open</a></b>(2), open for writing.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These functions are used to store volume data structures from a rendering context into files in the format read by the VolPack file reading routines (see <a href="/docs/linux/man/3-vploadrawvolume/">vpLoadRawVolume</a>(3)).</p>
<p><b>vpStoreRawVolume</b> creates a 3D voxel array file. The file includes information about the size of the volume and the layout of the voxels as well as the volume data itself.</p>
<p><b>vpStoreMinMaxOctree</b> creates a min-max octree file. The file includes information about the size of the volume and the layout of the voxels as well as the octree itself.</p>
<p><b>vpStoreClassifiedVolume</b> creates a preclassified volume data file. The file includes information about the size of the volume and the layout of the voxels as well as the volume data itself.</p>
<p><b>vpStoreContext</b> creates a rendering context file. The file includes all rendering parameters except volume data and callback functions. The contents of any lookup tables for shading and classification are also stored.</p>
<p>The function used to write data to the files can be set by calling <b>vpSetCallback</b> with the VP_WRITE_FUNC option. This could be used to implement a file-compression system, for example.</p> <h2>STATE VARIABLES</h2>
<p>The current file I/O parameters can be retrieved with the following state variable codes (see <a href="/docs/linux/man/3-vpgeti/">vpGeti</a>(3)): VP_WRITE_FUNC.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return values are possible:</p>
<dl> 
<dt>VPERROR_IO</dt> 
<dd>The file writing function returned an error value (in which case the external variable <b>errno</b> should contain an operating-system specific error code), or the file system is full.</dd> 
<dt>VPERROR_BAD_VOLUME</dt> 
<dd>The volume dimensions are invalid, or there is no voxel data in the context.</dd> 
<dt>VPERROR_BAD_SIZE</dt> 
<dd>There is no min-max octree in the volume (<b>vpStoreMinMaxOctree</b> only).</dd> 
<dt>VPERROR_BAD_VOXEL</dt> 
<dd>The voxel fields in the rendering context have not been properly defined.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vploadrawvolume/">vpLoadRawVolume</a>(3)</p>
