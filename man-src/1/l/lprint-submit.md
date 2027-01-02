---
title: "lprint-submit(1)"
name: "lprint-submit"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprint-submit/"
description: "lprint-submit – submit a file for printing."
---

<p>lprint-submit – submit a file for printing.</p> <h2>SYNOPSIS</h2>
<pre><code>lprint [ submit ] [ -d PRINTER ] [ -u PRINTER-URI ] [ -n COPIES ] [ -o OPTION=VALUE ] [ -t TITLE ] [ FILE [ ... FILE ] ]
lprint [ submit ] [ -d PRINTER ] [ -u PRINTER-URI ] [ -n COPIES ] [ -o OPTION=VALUE ] [ -t TITLE ] -</code></pre><h2>DESCRIPTION</h2>
<p>This command submits one or more files for printing. The first form prints the named files. The second form copies the print file from the standard input.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>lprint submit:</b></p>
<dl> 
<dt><b>-d </b><i>PRINTER</i></dt> 
<dd>Specifies the name of the printer queue. If not specified, the default printer is used.</dd> 
<dt><b>-n </b><i>COPIES</i></dt> 
<dd>Specifies the number of copies.</dd> 
<dt><b>-o media=</b><i>SIZE-NAME</i></dt> 
<dd>Specifies the label size.</dd> 
<dt><b>-o media-source=</b><i>ROLL-NAME</i></dt> 
<dd>Specifies the label roll.</dd> 
<dt><b>-o media-top-offset=</b><i>NNN</i><b>in</b></dt> 
 
<dt><b>-o media-top-offset=</b><i>NNN</i><b>mm</b></dt> 
<dd>Specifies the distance to offset printing from the top of the label in inches (&quot;NNNin&quot;) or millimeters (&quot;NNNmm&quot;).</dd> 
<dt><b>-o media-tracking=continuous</b></dt> 
 
<dt><b>-o media-tracking=mark</b></dt> 
 
<dt><b>-o media-tracking=web</b></dt> 
<dd>Specifies how labels are tracked on the carrier backing - &quot;continuous&quot; for a continuous label or receipt paper, &quot;mark&quot; for labels that are separated with a visible mark on the carrier backing, or &quot;web&quot; for labels that are separated with a hole in the carrier backing.</dd> 
<dt><b>-o media-type=continuous</b></dt> 
 
<dt><b>-o media-type=labels</b></dt> 
<dd>Specifies the type of roll media being used - &quot;continuous&quot; for continuous labels or receipt paper, or &quot;labels&quot; for cut labels on a carrier backing.</dd> 
<dt><b>-o orientation-requested=portrait</b></dt> 
<dd>Print images in portrait orientation.</dd> 
<dt><b>-o orientation-requested=landscape</b></dt> 
<dd>Print images in landscape (90 degrees counter-clockwise) orientation.</dd> 
<dt><b>-o orientation-requested=reverse-portrait</b></dt> 
<dd>Print images in reverse-portrait (upside down) orientation.</dd> 
<dt><b>-o orientation-requested=reverse-landscape</b></dt> 
<dd>Print images in reverse-landscape (90 degrees clockwise) orientation.</dd> 
<dt><b>-o orientation-requested=none</b></dt> 
<dd>Print images in automatic (portrait or landscape) orientation.</dd> 
<dt><b>-o print-color-mode=bi-level</b></dt> 
<dd>Only print black or white when printing images.</dd> 
<dt><b>-o print-color-mode=monochrome</b></dt> 
<dd>Halftone shades of gray when printing images. <b>-o print-content-optimize=auto</b> Optimize printing automatically based on the type and content of the file. <b>-o print-content-optimize=graphic</b> Optimize printing for graphics only. <b>-o print-content-optimize=photo</b> Optimize printing for photos. <b>-o print-content-optimize=text</b> Optimize printing for text only. <b>-o print-content-optimize=text-and-graphic</b> Optimize printing for text and graphics.</dd> 
<dt><b>-o print-darkness=</b><i>NNN</i></dt> 
<dd>Specifies the print darkness from -100 (lightest) to 100 (darkest).</dd> 
<dt><b>-o print-quality=draft</b></dt> 
<dd>Print using draft quality.</dd> 
<dt><b>-o print-quality=normal</b></dt> 
<dd>Print using normal quality.</dd> 
<dt><b>-o print-quality=high</b></dt> 
<dd>Print using high/best quality.</dd> 
<dt><b>-o print-speed=</b><i>NNNin</i></dt> 
 
<dt><b>-o print-speed=</b><i>NNNmm</i></dt> 
<dd>Specifies the print speed in inches (&quot;NNNin&quot;) or millimeters (&quot;NNNmm&quot;) per second.</dd> 
<dt><b>-o printer-resolution=</b><i>NNN</i><b>dpi</b></dt> 
<dd>Specifies the print resolution in dots per inch.</dd> 
<dt><b>-t </b><i>TITLE</i></dt> 
<dd>Specifies the print job name.</dd> 
<dt><b>-u </b><i>PRINTER-URI</i></dt> 
<dd>Specifies an &quot;ipp:&quot; or &quot;ipps:&quot; URI for a remote printer.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lprint-cancel</b>(1), <b>lprint-default</b>(1), <b>lprint-options</b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2021 by Michael R Sweet.</p>
