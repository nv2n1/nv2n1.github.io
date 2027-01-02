---
title: "VistaIOReadObjects(3)"
name: "vistaioreadobjects"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioreadobjects/"
description: "VistaIOReadObjects – read a series of objects from a stream"
---

<p>VistaIOReadObjects – read a series of objects from a stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio&gt;
#include &lt;vistaio.h&gt;
int VistaIOReadObjects (file, repn, attributes, objects)
FILE *file;
VistaIORepnKind repn;
VistaIOAttrList *attributes;
VistaIOPointer (*objects)[];
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>Specifies the open stream from which the objects should be read.</dd> 
<dt><i>repn</i></dt> 
<dd>Specifies the kind of objects sought.</dd> 
<dt><i>attributes</i></dt> 
<dd>Returns a list of attributes read from the stream.</dd> 
<dt><i>edge_sets</i></dt> 
<dd>Returns a vector of pointers to the objects read.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOReadObjects</b> reads a Vista data file from an open stream, collects all top-level objects of the type specified by <i>repn</i>, and returns those objects separately from the file's other contents. It is used by <b>VistaIOReadImages</b>, for example, to read and collect images by specifying <b>VistaIOImageRepn</b> for the <i>repn</i> argument.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOReadObjects</b> returns the number of objects obtained, or 0 if an error is encountered. A vector of the objects is allocated and returned via <i>objects</i>. Any other objects found in the file are returned as an attribute list via <i>attributes</i>.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOOpenInputFile</b>(3), <b>VistaIOReadEdges</b>(3), <b>VistaIOReadFile</b>(3), <b>VistaIOReadImages</b>(3), <b>VistaIOWriteObjects</b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3)</p>

 <h2>DIAGNOSTICS</h2>
<p>Besides the following, any of the diagnostics produced by <b>VistaIOReadFile</b> may be generated.</p>
<dl> 
<dt>``No <i>type</i> objects present in stream.''</dt> 
<dd>No objects of the type specified by <i>repn</i> were encountered in the stream.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
