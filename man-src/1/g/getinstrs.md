---
title: "getinstrs(1)"
name: "getinstrs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getinstrs/"
description: "getinstrs – extracts TrueType instructions for one or more glyphs from a font."
---

<p><b>getinstrs</b> - extracts TrueType instructions for one or more glyphs from a font.</p> <h2>SYNOPSIS</h2>
<pre><code>getinstrs [options] fontfile glyphs...</code></pre><h2>DESCRIPTION</h2>
<p><b>getinstrs</b> calls the FontForge Python extension to extract instructions from a TrueType font (either .ttf or .sfd) and print them to stdout (redirect to capture them in a file). By default the instructions are printed as an Xgridfit glyph program. Use the -r, --raw command-line option to print them as &quot;raw&quot; instructions instead, or use -x, --xgridfit to enclose the glyph program(s) in an &lt;xgridfit&gt; element, making a complete, valid Xgridfit program.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Display a help message and exit.</dd> 
<dt>-r, --raw</dt> 
<dd>Print &quot;raw&quot; instructions instead of Xgridfit glyph programs.</dd> 
<dt>-x, --xgridfit</dt> 
<dd>Print XML declaration and &lt;xgridfit&gt; element, making a complete, valid Xgridfit program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xgridfit/">xgridfit</a></b>(1), <b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1), <b><a href="/docs/linux/man/1-python/">python</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>getinstrs</b> was written by Peter Baker &lt;psb6m@virginia.edu&gt;.</p>
<p>This manual page was written by Peter Baker</p>
