---

title: "afm2afm(1)"
name: "afm2afm"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afm2afm/"
description: "afm2afm – reencode an afm file"
---

<p>afm2afm – reencode an afm file</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>afm2afm</b></dt> 
<dd>[<b>-help</b>] [<b>-version</b>] [<b>-encoding</b>=<i>&lt;encodingfile&gt;</i>] [<b>-kpx</b>=<i>&lt;kpxfile&gt;</i>] [<b>-output</b>=<i>&lt;outputfile&gt;</i>] <b>&lt;afmfile&gt;</b></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>afm2afm</b> re-encodes an <i>afm</i> file.</p>
<p>Metrics (including kerning data) for characters not present in the chosen encoding are excluded from the output, which resuls in (potentially much) smaller files.</p>
<p>Additional kerning pairs can be added to the output file. If you don't specify an encoding file, the <i>afm</i> file isn't re-encoded; however, all unused (unencoded) data is still pruned.</p>
<p>The program also generates an entry for a <i>dvips</i>-style map file, but only if the <i>afm</i> file has been re-encoded and the output was written to file (i.e., if both the <i>-encoding</i> and <i>-output</i> options were specified).</p> <h2>OPTIONS AND ARGUMENTS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print a short description of the syntax</dd> 
<dt><b>-version</b></dt> 
<dd>Print version number and exit</dd> 
<dt><b>-encoding</b>=<i>&lt;encodingfile&gt;</i></dt> 
<dd>Re-encode to the enconding in <i>&lt;encodingfile&gt;</i></dd> 
<dt><b>-kpx</b>=<i>&lt;kpxfile&gt;</i></dt> 
<dd>Read additional kerning pairs from <i>&lt;kpxfile&gt;</i> and add these to the output. This option cannot be used to override values from the input <i>afm</i> file, since <b>afm2afm</b> will write both old and new values to the output! <p>The <i>&lt;kpxfile&gt;</i> should contain kerning data in standard <i>afm</i> format, i.e. for each kerning pair there should be a line</p>  <pre>    KPX &lt;left_glyph&gt; &lt;right_glyph&gt; &lt;amount&gt;
    </pre> <p>All other lines in the <i>&lt;kpxfile&gt;</i> are ignored.</p> </dd> 
<dt><b>-output</b>=<i>&lt;outputfile&gt;</i></dt> 
<dd>Write the result to <i>&lt;outputfile&gt;</i> instead of &quot;stdout&quot;.</dd> 
<dt><b>&lt;afmfile&gt;</b></dt> 
<dd>The <i>afm</i> file to be re-encoded.</dd>
</dl>
<p>You may use either one or two dashes before options, and option names may be shortened to a unique prefix.</p> <h2>AUTHOR</h2>
<p>Marc Penninga &lt;marcpenninga@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2026 Marc Penninga.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version. A copy of the GNU General Public License is included with <b>afm2afm</b>; see the file <i>GPLv2.txt</i>.</p> <h2>DISCLAIMER</h2>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>VERSION</h2>
<p>This document describes <b>afm2afm</b> version 20260706.</p> <h2>RECENT CHANGES</h2>
<p>(See the source code for the rest of the story.)</p>
<dl> 
<dt><i>2019-05-20</i></dt> 
<dd>Added the <i>-version</i> option.</dd>
</dl>
