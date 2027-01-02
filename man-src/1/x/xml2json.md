---
title: "xml2json(1)"
name: "xml2json"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2json/"
description: "xml2json – convert an XML message with a schema into JSON"
---

<p>xml2json – convert an XML message with a schema into JSON</p> <h2>SYNOPSIS</h2>
<pre><code> xml2json xml-file schema-file(s)  &gt;json-file
 xml2json -x xml-file -s schema-files -o json-file</code></pre><h2>DESCRIPTION</h2>
<p>Convert an XML message into JSON with the same structure. A schema is required to enforce the correct syntax, especially for optionally repeated elements.</p> <h3>Options</h3>
<p>You can either specify an XML message filename and one or more schema filenames as arguments, or use the options.</p>
<dl> 
<dt>--xml|-x filename</dt> 
<dd>The file which contains the xml message. A single dash means &quot;stdin&quot;.</dd> 
<dt>--schema|-s filename(s)</dt> 
<dd>This option can be repeated, or the filenames separated by comma's, if you have more than one schema file to parse. All imported and included schema components have to be provided explicitly.</dd> 
<dt>--bigints|-b (boolean)</dt> 
<dd>By default, the translation is a little sloppy: Integer types are defined to support at least 18 digits in XML. However, this is usually unnecessary large and unreadible in JSON.</dd> 
<dt>--no-keep-root (boolean)</dt> 
<dd>Do not include the top node in the output.</dd> 
<dt>--mixed HOW</dt> 
<dd>[1.32] How to treat mixed elements. The default is TEXTUAL. Other values are &quot;ATTRIBUTES&quot;, &quot;XML_STRING&quot;, and &quot;STRUCTURAL&quot;. More details about mixed_elements in XML::Compile::Translate::Reader.</dd> 
<dt>--type|-t TYPE</dt> 
<dd>The type of the root element, required if the XML is not namespaceo qualified, although the schema is. If not specified, the root element is automatically inspected. <p>The TYPE notation is &quot;{namespace}localname&quot;. Be warned to use quoting on the UNIX command-line, because curly braces have a special meaning for the shell.</p> </dd> 
<dt>--output|-o filename</dt> 
<dd>By default (or when the filename is a dash), the output is printed to stdout.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Perl's XML-Compile distribution. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2017 by Slaven Rezic and Mark Overmeer. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
