---
title: "glabels-3-batch(1)"
name: "glabels-3-batch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glabels-3-batch/"
description: "glabels – Label and business card creation program for GNOME"
---

<p>glabels – Label and business card creation program for GNOME</p> <h2>SYNOPSIS</h2>
<p>glabels-3 [OPTIONS] [label-filename...]</p><p>glabels-3-batch [OPTIONS] [label-filename...]</p><h2>DESCRIPTION</h2>
<p><b>glabels-3</b> is a lightweight program for creating labels and business cards for the GNOME desktop environment. It is designed to work with various laser/ink-jet peel-off label and business card sheets that you'll find at most office supply stores. <b>glabels-3</b> is pre-configured with templates for many of these products. It also provides an interactive template designer for creating new templates according to user specifications.</p>
<p>For full documentation see the <b>gLabels</b> online help.</p>

<p><b>glabels-3-batch</b> is a command line utility to print labels previously prepared with <b>glabels-3.</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display a summary of available command-line options.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display a short usage summary.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print program version information.</dd>
</dl>
<p><b>Options specific to glabels-batch</b></p>
<dl> 
<dt><b>-o</b> <i>filename</i>, <b>--output</b>=<i>filename</i></dt> 
<dd>Set output filename to <i>filename</i>. (default=&quot;output.ps&quot;)</dd> 
<dt><b>-i</b> <i>filename</i>, <b>--input</b>=<i>filename</i></dt> 
<dd>Set name of file with data to be merged to <i>filename</i>. Typically this is a .csv file containing values to be printed on the labels.</dd> 
<dt><b>-s</b> <i>n</i>, <b>--sheets</b>=<i>n</i></dt> 
<dd>Set number of sheets to <i>n</i>. (default=1)</dd> 
<dt><b>-c</b> <i>n</i>, <b>--copies</b>=<i>n</i></dt> 
<dd>Set number of copies to <i>n</i>. (default=1)</dd> 
<dt><b>-f</b> <i>n</i>, <b>--first</b>=<i>n</i></dt> 
<dd>Set label on first sheet to start printing from to <i>n</i>. (default=1)</dd> 
<dt><b>-l</b>, <b>--outline</b></dt> 
<dd>Print outlines around labels. This is useful for testing printer alignment or printing proof sheets.</dd> 
<dt><b>-C</b>, <b>--cropmarks</b></dt> 
<dd>Print crop marks. Helpful for cutting up sheets.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Print mirror image of labels. This is useful for clear labels intended to be seen from the back through glass.  </dd>
</dl> <h2>FILES</h2>
<p>The $HOME/.config/libglabels/templates directory contains all user-defined templates.</p> <h2>SEE ALSO</h2>
<p>The gLabels homepage at &lt;http://glabels.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Jim Evins &lt;evins@snaught.com&gt;</p>
