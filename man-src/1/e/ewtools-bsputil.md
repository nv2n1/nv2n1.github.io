---
title: "ewtools-bsputil(1)"
name: "ewtools-bsputil"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewtools-bsputil/"
description: "ewtools-bsputil – utiltiy for working with Quake BSP files"
---

<p>ewtools-bsputil – utiltiy for working with Quake BSP files</p>
<p>bsputil - utiltiy for working with Quake BSP files</p> <h2>SYNOPSIS</h2>
<pre><code>bsputil [OPTION]... BSPFILE</code></pre><h2>DESCRIPTION</h2>
<p>bsputil is a small utility for in-place manipulation of Quake BSP files.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--scale x y z</b></dt> 
<dd>Scale the .bsp by the given scale factors. <p>This is experimental, only a few entity properties are edited:</p> </dd>
</dl> <ul> <li><b>origin</b></li> <li><b>lip</b></li> <li><b>height</b></li>
</ul>
<dl> 
<dt><b>--replace-entities ENTFILE</b></dt> 
<dd>Replaces the .bsp's entity lump with the contents of ENTFILE.</dd>
</dl>  <h2>Todo</h2>
<p>Apparently this can handle being BSPFILE being a path to a .MAP file, and update one map file given the entities in a second, ENTFILE.</p>
<p>Move this functionality to maputil? <br/> <br/> <br/> <br/> <br/> <br/>
</p> <dl> 
<dt><b>--convert FORMAT</b></dt> 
<dd>Convert the input .bsp to one of the given formats:</dd>
</dl> <ul> <li>bsp29</li> <li>bsp2</li> <li>bsp2rmq</li> <li>hexen2</li> <li>hexen2bsp2</li> <li>hexen2bsp2rmq</li> <li>hl</li> <li>q2bsp</li> <li>qbism</li>
</ul>
<p>This is a &quot;container&quot; conversion only, so most conversions will not be usable.</p><dl> 
<dt><b>--extract-entities</b></dt> 
<dd>Extract the entity data from <i>BSPFILE</i> and create a plain text .ent file. The output filename is generated from <i>BSPFILE</i> by stripping the .bsp extension and adding the .ent extension.</dd>
</dl><dl> 
<dt><b>--extract-textures</b></dt> 
<dd>Extract the texture data from <i>BSPFILE</i> and create a Quake WAD file. The output filename is generated from <i>BSPFILE</i> by stripping the .bsp extension and adding the .wad extension.</dd>
</dl><dl> 
<dt><b>--replace-textures WADFILE</b></dt> 
<dd>Replace any textures in <i>BSPFILE</i> with updated versions from <i>WADFILE</i>. <p><b>Note:</b></p> </dd>
</dl> <p>A warning will be issued if any texture sizes don't match between <i>BSPFILE</i> and <i>WADFILE</i>.</p><dl> 
<dt><b>--check</b></dt> 
<dd>Load <i>BSPFILE</i> into memory and run a set of tests to check that all internal data structures are self-consistent. Currently the tests are very basic and not all warnings will result in errors from all versions of the Quake engine. This option is not targeted at level designers, but is intended to assist with development of the qbsp tool and check that a &quot;clean&quot; bsp file is generated.</dd>
</dl><dl> 
<dt><b>--modelinfo</b></dt> 
<dd>Print some information on all models in the .bsp.</dd>
</dl>  <h2>Todo</h2>
<p>Deprecated in favour of the .json export of bspinfo. <br/> <br/> <br/> <br/> <br/> <br/>
</p> <dl> 
<dt><b>--findfaces x y z nx ny nz</b></dt> 
<dd>Find faces with the given x, y, z coordinates inside the face, and the face having the given normal nx, ny, nz.</dd>
</dl><dl> 
<dt><b>--findleaf x y z</b></dt> 
<dd>Prints the leaf at the given coordinates.</dd>
</dl><dl> 
<dt><b>--settexinfo facenum texinfonum</b></dt> 
<dd>Change the texinfo of a given face.</dd>
</dl><dl> 
<dt><b>--decompile</b></dt> 
<dd>Decompile <i>BSPFILE</i> to <b>BSPFILE.decompile.map</b>.</dd>
</dl><dl> 
<dt><b>--decompile-geomonly</b></dt> 
<dd>Decompile <i>BSPFILE</i> to <b>BSPFILE.decompile.map</b> without texturing.</dd>
</dl><dl> 
<dt><b>--decompile-ignore-brushes</b></dt> 
<dd>Decompile <i>BSPFILE</i> to <b>BSPFILE.decompile.map</b> without using the Q2 brushes lump.</dd>
</dl><dl> 
<dt><b>--decompile-hull N</b></dt> 
<dd>Decompile only the given hull number to <b>BSPFILE.decompile.hullN.map</b></dd>
</dl><dl> 
<dt><b>--extract-bspx-lump LUMPNAME OUTFILENAME</b></dt> 
<dd>Write the BSPX lump <i>LUMPNAME</i> to <i>OUTFILENAME</i>.</dd>
</dl><dl> 
<dt><b>--insert-bspx-lump LUMPNAME INFILENAME</b></dt> 
<dd>Read <i>INFILENAME</i> and insert it as a BSPX lump <i>LUMPNAME</i> in <i>BSPFILE</i>.</dd>
</dl><dl> 
<dt><b>--remove-bspx-lump LUMPNAME</b></dt> 
<dd>Removes <i>LUMPNAME</i> from <i>BSPFILE</i>.</dd>
</dl><dl> 
<dt><b>--svg</b></dt> 
<dd>Writes a top-down SVG rendering of <i>BSPFILE</i>.</dd>
</dl><h2>AUTHOR</h2>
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
