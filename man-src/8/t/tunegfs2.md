---
title: "tunegfs2(8)"
name: "tunegfs2"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tunegfs2/"
description: "tunegfs2 – View and manipulate gfs2 superblocks"
---

<p>tunegfs2 – View and manipulate gfs2 superblocks</p>
 <h2>SYNOPSIS</h2>
<pre><code>tunegfs2 [OPTIONS] /dev/blockdevice</code></pre><h2>DESCRIPTION</h2>
<p>tunegfs2 allows viewing and manipulating the values contained in a GFS or GFS2 superblock. It is able to modify the <i>UUID</i> (on GFS2 only), <i>label</i>, <i>lockproto</i> and <i>locktable</i>.</p>
<p>The values in the GFS2 superblock are read only on mount. Any changes on a live filesystem will not take effect until the next time it is mounted. Making changes on a live filesystem is not recommended for this reason.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd> <p>Prints out usage information for this command.</p>  </dd> 
<dt><b>-l</b></dt> 
<dd> <p>List contents of the filesystem superblock. Includes the current values of the parameters that can be set by this program.</p>  </dd> 
<dt><b>-L</b> <i>&lt;label&gt;</i></dt> 
<dd> <p>Change the filesystem label. Note that the GFS2 filesystem label is also the locktable name.</p>  </dd> 
<dt><b>-o</b> <i>[lockproto=&lt;proto&gt;]</i> <i>[locktable=&lt;table&gt;]</i></dt> 
<dd> <p>Set mount options. Currently supported options include lockproto and locktable</p>  </dd> 
<dt><b>-U</b> <i>&lt;uuid&gt;</i></dt> 
<dd> <p>Set the filesystem UUID</p>  </dd> 
<dt><b>-V</b></dt> 
<dd> <p>Print out the information on the version of the tool.</p>  </dd> 
<dt><b>-r</b> <i>&lt;version&gt;</i></dt> 
<dd> <p>Set the filesystem format version.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gfs2/">gfs2</a></b>(5)</p>
