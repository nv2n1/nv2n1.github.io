---
title: "XML::Parser::Style::Tree(3)"
name: "xml-parser-style-tree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-parser-style-tree/"
description: "XML::Parser::Style::Tree – Tree style parser"
---

<p>XML::Parser::Style::Tree – Tree style parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Parser;
  my $p = XML::Parser-&gt;new(Style =&gt; 'Tree');
  my $tree = $p-&gt;parsefile('foo.xml');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements XML::Parser's Tree style parser.</p>
<p>When parsing a document, parse() will return a parse tree for the document. Each node in the tree takes the form of a tag, content pair. Text nodes are represented with a pseudo-tag of &quot;0&quot; and the string that is their content. For elements, the content is an array reference. The first item in the array is a (possibly empty) hash reference containing attributes. The remainder of the array is a sequence of tag-content pairs representing the content of the element.</p>
<p>So for example the result of parsing:</p>

<pre>  &lt;foo&gt;&lt;head id=&quot;a&quot;&gt;Hello &lt;em&gt;there&lt;/em&gt;&lt;/head&gt;&lt;bar&gt;Howdy&lt;ref/&gt;&lt;/bar&gt;do&lt;/foo&gt;
</pre>
<p>would be:</p>

<pre>             Tag   Content
  ==================================================================
  [foo, [{}, head, [{id =&gt; &quot;a&quot;}, 0, &quot;Hello &quot;,  em, [{}, 0, &quot;there&quot;]],
              bar, [         {}, 0, &quot;Howdy&quot;,  ref, [{}]],
                0, &quot;do&quot;
        ]
  ]
</pre>
<p>The root document &quot;foo&quot;, has 3 children: a &quot;head&quot; element, a &quot;bar&quot; element and the text &quot;do&quot;. After the empty attribute hash, these are represented in it's contents by 3 tag-content pairs.</p>
