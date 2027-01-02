---
title: "chilight(1)"
name: "chilight"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chilight/"
description: "chilight – highlight a C source file"
---

<p><code>chilight</code> – highlight a C source file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>chilight</code></td> <td>[<code>-V</code>] [<code>-f</code> <var>format</var>] [<code>-o</code> <var>file</var>] [<code>-t</code> <var>title</var>] [<code>-w</code> <var>width</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>chilight</code> utility colorizes the input file, expected to be written in the C language, with text attributes or markups.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-f</code> <var>format</var></dt> 
<dd>Set the output format to <var>format</var>. <br/> The format can be one of: <var>ansi_color</var>, <var>ansi_bold</var>, <var>html_color</var>, <var>html_font</var>, <var>roff</var> or <var>tty</var> (the default).</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Set the output destination to <var>file</var>.</dd> 
<dt><code>-t</code> <var>title</var></dt> 
<dd>Specify the page title for the generated HTML page.</dd> 
<dt><code>-V</code></dt> 
<dd>Print version information on standard output then exit.</dd> 
<dt><code>-w</code> <var>width</var></dt> 
<dd>Set the tab width for the roff style. <br/> Tabulator characters are converted to suitable amounts of space characters to gain better typographic quality on roff output. Acceptable values are in the range 1..16 which should be ample for most situations.</dd>
</dl> <h2>AUTHORS</h2>
<p>Sandro Sigala &lt;sandro@sigala.it&gt; - original version</p>
<p>Jukka A. Ukkonen &lt;jau@iki.fi&gt; - roff and tty formats, better handling of #xxx preprocessor directives and some minor changes.</p>
