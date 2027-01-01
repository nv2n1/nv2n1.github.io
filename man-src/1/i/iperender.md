---
title: "iperender(1)"
name: "iperender"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iperender/"
description: "iperender – Export Ipe document as bitmap or SVG"
---

<p>iperender – Export Ipe document as bitmap or SVG</p> <h2>SYNOPSIS</h2>
<pre><code>iperender ( -png | -eps | -pdf | -svg ) [ -page page ] [ -view view ] [ -resolution dpi ] [ -transparent ] [ -nocrop ] input-file output-file</code></pre><h2>DESCRIPTION</h2>
<p><b>iperender</b> exports an Ipe document as a PNG bitmap, as a figure in Encapsulated Postscript (EPS), in PDF, or in SVG format. Options are:</p>
<dl> 
<dt><b>-png</b></dt> 
<dd>export as a PNG image</dd> 
<dt><b>-eps</b></dt> 
<dd>export as an EPS figure</dd> 
<dt><b>-pdf</b></dt> 
<dd>export as a PDF figure</dd> 
<dt><b>-svg</b></dt> 
<dd>export as an SVG figure</dd> 
<dt><b>-page</b> <i>page</i></dt> 
<dd>export this page from a multipage document.</dd> 
<dt><b>-view</b> <i>view</i></dt> 
<dd>export this view from a page with multiple views.</dd> 
<dt><b>-resolution</b> <i>dpi</i></dt> 
<dd>set resolution for exporting to PNG.</dd> 
<dt><b>-transparent</b></dt> 
<dd>make background transparent when exporting to PNG.</dd> 
<dt><b>-nocrop</b></dt> 
<dd>do not crop the page to the bounding box of the objects.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>iperender</b> respects the following environment variables:</p>

<dl> 
<dt><b>IPELATEXDIR</b></dt> 
<dd>the directory where <b>ipetoipe</b> runs Pdflatex.</dd> 
<dt><b>IPELATEXPATH</b></dt> 
<dd>the directory containing pdflatex and xelatex. If not set, they are searched for on the path.</dd> 
<dt><b>IPEDEBUG</b></dt> 
<dd>set this to 1 for debugging output from <b>iperender</b>.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Otfried Cheong</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs using Ipe bugzilla at <i>http://ipe.otfried.org/bugzilla.html</i></p>
 <h2>SEE ALSO</h2>
<p>Ipe is documented fully in <i>The Ipe Manual</i>, which is available online at <i>http://ipe.otfried.org/manual/manual.html .</i></p>
