---
title: "Xalan(1)"
name: "xalan"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xalan/"
description: "Xalan – Process XML documents with XSLT stylesheets"
---

<p>Xalan – Process XML documents with XSLT stylesheets</p> <h2>SYNOPSIS</h2>
<pre><code>Xalan [options] source stylesheet</code></pre><h2>DESCRIPTION</h2>
<p>Xalan-C++ (named after a rare musical instrument) implements the W3C Recommendation 16 November 1999 XSL Transformations (XSLT) Version 1.0 and the XML Path Language (XPath) Version 1.0. XSLT is the first part of the XSL stylesheet language for XML. It includes the XSL Transformation vocabulary and XPath, a language for addressing parts of XML documents. For links to background materials, discussion groups, frequently asked questions, and tutorials on XSLT, see Getting up to speed with XSLT.</p>
<p>You use the XSLT language to compose XSL stylesheets. An XSL stylesheet contains instructions for transforming XML documents from one document type to another document type (XML, HTML, or other). In structural terms, an XSL stylesheet specifies the transformation of one tree of nodes (the XML input) into another tree of nodes (the output or transformation result).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Use xml-stylesheet PI, not the 'stylesheet' argument</dd> 
<dt><b>-e</b> encoding</dt> 
<dd>Force the specified encoding for the output.</dd> 
<dt><b>-i</b> integer</dt> 
<dd>Indent the specified amount.</dd> 
<dt><b>-m</b></dt> 
<dd>Omit the META tag in HTML output.</dd> 
<dt><b>-o</b> filename</dt> 
<dd>Write output to the specified file.</dd> 
<dt><b>-p</b> name expression</dt> 
<dd>Sets a stylesheet parameter.</dd> 
<dt><b>-t</b></dt> 
<dd>Display timing information.</dd> 
<dt><b>-u</b></dt> 
<dd>Disable escaping of URLs in HTML output.</dd> 
<dt>-?</dt> 
<dd>Display this message.</dd> 
<dt><b>-v</b></dt> 
<dd>Validates source documents.</dd> 
<dt>-</dt> 
<dd>A dash as the 'source' argument reads from stdin. ('-' cannot be used for both arguments.)</dd>
</dl> <h2>AUTHOR</h2>
<p>The Apache Software Foundation.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i>http://www.w3.org/TR/xslt</i></dt> 
<dd>XSL Transformations Version 1.0 (XSLT)</dd> 
<dt><i>http://www.w3.org/TR/xpath</i></dt> 
<dd>XML Path Language Version 1.0 (XPATH)</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2012 The Apache Software Foundation</p>
<p>This product includes software developed at The Apache Software Foundation ( <i>http://www.apache.org/</i> ).</p>
<p>This software is based on the ASF XERCES-C project.</p>
<p>Portions of this software were originally based on the following: <br/> - software copyright (c) 1999, IBM Corporation. ( <i>http://www.ibm.com</i> ).</p>
<p>As of version 1.8, Xalan is now distributed under the Apache license v2.0.</p>
