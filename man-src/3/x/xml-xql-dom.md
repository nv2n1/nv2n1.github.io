---
title: "XML::XQL::DOM(3)"
name: "xml-xql-dom"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xql-dom/"
description: "XML::XQL::DOM – Adds XQL support to XML::DOM nodes"
---

<p>XML::XQL::DOM – Adds XQL support to XML::DOM nodes</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::XQL;
 use XML::XQL::DOM;
 $parser = new XML::DOM::Parser;
 $doc = $parser-&gt;parsefile ("file.xml");
 # Return all elements with tagName='title' under the root element 'book'
 $query = new XML::XQL::Query (Expr =&gt; "book/title");
 @result = $query-&gt;solve ($doc);
 # Or (to save some typing)
 @result = XML::XQL::solve ("book/title", $doc);
 # Or (see XML::DOM::Node)
 @result = $doc-&gt;xql ("book/title");</code></pre><h2>DESCRIPTION</h2>
<p>XML::XQL::DOM adds methods to XML::DOM nodes to support XQL queries on XML::DOM document structures.</p>
<p>See XML::XQL and XML::XQL::Query for more details. XML::DOM::Node describes the <b></b><b>xql()</b><b></b> method.</p>
