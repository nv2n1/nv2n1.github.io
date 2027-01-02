---
title: "ewtools-bspinfo(1)"
name: "ewtools-bspinfo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewtools-bspinfo/"
description: "ewtools-bspinfo – print basic information about a Quake BSP file"
---

<p>ewtools-bspinfo – print basic information about a Quake BSP file</p>
<p>bspinfo - print basic information about a Quake BSP file</p> <h2>SYNOPSIS</h2>
<pre><code>bspinfo BSPFILE [BSPFILES]</code></pre><h2>DESCRIPTION</h2>
<p><b>bspinfo</b> will print various info about each .bsp file:</p> <ul> <li>BSP type</li> <li>list of BSP lumps, the number of objects, and the total size in bytes</li> <li>list of BSPX lumps and their sizes in bytes</li>
</ul><p>For the purpose of previewing lightmaps in Blender, it will also pack the lightmaps into an atlas and output the following:</p> <ul> <li><b>mapname.bsp.geometry.obj</b> containing the BSP faces plus the lightmap UV's</li> <li><b>mapname.bsp.lm_0.png</b>, <b>mapname.bsp.lm_1.png</b>, etc., containing a lightmap atlas per used style number</li>
</ul><p>For debugging, the bsp is also converted into a JSON representation and written to <b>mapname.bsp.json</b>.</p> <h2>AUTHOR</h2>
<pre>Kevin Shanahan (aka Tyrann) - &lt;http://disenchant.net&gt;
Eric Wasylishen
Based on source provided by id Software</pre>
 <h2>REPORTING BUGS</h2>
<pre>Please post bug reports at
&lt;https://github.com/ericwa/ericw-tools/issues&gt;.
Improvements to the documentation are welcome and encouraged.</pre>
 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2017 Eric Wasylishen
Copyright (C) 2013 Kevin Shanahan
Copyright (C) 1997 id Software
License GPLv2+: GNU GPL version 2 or later
&lt;&lt;http://gnu.org/licenses/gpl2.html&gt;&gt;.</pre>

<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
