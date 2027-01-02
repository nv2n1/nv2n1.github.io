---
title: "blockdiag3(1)"
name: "blockdiag3"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blockdiag3/"
description: "blockdiag3 – generate block-diagram image file from spec-text file."
---

<p>blockdiag3 – generate block-diagram image file from spec-text file.</p> <h2>SYNOPSIS</h2>
<pre><code>blockdiag3 [options] file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>blockdiag3</b> commands.</p>
<p><b>blockdiag3</b> is a program that generate block-diagram image file from spec-text file.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the <b>SEE ALSO</b>.</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options</dd> 
<dt><b>-a, --antialias</b></dt> 
<dd>Pass diagram image to anti-alias filter</dd> 
<dt><b>-c FILE, --config=FILE</b></dt> 
<dd>read configurations from FILE</dd> 
<dt><b>-o FILE</b></dt> 
<dd>write diagram to FILE</dd> 
<dt><b>-f FONT, --font=FONT</b></dt> 
<dd>use FONT to draw diagram</dd> 
<dt><b>--fontmap=FONT</b></dt> 
<dd>use FONTMAP file to draw diagram</dd> 
<dt><b>-s, --separate</b></dt> 
<dd>Separate diagram images for each group</dd> 
<dt><b>-T TYPE</b></dt> 
<dd>Output diagram as TYPE format</dd> 
<dt><b>--nodoctype</b></dt> 
<dd>Do not output doctype definition tags (SVG only)</dd> 
<dt><b>--no-transparency</b></dt> 
<dd>do not make transparent background of diagram (PNG only)</dd>
</dl> <h2>SEE ALSO</h2>
<p>The programs are documented fully by <br/> <b>http://tk0miya.bitbucket.org/blockdiag/build/html/index.html</b></p> <h2>AUTHOR</h2>
<p>blockdiag was written by Takeshi Komiya &lt;i.tkomiya@gmail.com&gt;</p>
<p>This manual page was written by Kouhei Maeda &lt;mkouhei@palmtb.net&gt;, for the Debian project (and may be used by others).</p>
