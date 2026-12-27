---
title: "XML::SAX::DocumentLocator(3)"
name: "xml-sax-documentlocator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-documentlocator/"
description: "XML::SAX::DocumentLocator – Helper class for document locators"
---

<p>XML::SAX::DocumentLocator – Helper class for document locators</p> <h2>SYNOPSIS</h2>
<pre><code>  my $locator = XML::SAX::DocumentLocator-&gt;new(
      sub { $object-&gt;get_public_id },
      sub { $object-&gt;get_system_id },
      sub { $reader-&gt;current_line },
      sub { $reader-&gt;current_column },
      sub { $reader-&gt;get_encoding },
      sub { $reader-&gt;get_xml_version },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module gives you a tied hash reference that calls the specified closures when asked for PublicId, SystemId, LineNumber and ColumnNumber.</p>
<p>It is useful for writing SAX Parsers so that you don't have to constantly update the line numbers in a hash reference on the object you pass to <b>set_document_locator()</b>. See the source code for XML::SAX::PurePerl for a usage example.</p> <h2>API</h2>
<p>There is only 1 method: &quot;new&quot;. Simply pass it a list of closures that when called will return the PublicId, the SystemId, the LineNumber, the ColumnNumber, the Encoding and the XMLVersion respectively.</p>
<p>The closures are passed a single parameter, the key being requested. But you're free to ignore that.</p>
