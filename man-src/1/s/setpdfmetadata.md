---
title: "setpdfmetadata(1)"
name: "setpdfmetadata"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setpdfmetadata/"
description: "setpdfmetadata – PDF Metadata Updater"
---

<p><code>setpdfmetadata</code> – PDF Metadata Updater</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>setpdfmetadata</code></td> <td>[Input PDF] [Metadata] [Output PDF]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>setpdfmetadata</code> is tool to add and update the metadata of a PDF file. In particular, it can be used to add outlines (bookmarks) to a document. Furthermore, it can set the document properties (e.g. author, title, keywords, creator, producer). <br/> Note, that all metadata content will be encoded in ISO-8859-1 encoding. It is not (yet) possible to use non-ISO-8859-1 text in the PDF metadata. <br/> The metadata may contain the following commands:</p>
<dl> 
<dt>outline Level Page Bookmark</dt> 
<dd>Add a PDF outline at the given level (0=chapter, 1=section, 2=subsection, 3=subsubsection, 4=paragraph, ...) and pointing to the given page number. Bookmark denotes the label text.</dd> 
<dt>author Author</dt> 
<dd>Sets the document author to the given value.</dd> 
<dt>title Title</dt> 
<dd>Sets the document title to the given value.</dd> 
<dt>title Subject</dt> 
<dd>Sets the document subject to the given value.</dd> 
<dt>keywords Keywords</dt> 
<dd>Sets the document keywords to the given value.</dd> 
<dt>creator Creator</dt> 
<dd>Sets the document creator to the given value.</dd> 
<dt>producer Producer</dt> 
<dd>Sets the document producer to the given value.</dd>
</dl> <h2>ARGUMENTS</h2>
<p>The following arguments have to be provided:</p>
<dl> 
<dt>Input PDF</dt> 
<dd>The input PDF file name.</dd> 
<dt>Output PDF</dt> 
<dd>The output PDF file name.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A setpdfmetadata usage example:</p>
<dl> 
<dt>setpdfmetadata MyDocument.pdf MyMetadata.meta MyDocument-Updated.pdf</dt> <dd style="width: auto;"> </dd>
</dl><p><br/>
A metadata example: outline 1 1 Chapter 1
<br/>
outline 2 2 Section 1.1
<br/>
outline 2 4 Section 1.2
<br/>
outline 1 6 Chapter 2
<br/>
author John Smith
<br/>
title An Example Document
<br/>
keywords Example, PDF, setpdfmetadata</p><dl>
</dl> <h2>AUTHORS</h2>
<p>Thomas Dreibholz <br/> https://www.nntb.no/~dreibh/netperfmeter <br/> mailto://thomas.dreibholz@gmail.com</p>
