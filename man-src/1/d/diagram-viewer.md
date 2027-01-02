---
title: "diagram-viewer(1)"
name: "diagram-viewer"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diagram-viewer/"
description: "diagram-viewer – Lightweight Diagram Processor"
---

<p>diagram-viewer – Lightweight Diagram Processor</p> <h2>SYNOPSIS</h2>
<p>diagram-viewer show inputfile...</p><p>diagram-viewer convert -o output format inputfile...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The application described by this document, <b>diagram-viewer</b>, is a lightweight processor for tklib diagram files</p>
<p><b>diagram-viewer</b> is based upon the package <b>diagram</b>. See it for examples and language reference.</p> <h3>USE CASES</h3>
<p><b>diagram-viewer</b> was written with the following two use cases in mind.</p>
<dl> 
<dt>[1]</dt> 
<dd>Processing and display of one or more diagram files.</dd> 
<dt>[2]</dt> 
<dd>Batch conversion of one or more diagram files into raster image files.</dd>
</dl> <h3>COMMAND LINE</h3>
<dl> 
<dt><b>diagram-viewer</b> <b>show</b> <i>inputfile</i>...</dt> 
<dd>This is the form for use case [1]. The application opens a gui showing the list of input files to the left, allowing the user to choose which of them to render to the canvas on the right.</dd> 
<dt><b>diagram-viewer</b> <b>convert</b> <b>-o</b> <i>output</i> <i>format</i> <i>inputfile</i>...</dt> 
<dd>This is the form for use case [2]. The application converts the input files into raster image of the specified <i>format</i>.</dd>
</dl> <dl> 
<dt>path <i>output</i> (in)</dt> 
<dd>This argument specifies where to write the generated image. It can be the path to a file or directory. <p>If the <i>output</i> does not exist then [file dirname $output] has to exist and must be a writable directory.</p> <p>In case of multiple input files the generated image will be written to a file in the directory, and the name of that file will be derived from the <i>inputfile</i>, and <i>format</i>.</p> <p>In case of a single input file the generated image will be written to the file.</p> </dd> 
<dt>(handle) <i>format</i> (in)</dt> 
<dd>This argument specifies the image format to convert the diagrams into when processing the input. The application recognizes all formats supported by the <b>Img</b> package, i.e. for which it can load a package <b>img::</b><b>format</b> (together with <b>canvas::snap</b>), and all formats for which it can load a package <b>canvas::</b><b>format</b>. These are (currently) <b>mvg</b>, and <b>pdf</b>.</dd> 
<dt>path <i>inputfile</i> (in)</dt> 
<dd>This argument specifies the path to the diagram file to process. It has to exist, must be readable, and written in <i>diagram</i> format.</dd>
</dl>  <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the application it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>diagram</i> of the <i>Tcllib SF Trackers</i> [http://sourceforge.net/tracker/?group_id=12883]. Please also report any ideas for enhancements you may have for either application and/or documentation.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>diagram</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, conversion, diagram, vector</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2010 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
