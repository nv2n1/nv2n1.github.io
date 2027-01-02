---
title: "PDF::Builder::Basic::PDF::Utils(3)"
name: "pdf-builder-basic-pdf-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-basic-pdf-utils/"
description: "PDF::Builder::Basic::PDF::Utils – Utility functions for PDF library"
---

<p>PDF::Builder::Basic::PDF::Utils – Utility functions for PDF library</p> <h2>DESCRIPTION</h2>
<p>A set of utility functions to save the fingers of the PDF library users!</p> <h2>METHODS</h2> <h3>PDFBool</h3>
<pre>    PDFBool()
</pre>

<p>Creates a Bool via PDF::Builder::Basic::PDF::Bool-&gt;<b>new()</b></p> <h3>PDFArray</h3>
<pre>    PDFArray()
</pre>

<p>Creates an array via PDF::Builder::Basic::PDF::Array-&gt;<b>new()</b></p> <h3>PDFDict</h3>
<pre>    PDFDict()
</pre>

<p>Creates a dict via PDF::Builder::Basic::PDF::Dict-&gt;<b>new()</b></p> <h3>PDFName</h3>
<pre>    PDFName()
</pre>

<p>Creates a name via PDF::Builder::Basic::PDF::Name-&gt;<b>new()</b></p> <h3>PDFNull</h3>
<pre>    PDFNull()
</pre>

<p>Creates a null via PDF::Builder::Basic::PDF::Null-&gt;<b>new()</b></p> <h3>PDFNum</h3>
<pre>    PDFNum()
</pre>

<p>Creates a number via PDF::Builder::Basic::PDF::Number-&gt;<b>new()</b></p> <h3>PDFString</h3>
<pre>    PDFString($text, $usage)
</pre>

<p>Returns either PDFStr($text) or PDFUtf($text), depending on whether $text is already in UTF-8 and whether the $usage permits UTF-8. If UTF-8 is <i>not</i> permitted, &quot;downgrade&quot; will be called on a UTF-8 formatted $text.</p><p>$usage is a single character string indicating the use for which $text is to be applied. Some uses permit UTF-8, while others (currently) forbid it:</p>
<dl> 
<dt>'s'</dt> 
<dd>An ordinary <b>string</b>, where UTF-8 text is permitted.</dd> 
<dt>'n'</dt> 
<dd>A <b>named destination</b>, where UTF-8 text is permitted.</dd> 
<dt>'o'</dt> 
<dd>An <b>outline title</b>, where UTF-8 text is permitted.</dd> 
<dt>'p'</dt> 
<dd>A <b>popup title</b>, where UTF-8 text is permitted.</dd> 
<dt>'m'</dt> 
<dd><b>metadata</b>, where UTF-8 text is permitted.</dd> 
<dt>'f'</dt> 
<dd>A <b>file path and/or name</b>, where UTF-8 text is currently <b>not</b> permitted.</dd> 
<dt>'u'</dt> 
<dd>A <b>URL</b>, where UTF-8 text is currently <b>not</b> permitted.</dd> 
<dt>'x'</dt> 
<dd>Any other usage where UTF-8 text is <b>not</b> permitted.</dd>
</dl>  <h3>PDFStr</h3>
<pre>    PDFStr()
</pre>

<p>Creates a string via PDF::Builder::Basic::PDF::String-&gt;<b>new()</b></p><p><b>DEPRECATED.</b> It is preferable that you use &quot;PDFString&quot; instead.</p> <h3>PDFStrHex</h3>
<pre>    PDFStrHex()
</pre>

<p>Creates a hex-string via PDF::Builder::Basic::PDF::String-&gt;<b>new()</b></p> <h3>PDFUtf</h3>
<pre>    PDFUtf()
</pre>

<p>Creates a utf8-string via PDF::Builder::Basic::PDF::String-&gt;<b>new()</b></p><p><b>DEPRECATED.</b> It is preferable that you use &quot;PDFString&quot; instead.</p>
