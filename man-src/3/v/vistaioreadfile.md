---
title: "VistaIOReadFile(3)"
name: "vistaioreadfile"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioreadfile/"
description: "VistaIOReadFile – read a Vista data file"
---

<p>VistaIOReadFile – read a Vista data file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio&gt;
#include &lt;vistaio.h&gt;
VistaIOAttrList VistaIOReadFile (file, filter)
FILE *file;
VistaIOReadFileFilterProc *filter;
typedef VistaIOBoolean VistaIOReadFileFilterProc (VistaIOBundle, VistaIORepnKind);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>Specifies the open stream from which the data file should be read.</dd> 
<dt><i>filter</i></dt> 
<dd>May specify a function that determines which attributes' binary data is read from the file, or it may be <small><b>NULL</b></small> to indicate that all binary data should be read.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOReadFile</b> reads the contents of a Vista data file. It returns a list of the attributes found in the file. Attribute values in that list will have been converted to internal form, as described by <b>VistaIOattribute</b>(3) and <b>VistaIOtype</b>(3).</p>
<p>With the <i>filter</i> argument you may supply a function that gets to decide for each attribute value that is an object whether or not that object's binary data should be read. This mechanism allows you to avoid the expense of reading binary data that is not of interest (e.g., image pixel values when images are not of concern). However, you need only supply a filter function if you are particularly concerned about efficiency. Your filter function should be declared:</p>
 <pre>VistaIOBoolean <i>MyFilter</i> (<i>bundle</i>, <i>repn</i>)</pre> <pre>VistaIOBundle <i>bundle</i>;
VistaIORepnKind <i>repn</i>;</pre> 
<p>Your filter function will be called once for each object encountered at any level in the file. It will be passed a <b>VistaIOBundle</b> representing the object (including its type name and attribute list, but not its binary data), and the <i>repn</i> value obtained by looking up its type name (i.e., the value returned by <b>VistaIOLookupType</b>(3) on the type name, which could be <b>VistaIOUnknownRepn</b>). The object's binary data will be read only if the filter function returns <small><b>TRUE</b></small>. If it returns <small><b>FALSE</b></small>, the object will be represented in the attribute list as a <b>VistaIOBundle</b>, without binary data — it will not be converted to internal form (e.g., not to a <b>VistaIOImage</b>). If no filter function is supplied (i.e., <i>filter</i> is <small><b>NULL</b></small>), <b>VistaIOReadFile</b> will read all binary data associated with all objects.</p>
<p>For backwards compatibility <b>VistaIOReadFile</b> will recognize and read the contents of a UBC image file format (IFF) file. If the first character read from the stream is ``I'', <b>VistaIOReadFile</b> uses <b>VistaIOReadUbcIff</b> to read a single UBC IFF image. The image is returned as a <b>VistaIOImage</b> attribute value in a list containing a single attribute. In this case, the <i>filter</i> argument has no effect.</p> <h2>RETURN VALUE</h2>
<p><b>VistaIOReadData</b> returns an attribute list representing the file's contents, or <small><b>NULL</b></small> if an error is encountered. In the case of an error, the stream may not have been completely read.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOReadObjects</b>(3), <b>VistaIOReadUbcIff</b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3), <br/> <b>VistaIOBundle</b>(3), <b>VistaIOattribute</b>(3), <b>VistaIOtype</b>(3)</p>
 <h2>NOTES</h2>
<p>Data is read from the stream sequentially, permitting the stream to be a pipe. No rewind is performed either before reading or after.</p> <h2>DIAGNOSTIC</h2>
<dl> 
<dt>``EOF encountered in <i>name</i> attribute.''</dt> 
<dd>The end-of-file was encountered unexpectedly while reading the value of the named attribute.</dd> 
<dt>``File continues beyond expected EOF.''</dt> 
<dd>The end-of-file wasn't encountered immediately after all expected binary data.</dd> 
<dt>``Invalid <i>name</i> attribute.''</dt> 
<dd>The named attribute is encoded incorrectly in the stream. It may, for example, be missing the ``<b>:</b>'' that should separate its name and value.</dd> 
<dt>``Missing {.''</dt> 
<dd>The ``<b>{</b>'' marking the start of an attribute list is missing.</dd> 
<dt>``Missing }.''</dt> 
<dd>The ``<b>}</b>'' marking the end of an attribute list is missing.</dd> 
<dt>``<i>name</i> attribute has data but not length.''</dt> 
<dd>The named attribute's value is an object whose attribute list contains a <b>data</b> attribute but not a <b>length</b> attribute. Both attributes must be present to specify binary data. (A similar diagnostic is produced if there is a <b>length</b> attribute but no <b>data</b> attribute.)</dd> 
<dt>``<i>name</i> attribute's <i>attr</i> attribute incorrect.''</dt> 
<dd>The named attribute's value is an object whose attribute list indicates it has binary data. However, its <b>data</b> attribute specifies an offset too early in the binary data portion of the file, or its <b>data</b> or <b>length</b> attribute has a non-integer value.</dd> 
<dt>``Read from stream failed.''</dt> 
<dd>An attempt to read a block of binary data failed, perhaps because of a premature end-of-file.</dd> 
<dt>``Vista data file delimiter not found.''</dt> 
<dd>The <small><b>FORMFEED NEWLINE</b></small> sequence terminating the attribute list portion of the data file wasn't found.</dd> 
<dt>``Vista data file isn't version 2.''</dt> 
<dd>The data file's header indicates a file format version other than 2, the current version.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
