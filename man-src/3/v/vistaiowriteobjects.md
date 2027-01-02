---
title: "VistaIOWriteObjects(3)"
name: "vistaiowriteobjects"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiowriteobjects/"
description: "VistaIOWriteObjects – write a series of objects to a stream"
---

<p>VistaIOWriteObjects – write a series of objects to a stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio&gt;
#include &lt;vistaio.h&gt;
VistaIOBoolean VistaIOWriteObjects (file, repn, attributes, nobjects, objects)
FILE *file;
VistaIORepnKind repn;
VistaIOAttrList attributes;
int nobjects;
VistaIOPointer objects[nobjects];
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>Specifies the open stream to which the objects should be written.</dd> 
<dt><i>repn</i></dt> 
<dd>Specifies the kind of objects to be written.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies a list of attributes to be written to the stream.</dd> 
<dt><i>nobjects</i></dt> 
<dd>Specifies the number of objects to be written.</dd> 
<dt><i>objects</i></dt> 
<dd>Specifies the objects to be written.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOWriteObjects</b> writes a series of objects to an open stream as a Vista data file. The objects must be of the type specified by <i>repn</i>. Objects <i>objects</i>[0] through <i>objects</i>[<i>nimages</i> - 1] are written, followed by any attributes in the list <i>attributes</i>. The <i>attributes</i> argument may be <small><b>NULL</b></small> if only the objects are to be written.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOWriteObjects</b> returns <small><b>TRUE</b></small> if successful and <small><b>FALSE</b></small> otherwise. In the case of an error, data written to the stream may be incomplete.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOOpenOutputFile</b>(3), <b>VistaIOWriteEdges</b>(3), <b>VistaIOWriteFile</b>(3), <b>VistaIOWriteImages</b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3)</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
