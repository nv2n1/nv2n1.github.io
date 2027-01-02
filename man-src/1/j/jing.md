---
title: "jing(1)"
name: "jing"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jing/"
description: "jing – validate an XML document using a RELAX NG schema"
---

<p>jing – validate an XML document using a RELAX NG schema</p> <h2>SYNOPSIS</h2>
<pre><code>jing [-cfit] [-e encoding] rng-file [xml-file...]</code></pre><h2>DESCRIPTION</h2>
<p>If <i>rng-file</i> is a correct RELAX NG schema and each <i>xml-file</i> is a well-formed XML document that is valid with respect to <i>rng-file</i>, then <b>jing</b> will be silent and terminate with a status of 0. Otherwise, <b>jing</b> will report one or more errors to the standard output and will terminate with a status of 1. Both <i>rng-file</i> and <i>xml-file</i> can be filenames or URIs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Uses the compact syntax for the schema.</dd> 
<dt><b>-e</b><i> enc</i></dt> 
<dd>Uses the encoding <i>enc</i> to read the schema.</dd> 
<dt><b>-f</b></dt> 
<dd>Checks that the document is feasibly valid. A document is feasibly valid if it could be transformed into a valid document by inserting any number of attributes and child elements anywhere in the tree. This is equivalent to transforming the schema by wrapping every <b>data</b>, <b>list</b>, <b>element</b> and <b>attribute</b> element in an <b>optional</b> element and then validating against the transformed schema. This option may be useful while a document is still under construction. This option also disables checking that for every IDREF there is a corresponding ID.</dd> 
<dt><b>-i</b></dt> 
<dd>Disables checking of ID/IDREF/IDREFS. By default, Jing enforces the constraints imposed by RELAX NG DTD Compatibility with respect to ID/IDREF/IDREFS.</dd> 
<dt><b>-t</b></dt> 
<dd>Prints the time used by Jing for loading the schema and for validation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>trang(1)</p>
<p>http://relaxng.org</p> <h2>AUTHOR</h2>
<p>James Clark (jjc@jclark.com)</p>
<p>This product includes software developed by the Apache Software Foundation (http://www.apache.org/).</p>
