---
title: "g.extension.all(1)"
name: "g-extension-all"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-extension-all/"
description: "g.extension.all – Rebuilds or removes all locally installed GRASS Addons extensions. By default only extensions built against different GIS Library are rebuilt."
---

<p><i></i><b>g.extension.all</b> - Rebuilds or removes all locally installed GRASS Addons extensions. <br/> By default only extensions built against different GIS Library are rebuilt.</p> <h2>KEYWORDS</h2>
<p>general, installation, extensions</p> <h2>SYNOPSIS</h2>
<p>g.extension.all g.extension.all --help g.extension.all [-f] [operation=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Force operation (required for removal)</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>operation</b>=<i>string</i></dt> 
<dd>Operation to be performed <br/> Options: <i>rebuild, remove</i> <br/> Default: <i>rebuild</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.extension.rebuild.all</i> reinstalls and updates all locally installed GRASS Addons extensions in local GRASS installation. The extensions can be installed by <i>g.extension</i>. List of locally installed extensions can be printed by g.extension -a.</p> <h2>EXAMPLES</h2>
<p>Rebuild locally installed extensions which were built against different GIS Library (see g.version -r) <br/>
</p>
<pre>g.extension.rebuild.all
</pre>
<p>Force to rebuild all locally installed extensions <br/>
</p>
<pre>g.extension.rebuild.all -f
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.extension</i> <i></i></p>
<p>See also GRASS Addons wiki page.</p> <h2>AUTHOR</h2>
<p>Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: g.extension.all source code (history)</p>
<p>Latest change: Tuesday Oct 21 09:57:14 2025 in commit: fb0165c2d021b7700528aca09c224847be871729</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
