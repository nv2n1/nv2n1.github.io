---
title: "VistaIOWriteEdges(3)"
name: "vistaiowriteedges"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiowriteedges/"
description: "VistaIOWriteEdges – write a series of edge sets to a stream"
---

<p>VistaIOWriteEdges – write a series of edge sets to a stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio&gt;
#include &lt;vistaio.h&gt;
#include &lt;vistaio.h&gt;
VistaIOBoolean VistaIOWriteEdges (file, attributes, nedges, edges)
FILE *file;
VistaIOAttrList attributes;
int nedges;
VistaIOEdges edges[nedges];
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>Specifies the open stream to which the edges should be written.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies a list of attributes to be written to the stream.</dd> 
<dt><i>nedges</i></dt> 
<dd>Specifies the number of edge sets to be written.</dd> 
<dt><i>edges</i></dt> 
<dd>Specifies the edge sets to be written.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOWriteEdges</b> writes a series of edge sets to an open stream as a Vista data file. Edge sets <i>edges</i>[0] through <i>edges</i>[<i>nedges</i> - 1] are written, followed by any attributes in the list <i>attributes</i>. The <i>attributes</i> argument may be <small><b>NULL</b></small> if only edge sets are to be written.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOWriteEdges</b> returns <small><b>TRUE</b></small> if successful and <small><b>FALSE</b></small> otherwise. In the case of an error, data written to the stream may be incomplete.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOWriteFile</b>(3), <b>VistaIOWriteObjects</b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3), <br/> <b>VistaIOEdges</b>(3)</p>
 <h2>AUTHOR</h2>
<p>David Lowe &lt;lowe@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
