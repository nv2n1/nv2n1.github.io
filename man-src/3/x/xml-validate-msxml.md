---
title: "XML::Validate::MSXML(3)"
name: "xml-validate-msxml"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-validate-msxml/"
description: "XML::Validate::MSXML – Interface to MSXML validator"
---

<p>XML::Validate::MSXML – Interface to MSXML validator</p> <h2>SYNOPSIS</h2>
<pre><code>  my $validator = new XML::Validate::MSXML(%options);
  if ($doc = $validator-&gt;validate($xml)) {
    ... Do stuff with $doc ...
  } else {
    print "Document is invalid\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>XML::Validate::MSXML is an interface to Microsoft's MSXML parser (often available in Windows environments) which can be used with the XML::Validate module.</p> <h2>METHODS</h2>
<dl> 
<dt>new(%options)</dt> 
<dd>Returns a new XML::Validate::MSXML instance using the specified options. (See OPTIONS below.)</dd> 
<dt>validate($xml)</dt> 
<dd>Returns true if $xml could be successfully parsed, undef otherwise.</dd> 
<dt><b>last_dom()</b></dt> 
<dd>Returns the MSXML DOM object of the document last validated.</dd> 
<dt><b>last_error()</b></dt> 
<dd>Returns the error from the last validate call. This is a hash ref with the following fields:</dd> 
<dt><b>create_doc_and_cache()</b></dt> 
<dd>Internal method for instantiation of MSXML DOMDocument and SchemaCache objects for use within the module.</dd> 
<dt><b>dependencies_available()</b></dt> 
<dd>Internal method to determine that the necessary dependencies are available for instantiation of MSXML DOMDocument and SchemaCache objects.</dd> 
<dt>load_schemas($msxml, $msxmlcache)</dt> 
<dd>Internal method to perform loading of XML schema(s) into SchemaCache object.</dd>
</dl> <ul> <li>message</li> <li>line</li> <li>column</li>
</ul> <p>Note that the error gets cleared at the beginning of each &quot;validate&quot; call.</p> <dl> 
<dt><b>version()</b></dt> 
<dd>Returns the version of the MSXML component that is installed</dd>
</dl> <h2>OPTIONS</h2>
<p>XML::Validate::MSXML takes the following options:</p>
<dl> 
<dt>strict_validation</dt> 
<dd>If this boolean value is true, the document will be validated during parsing. Otherwise it will only be checked for well-formedness. Defaults to true.</dd>
</dl> <h2>ERROR REPORTING</h2>
<p>When a call to validate fails to parse the document, the error may be retrieved using last_error.</p>
<p>On errors not related to the XML parsing, these methods will throw exceptions. Wrap calls with eval to catch them.</p> <h2>PACKAGE GLOBALS</h2>
<p>$XML::Validate::MSXML::MSXML_VERSION contains the version number of MSXML.</p> <h2>DEPENDENCIES</h2>
<p>Win32::OLE, MSXML 4.0 or 5.0</p> <h2>VERSION</h2>
<p>$Revision: 1.18 $ on $Date: 2006/04/18 10:00:31 $ by $Author: mattheww $</p> <h2>AUTHOR</h2>
<p>Nathan Carr, Colin Robertson</p>
<p>&lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL. See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
