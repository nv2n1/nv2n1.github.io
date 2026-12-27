---
title: "XML::LibXML::Pattern(3)"
name: "xml-libxml-pattern"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-pattern/"
description: "XML::LibXML::Pattern – XML::LibXML::Pattern - interface to libxml2 XPath patterns"
---

<p>XML::LibXML::Pattern – XML::LibXML::Pattern - interface to libxml2 XPath patterns</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  my $pattern = XML::LibXML::Pattern-&gt;new('/x:html/x:body//x:div', { 'x' =&gt; 'http://www.w3.org/1999/xhtml' });
  # test a match on an XML::LibXML::Node $node
  if ($pattern-&gt;matchesNode($node)) { ... }
  # or on an XML::LibXML::Reader
  if ($reader-&gt;matchesPattern($pattern)) { ... }
  # or skip reading all nodes that do not match
  print $reader-&gt;nodePath while $reader-&gt;nextPatternMatch($pattern);
  $pattern = XML::LibXML::Pattern-&gt;new( pattern, { prefix =&gt; namespace_URI, ... } );
  $bool = $pattern-&gt;matchesNode($node);</code></pre><h2>DESCRIPTION</h2>
<p>This is a perl interface to libxml2's pattern matching support <i>http://xmlsoft.org/html/libxml-pattern.html</i>. This feature requires recent versions of libxml2.</p>
<p>Patterns are a small subset of XPath language, which is limited to (disjunctions of) location paths involving the child and descendant axes in abbreviated form as described by the extended BNF given below:</p>

<pre>  Selector ::=     Path ( '|' Path )*
  Path     ::=     ('.//' | '//' | '/' )? Step ( '/' Step )*
  Step     ::=     '.' | NameTest
  NameTest ::=     QName | '*' | NCName ':' '*'
</pre>
<p>For readability, whitespace may be used in selector XPath expressions even though not explicitly allowed by the grammar: whitespace may be freely added within patterns before or after any token, where</p>

<pre>  token     ::=     '.' | '/' | '//' | '|' | NameTest
</pre>
<p>Note that no predicates or attribute tests are allowed.</p>
<p>Patterns are particularly useful for stream parsing provided via the &quot;XML::LibXML::Reader&quot; interface.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  $pattern = XML::LibXML::Pattern-&gt;new( pattern, { prefix =&gt; namespace_URI, ... } );
    </pre> <p>The constructor of a pattern takes a pattern expression (as described by the BNF grammar above) and an optional HASH reference mapping prefixes to namespace URIs. The method returns a compiled pattern object.</p> <p>Note that if the document has a default namespace, it must still be given an prefix in order to be matched (as demanded by the XPath 1.0 specification). For example, to match an element &quot;&lt;a xmlns=&quot;http://foo.bar&quot;&lt;/a&gt;&quot;, one should use a pattern like this:</p>  <pre>  $pattern = XML::LibXML::Pattern-&gt;new( 'foo:a', { foo =&gt; 'http://foo.bar' });
    </pre> </dd> 
<dt>matchesNode($node)</dt> 
<dd> <pre>  $bool = $pattern-&gt;matchesNode($node);
    </pre> <p>Given an XML::LibXML::Node object, returns a true value if the node is matched by the compiled pattern expression.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::LibXML::Reader for other methods involving compiled patterns.</p> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
