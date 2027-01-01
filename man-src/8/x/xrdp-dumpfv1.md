---
title: "xrdp-dumpfv1(8)"
name: "xrdp-dumpfv1"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xrdp-dumpfv1/"
description: "xrdp-dumpfv1 – Display content of .fv1 font files"
---

<p>xrdp-dumpfv1 – Display content of .fv1 font files</p>
 <h2>SYNOPSIS</h2>
<pre><code>xrdp-dumpfv1 [ options ] fv1_file</code></pre><h2>DESCRIPTION</h2>
<p><b>xrdp-dumpfv1</b> can be used to display the contents of an fv1 file.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<p>One of <b>-i</b>, <b>-t</b>, or <b>-c</b> must be specified.</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Displays general information about the fv1 file.  </dd> 
<dt><b>-t</b></dt> 
<dd>Displays a CSV table of all the glyphs in the font. This table can be imported into a spreadsheet program for further manipulation.  </dd> 
<dt><b>-c</b> &lt;character&gt;</dt> 
<dd>Displays detailed information about a particular glyph in the font, including a representation of the bitmap for the glyph. <p>Specify the character using one of the following strings:</p> <p><b>U+&lt;hex&gt;</b> - Unicode character, e.g. <b>U+25</b> for a percentage symbol (%).</p> <p><b>@&lt;char&gt;</b> - Unicode character, e.g. <b>@%</b> for a percentage symbol.</p> <p><b>number</b> - Unicode value as an integer, e.g. <b>37</b> for a percentage symbol</p> <p>Note that the row numbers shown in the font data are relative to the natural font baseline. If comparing two fonts, be aware that when the glyph is drawn, the row number may be affected by the global descender value for the font (displayed with <b>-i</b>).</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>xrdp-dumpfv1 -i /usr/share/xrdp/sans-10.fv1</b></dt> 
<dd>Displays global information about the sans 10 font file distributed with xrdp.  </dd> 
<dt><b>xrdp-dumpfv1 -c @'*' /usr/share/xrdp/sans-10.fv1</b></dt> 
<dd>Displays information about the asterisk symbol in the sans 10 font file distributed with xrdp.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xrdp-mkfv1(8).</b></p>
<p>More info on <b>xrdp</b> can be found on the <a href="http://www.xrdp.org/">xrdp homepage</a></p>
