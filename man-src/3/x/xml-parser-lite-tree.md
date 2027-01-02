---
title: "XML::Parser::Lite::Tree(3)"
name: "xml-parser-lite-tree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-parser-lite-tree/"
description: "XML::Parser::Lite::Tree – Lightweight XML tree builder"
---

<p>XML::Parser::Lite::Tree – Lightweight XML tree builder</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Parser::Lite::Tree;
  my $tree_parser = XML::Parser::Lite::Tree::instance();
  my $tree = $tree_parser-&gt;parse($xml_data);
    OR
  my $tree = XML::Parser::Lite::Tree::instance()-&gt;parse($xml_data);</code></pre><h2>DESCRIPTION</h2>
<p>This is a singleton class for parsing XML into a tree structure. How does this differ from other XML tree generators? By using XML::Parser::Lite, which is a pure perl XML parser. Using this module you can tree-ify simple XML without having to compile any C.</p>
<p>For example, the following XML:</p>

<pre>  &lt;foo woo=&quot;yay&quot;&gt;&lt;bar a=&quot;b&quot; c=&quot;d&quot; /&gt;hoopla&lt;/foo&gt;
</pre>
<p>Parses into the following tree:</p>

<pre>        {
          'children' =&gt; [
                          {
                            'children' =&gt; [
                                            {
                                              'children' =&gt; [],
                                              'attributes' =&gt; {
                                                                'a' =&gt; 'b',
                                                                'c' =&gt; 'd'
                                                              },
                                              'type' =&gt; 'element',
                                              'name' =&gt; 'bar'
                                            },
                                            {
                                              'content' =&gt; 'hoopla',
                                              'type' =&gt; 'text'
                                            }
                                          ],
                            'attributes' =&gt; {
                                              'woo' =&gt; 'yay'
                                            },
                            'type' =&gt; 'element',
                            'name' =&gt; 'foo'
                          }
                        ],
          'type' =&gt; 'root'
        };
</pre>
<p>Each node contains a &quot;type&quot; key, one of &quot;root&quot;, &quot;element&quot; and &quot;text&quot;. &quot;root&quot; is the document root, and only contains an array ref &quot;children&quot;. &quot;element&quot; represents a normal tag, and contains an array ref &quot;children&quot;, a hash ref &quot;attributes&quot; and a string &quot;name&quot;. &quot;text&quot; nodes contain only a &quot;content&quot; string.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;instance()&quot;</dt> 
<dd>Returns an instance of the tree parser.</dd> 
<dt>&quot;new( options... )&quot;</dt> 
<dd>Creates a new parser. Valid options include &quot;process_ns&quot; to process namespaces.</dd> 
<dt>&quot;parse($xml)&quot;</dt> 
<dd>Parses the xml in $xml and returns the tree as a hash ref.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2004-2008, Cal Henderson, &lt;cal@iamcal.com&gt;</p> <h2>SEE ALSO</h2>
<p>XML::Parser::Lite.</p>
