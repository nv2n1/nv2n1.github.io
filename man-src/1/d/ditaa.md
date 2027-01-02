---
title: "ditaa(1)"
name: "ditaa"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ditaa/"
description: "ditaa – convert ASCII diagrams into proper bitmap graphics"
---

<p>ditaa – convert ASCII diagrams into proper bitmap graphics</p> <h2>SYNOPSIS</h2>
<pre><code>ditaa [options] input [output]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ditaa</b> command.</p>
<p><b>DiTAA</b> is a small command-line utility that can convert diagrams drawn using ASCII art (&quot;drawings&quot; that contain characters that resemble lines, like | / and -), into proper bitmap graphics.</p>
<p>DiTAA also uses special markup syntax to increase the possibilities of shapes and symbols that can be rendered.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Makes ditaa more verbose.</dd> 
<dt><b>-A, --no-antialias</b></dt> 
<dd>Turns anti-aliasing off.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Renders the debug grid over the resulting image.</dd> 
<dt><b>-E, --no-separation</b></dt> 
<dd>Prevents the separation of common edges of shapes.</dd> 
<dt><b>-e</b> <i>ENCODING</i>, <b>--encoding</b> <i>ENCODING</i></dt> 
<dd>The encoding of the input file.</dd> 
<dt><b>-h, --html</b></dt> 
<dd>In this case the input is an HTML file. The contents of the <i>&lt;pre class=&quot;textdiagram&quot;&gt;</i> tags are rendered as diagrams and saved in the images directory and a new HTML file is produced with the appropriate &lt;img&gt; tags.</dd> 
<dt><b>-o, --overwrite</b></dt> 
<dd>If the filename of the destination image already exists, an alternative name is chosen. If the overwrite option is selected, the image file is instead overwritten.</dd> 
<dt><b>-r, --round-corners</b></dt> 
<dd>Causes all corners to be rendered as round corners.</dd> 
<dt><b>-s</b> <i>SCALE</i>, <b>--scale</b> <i>SCALE</i></dt> 
<dd>A natural number that determines the size of the rendered image. The units are fractions of the default size (2.5 renders 1.5 times bigger than the default).</dd> 
<dt><b>-S, --no-shadows</b></dt> 
<dd>Turns off the drop-shadow effect.</dd> 
<dt><b>-t</b> <i>TABS</i>, <b>--tabs</b> <i>TABS</i></dt> 
<dd>Tabs are normally interpreted as 8 spaces but it is possible to change that using this option. It is not advisable to use tabs in your diagrams.</dd>
</dl> <h2>AUTHOR</h2>
<p>DiTAA was written by Efstathios (Stathis) Sideris.</p>
<p>This manual page was written by David Paleino &lt;dapal@debian.org&gt;, for the Debian project (and may be used by others).</p>
