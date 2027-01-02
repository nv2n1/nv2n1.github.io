---
title: "XML::Validate::LibXML(3)"
name: "xml-validate-libxml"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-validate-libxml/"
description: "XML::Validate::LibXML – Interface to LibXML validator"
---

<p>XML::Validate::LibXML – Interface to LibXML validator</p> <h2>SYNOPSIS</h2>
<pre><code>  my $validator = new XML::Validate::LibXML(%options);
  if ($doc = $validator-&gt;validate($xml)) {
    ... Do stuff with $doc ...
  } else {
    print "Document is invalid\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>XML::Validate::LibXML is an interface to the LibXML validating parser which can be used with the XML::Validate module.</p> <h2>METHODS</h2>
<dl> 
<dt>new(%options)</dt> 
<dd>Returns a new XML::Validate::LibXML instance using the specified options. (See OPTIONS below.)</dd> 
<dt>validate($xml)</dt> 
<dd>Returns a true value if $xml could be successfully parsed, undef otherwise. <p>Returns a true (XML::LibXML::Document) if $xml could be successfully parsed, undef otherwise.</p> </dd> 
<dt><b>last_dom()</b></dt> 
<dd>Returns the DOM (XML::LibXML::Document) of the document last validated.</dd> 
<dt><b>last_error()</b></dt> 
<dd>Returns a hash ref containing the error from the last validate call. This backend currently only fills in the message field of hash. Note that the error gets cleared at the beginning of each &quot;validate&quot; call.</dd> 
<dt><b>version()</b></dt> 
<dd>Returns the version of the XML::LibXML module that is installed</dd>
</dl> <h2>OPTIONS</h2>
<p>XML::Validate::LibXML takes the following options:</p>
<dl> 
<dt>strict_validation</dt> 
<dd>If this boolean value is true, the document will be validated during parsing. Otherwise it will only be checked for well-formedness. Defaults to true.</dd> 
<dt>base_uri</dt> 
<dd>Since the XML document is supplied as a string, the validator doesn't know the document's URI. If the document contains any components referenced using relative URI's, you'll need to set this option to the document's URI so that the validator can retrieve them correctly.</dd>
</dl> <h2>ERROR REPORTING</h2>
<p>When a call to validate fails to parse the document, the error may be retrieved using last_error.</p>
<p>On errors not related to the XML parsing, these methods will throw exceptions. Wrap calls with eval to catch them.</p> <h2>DEPENDENCIES</h2>
<p>XML::LibXML</p> <h2>BUGS</h2>
<p>last_error currently returns a hash ref with only the message field filled. It would be nice to also fill the line and column fields.</p> <h2>VERSION</h2>
<p>$Revision: 1.20 $ on $Date: 2005/09/06 11:05:08 $ by $Author: johna $</p> <h2>AUTHOR</h2>
<p>Nathan Carr, Colin Robertson</p>
<p>&lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL. See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
