---
title: "vmake(1)"
name: "vmake"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vmake/"
description: "vmake – display vdata information about objects in an HDF file"
---

<p>vmake – display vdata information about objects in an HDF file</p> <h2>SYNOPSIS</h2>
<pre><code>vmake hdf-file [+|+vdata-id]</code></pre><h2>DESCRIPTION</h2>
<p><b>vmake</b> displays information about either one vdata object in an HDF file, or all Vdata objects in the file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>+</b></dt> 
<dd>Display information about all Vdata objects in the HDF file.</dd> 
<dt><b>+</b><i>vdata-id</i></dt> 
<dd>One Vdata. Display information about the Vdata object corresponding to the specified vdata id.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Information about all of the Vdata objects in the HDF file named &quot;image012.hdf&quot; must be examined. The following command will display this information:</p>
<pre>        vshow image012.hdf +</pre> <h2>SEE ALSO</h2>
<p><b>hdfls</b>(1), <b>hdp</b>(1), <b>hdfed</b>(1), <b>hdf</b>(5).</p>
