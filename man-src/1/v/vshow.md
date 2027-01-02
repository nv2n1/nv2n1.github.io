---
title: "vshow(1)"
name: "vshow"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vshow/"
description: "vshow – dumps HDF vsets info from hdf file"
---

<p>vshow – dumps HDF vsets info from hdf file</p> <h2>SYNOPSIS</h2>
<pre><code>vshow hdf-file [+|-[n]]</code></pre><h2>DESCRIPTION</h2>
<p><b>vshow</b> displays information about either one vdata object in an HDF file, or all vdata objects in the file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>+</b></dt> 
<dd>gives full dump of all vdatas.</dd> 
<dt><b>-</b></dt> 
<dd>Gives full dump of all vdatas one record per line.</dd> 
<dt><b>+</b><i>n</i></dt> 
<dd>gives full dump of vdata with id <i>n</i>.</dd> 
<dt><b>-</b><i>n</i></dt> 
<dd>gives full dump of vdata with id <i>n</i> with one record per line.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hdf</b>(5)</p>
