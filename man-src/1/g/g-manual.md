---
title: "g.manual(1)"
name: "g-manual"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-manual/"
description: "g.manual – Displays the manual pages of GRASS modules."
---

<p><i></i><b>g.manual</b> - Displays the manual pages of GRASS modules.</p> <h2>KEYWORDS</h2>
<p>general, manual, help</p> <h2>SYNOPSIS</h2>
<p>g.manual g.manual --help g.manual [-itmo] entry=string [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Display index</dd> 
<dt><b>-t</b></dt> 
<dd>Display topics</dd> 
<dt><b>-m</b></dt> 
<dd>Display as MAN text page instead of HTML page in browser</dd> 
<dt><b>-o</b></dt> 
<dd>Display online manuals instead of locally installed <br/> Use online manuals available at https://grass.osgeo.org website. This flag has no effect when displaying MAN text pages.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>entry</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Manual entry to be displayed</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.manual</i> displays the manual pages of GRASS in HTML and MAN format.</p> <h2>NOTES</h2>
<p>The name of the browser is defined in the environment variable GRASS_HTML_BROWSER. For most platforms this should be an executable in your PATH, or the full path to an executable. See variables for details.</p> <h2>EXAMPLES</h2>
<p>Show index page in the browser. <br/>
</p>
<pre>g.manual -i
</pre>
<p>Show manual page of <i>d.vect</i> module in the browser. <br/>
</p>
<pre>g.manual d.vect
</pre>
<p>Show module manual page in terminal. <br/>
</p>
<pre>g.manual -m d.vect
</pre> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: g.manual source code (history)</p>
<p>Latest change: Tuesday Oct 21 09:57:14 2025 in commit: fb0165c2d021b7700528aca09c224847be871729</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
