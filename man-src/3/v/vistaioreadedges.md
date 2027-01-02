---
title: "VistaIOReadEdges(3)"
name: "vistaioreadedges"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioreadedges/"
description: "VistaIOReadEdges – read a series of edge sets from a stream"
---

<p>VistaIOReadEdges – read a series of edge sets from a stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio&gt;
#include &lt;vistaio.h&gt;
#include &lt;vistaio.h&gt;
int VistaIOReadEdges (file, attributes, edge_sets)
FILE *file;
VistaIOAttrList *attributes;
VistaIOEdges (*edge_sets)[];
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>Specifies the open stream from which the edge sets should be read.</dd> 
<dt><i>attributes</i></dt> 
<dd>Returns a list of attributes read from the stream.</dd> 
<dt><i>edge_sets</i></dt> 
<dd>Returns a vector of pointers to edge sets read.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOReadEdges</b> reads a Vista data file from an open stream, collects the top-level edge sets found, and returns the edge sets separately from the file's other contents.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOReadEdges</b> returns the number of edge sets obtained, or 0 if an error is encountered. A vector of the edge sets is allocated and returned via <i>edge_sets</i>. Any other objects found in the file are returned as an attribute list via <i>attributes</i>.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOReadFile</b>(3), <b>VistaIOReadObjects</b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3), <br/> <b>VistaIOEdges</b>(3)</p>
 <h2>DIAGNOSTICS</h2>
<p>Besides the following, any of the diagnostics produced by <b>VistaIOReadFile</b> may be generated.</p>
<dl> 
<dt>``No edges objects present in stream.''</dt> 
<dd>No edge sets were encountered in the specified stream.</dd>
</dl> <h2>AUTHOR</h2>
<p>David Lowe &lt;lowe@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
