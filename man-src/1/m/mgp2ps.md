---
title: "mgp2ps(1)"
name: "mgp2ps"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mgp2ps/"
description: "mgp2ps – generate PostScript file from MagicPoint file"
---

<p><code>mgp2ps</code> – generate PostScript file from MagicPoint file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mgp2ps</code></td> <td>[<code>-cirtV</code>] [<code>-f</code> <var>psfile</var>] [<code>-p</code> <var>papersize</var>] [<code>-x</code> <var>xmargin</var>] [<code>-y</code> <var>ymargin</var>] <var>mgpfile</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mgp2ps</code> is a converter from MagicPoint file <var>mgpfile</var> to PostScript file. If <code>-f</code> option is specified, PostScript will be generated to <var>psfile</var>. Otherwise, printed to the standard output.</p>
<p>If there exists <code>foo.eps</code> corresponding to <code>foo.gif</code> (or whatever), the encapsulated PostScript file will be included to the PostScript file instead.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-c</code></dt> 
<dd>Generate color PostScript file (experimental). By default <code>mgp2ps</code> will generate monochrome postscript file.</dd> 
<dt><code>-i</code></dt> 
<dd>Paint inside icon symbols.</dd> 
<dt><code>-r</code></dt> 
<dd>Stack the paper in reverse order.</dd> 
<dt><code>-V</code></dt> 
<dd>Be verbose.</dd> 
<dt><code>-f</code> <var>psfile</var></dt> 
<dd>Pathname to put the PostScript output.</dd> 
<dt><code>-p</code> <var>papersize</var></dt> 
<dd><var>papersize</var> specifies the size of the paper to be used. <code>a3</code>, <code>a4</code>, <code>a5</code>, <code>b5</code>, <code>A3</code>, <code>A4</code>, <code>A5</code>, <code>B5</code>, <code>letter</code>, <code>legal</code>, <code>ledger</code>, <code>tabloid</code>, <code>statement</code>, <code>executive</code>, <code>folio</code>, <code>quarto and</code> <code>10x14</code> are available. Default size is <code>a4</code>.</dd> 
<dt><code>-x</code> <var>xmargin</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-y</code> <var>ymargin</var></dt> 
<dd><var>xmargin</var> and <var>ymargin</var> specifies length of the margin area around the edge of the paper.</dd> 
<dt><code>-t</code></dt> 
<dd>Use truetypefont instead of psfont (ASCII font only).</dd> 
<dt><code>-e</code></dt> 
<dd>Specify encodings. At this moment, &quot;iso-8859-1&quot;, &quot;latin1&quot;, &quot;iso-8859-2&quot; &quot;and latin-2&quot; are supported as encodings.</dd> 
<dt><code>-m</code></dt> 
<dd>emulate &quot;%pause&quot; directive.</dd> 
<dt><code>-X</code> <var>engine</var></dt> 
<dd>Do not use rendering engine, specified by <var>engine</var>. <var>engine</var> can be only FreeType so far.</dd> 
<dt><code>-g</code> <var>level</var></dt> 
<dd>specify the distance level between lines. If <var>level</var> is 0, the result will be close to the result of xft2 rendering. If others, it will be close to the result of other rendering engines.</dd>
</dl> <h2>SEE ALSO</h2>
<p>mgp(1)</p> <h2>HISTORY</h2>
<p><code>mgp2ps</code> was created so that Kazu Yamamoto could submit his tutorial document to the committee of Internet Week '97.</p>
