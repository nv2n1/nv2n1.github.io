---
title: "VistaIOWriteFile(3)"
name: "vistaiowritefile"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiowritefile/"
description: "VistaIOWriteFile – write a Vista data file"
---

<p>VistaIOWriteFile – write a Vista data file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio&gt;
#include &lt;vistaio.h&gt;
VistaIOBoolean VistaIOWriteFile (file, list)
FILE *file;
VistaIOAttrList list;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>Specifies the open stream to which the data file should be written.</dd> 
<dt><i>list</i></dt> 
<dd>Specifies the list of attributes to be written.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOWriteFile</b> writes an attribute list as a Vista data file. Attributes are written in the order that they appear in the list. As they are written, attribute values are converted from internal form (e.g., a <b>VistaIOImage</b> data structure) to external form according to the conventions described by <b>VistaIOattribute</b>(3) and <b>VistaIOtype</b>(3).</p> <h2>RETURN VALUE</h2>
<p>If <b>VistaIOWriteFile</b> is successful it returns <small><b>TRUE</b></small>. In this case it will have written everything from the Vista data file header to the last byte of binary data. If <b>VistaIOWriteFile</b> encounters an error, however, it returns <small><b>FALSE</b></small> while perhaps leaving the file incomplete.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOWriteImages</b>(3), <b>VistaIOWriteObjects</b>(3), <b>VistaIOWriteUbcIff</b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3), <br/> <b>VistaIOtype</b>(3)</p>
 <h2>NOTES</h2>
<p>Data is written to the stream sequentially, permitting the stream to be a pipe. No rewind is performed either before writing or after.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``<i>name</i> attribute has unwriteable representation: <i>repn</i>.''</dt> 
<dd>The named attribute has a value that cannot be converted to external form. A <b>VistaIOPointer</b> value, for example, has no external form.</dd> 
<dt>``Write to stream failed.''</dt> 
<dd>A write to <i>file</i> failed because of an I/O error or a corrupt data structure.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
