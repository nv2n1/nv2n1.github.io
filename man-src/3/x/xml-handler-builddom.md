---
title: "XML::Handler::BuildDOM(3)"
name: "xml-handler-builddom"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-handler-builddom/"
description: "XML::Handler::BuildDOM – PerlSAX handler that creates XML::DOM document structures"
---

<p>XML::Handler::BuildDOM – PerlSAX handler that creates XML::DOM document structures</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Handler::BuildDOM;
 use XML::Parser::PerlSAX;
 my $handler = new XML::Handler::BuildDOM (KeepCDATA =&gt; 1);
 my $parser = new XML::Parser::PerlSAX (Handler =&gt; $handler);
 my $doc = $parser-&gt;parsefile ("file.xml");</code></pre><h2>DESCRIPTION</h2>
<p>XML::Handler::BuildDOM creates XML::DOM document structures (i.e. XML::DOM::Document) from PerlSAX events.</p>
<p>This class used to be called XML::PerlSAX::DOM prior to libxml-enno 1.0.1.</p> <h3>CONSTRUCTOR OPTIONS</h3>
<p>The XML::Handler::BuildDOM constructor supports the following options:</p>
<ul> <li>KeepCDATA =&gt; 1 <p>If set to 0 (default), CDATASections will be converted to regular text.</p> </li> <li>Document =&gt; $doc <p>If undefined, start_document will extract it from Element or DocType (if set), otherwise it will create a new XML::DOM::Document.</p> </li> <li>Element =&gt; $elem <p>If undefined, it is set to Document. This will be the insertion point (or parent) for the nodes defined by the following callbacks.</p> </li> <li>DocType =&gt; $doctype <p>If undefined, start_document will extract it from Document (if possible). Otherwise it adds a new XML::DOM::DocumentType to the Document.</p> </li>
</ul>
