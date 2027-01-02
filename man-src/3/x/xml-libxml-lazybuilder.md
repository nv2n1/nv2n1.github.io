---
title: "XML::LibXML::LazyBuilder(3)"
name: "xml-libxml-lazybuilder"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-lazybuilder/"
description: "XML::LibXML::LazyBuilder – easy and lazy way to create XML documents for XML::LibXML"
---

<p>XML::LibXML::LazyBuilder – easy and lazy way to create XML documents for XML::LibXML</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML::LazyBuilder;
  {
      package XML::LibXML::LazyBuilder;
      $d = DOM (E A =&gt; {at1 =&gt; "val1", at2 =&gt; "val2"},
                ((E B =&gt; {}, ((E "C"),
                              (E D =&gt; {}, "Content of D"))),
                 (E E =&gt; {}, ((E F =&gt; {}, "Content of F"),
                              (E "G")))));
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module significantly abridges the overhead of working with XML::LibXML by enabling developers to write concise, nested structures that evaluate into XML::LibXML objects.</p> <h2>FUNCTIONS</h2> <h3>DOM</h3>
<pre>    my $doc = DOM (E $name =&gt; \%attr, @children), $var, $enc;
    # With defaults, this is shorthand for:
    my $doc = E($name =&gt; \%attr,
                @children)-&gt;(XML::LibXML::Document-&gt;new);
</pre>
<p>Generates a &quot;XML::LibXML::Document&quot; object. The first argument is a &quot;CODE&quot; reference created by &quot;E&quot;. $var represents the version in the XML declaration, and $enc is the character encoding, which default to 1.0 and &quot;utf-8&quot;, respectively.</p> <h3>E</h3>
<pre>    my $sub = E tagname =&gt; \%attr, @children;
    my $doc = DOM $sub;
</pre>
<p>This function returns a &quot;CODE&quot; reference which itself evaluates to an XML::LibXML::Element object. The function returned from &quot;E&quot; expects an XML::LibXML::Document object as its only argument, which is conveniently provided by &quot;DOM&quot;.</p>
<p><i>Using </i><i>&quot;E&quot;</i><i> with an existing XML document</i></p>
<p>&quot;E&quot; can also be used to compose the subtree of an existing XML element. Instead of supplying a name as the first argument of &quot;E&quot;, supply an XML::LibXML::Element object. Note, however, that any attributes present in that object will be overwritten by &quot;\%attr&quot;, and the supplied element <i>must</i> be bound to a document, or the function will croak. This is to ensure that the subtree is connected to the element's document and not some other document.</p>
<p>As such, any XML::LibXML::Document object passed into the function returned by &quot;E&quot; will be ignored in favour of the document connected to the supplied element. This also means that &quot;E($elem =&gt; \%attr, @children)-&gt;($ignored_dom);&quot; can be called in void context, because it will just return $elem.</p>

<pre>    # parse an existing XML document
    my $doc = XML::LibXML-&gt;load_xml(location =&gt; 'my.xml');
    # find an element of interest
    my ($existing) = $doc-&gt;findnodes('//some-element[1]');
    # prepare the subtree
    my $sub = E $existing =&gt; \%attr, @children;
    # this will overwrite the attributes of $existing and append
    # @children to it; normally the document is passed as an argument
    # but in this case it would be derived from $existing.
    $sub-&gt;();
    # we also don't care about the output of this function, since it
    # will have modified $doc, which we already have access to.
</pre>
<p>Note as well that members of @children can be XML::LibXML::Node objects.</p>
<p><i>Namespaces</i></p>
<p>Qualified element names and namespace declaration attributes will behave largely as expected. This means that:</p>

<pre>    E 'foo:bar' =&gt; { 'xmlns:foo' =&gt; 'urn:x-foo:' }; # ...
</pre>
<p>...will properly induct the generated element into the &quot;foo&quot; namespace. E attempts to infer the namespace mapping from the document, so child elements with qualified names will inherit the mapping from their ancestors.</p>

<p><b>CAVEAT:</b> When &quot;E&quot; is executed in the context of an <i>element name</i> rather than with an existing XML::LibXML::Element, the namespace mappings are scanned from the context of the document root, in document order. This means that the last namespace declaration that appears in the existing document (depth-first) will occupy the given prefix. When an existing element is passed into &quot;E&quot;, the namespace search begins there and ascends to the root. If you have any concerns about collisions of namespace declarations, use that form instead.</p> <h3>P</h3>
<pre>    my $sub = P target =&gt; { key =&gt; 'value' }, @othertext;
</pre>
<p>This function returns a &quot;CODE&quot; reference which returns a processing instruction. If you pass in a HASH reference as the first argument, it will be turned into key-value pairs using double-quotes on the values. This means you have to take care of your own escaping of any double quotes that may be in the values. The rest of the arguments are concatenated into a string (intended to behave like &quot;print&quot; in perlfunc, which means if you want spaces between them, you likewise need to add them yourself).</p> <h3>C</h3>
<pre>    my $sub = C @text;
</pre>
<p>This function creates a &quot;CODE&quot; reference which returns a comment. Again, @text is simply concatenated, so if you wish to do any additional formatting, do so before passing it in.</p> <h3>D</h3>
<pre>    my $sub = D @text;
</pre>
<p>This function creates a &quot;CODE&quot; reference which returns a CDATA section. Works identically to &quot;C&quot;.</p> <h3>F</h3>
<pre>    my $sub = F @children;
</pre>
<p>This function creates a &quot;CODE&quot; reference which returns a document fragment. Since &quot;DOM&quot; can only accept a single node-generating function, it is particularly useful for the following idiom:</p>

<pre>    my $doc = DOM F(
        (P 'xml-stylesheet' =&gt; { type =&gt; 'text/xsl', href =&gt; '/foo.xsl' }),
        (E mydoc =&gt; {}, @children));
</pre>
<p>Which produces:</p>

<pre>    &lt;?xml version=&quot;1.0&quot; encoding=&quot;utf-8&quot;?&gt;
    &lt;?xml-stylesheet type=&quot;text/xsl&quot; href=&quot;/foo.xsl&quot;?&gt;
    &lt;mydoc&gt;...&lt;/mydoc&gt;
</pre> <h3>DTD</h3>
<pre>    my $sub = DTD $name =&gt; $public, $system;
</pre>
<p>This function creates a &quot;CODE&quot; reference which returns a DTD declaration. Both $public and $system can be &quot;undef&quot;.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h3>:all</h3>
<p>Exports &quot;E&quot;, &quot;P&quot;, &quot;C&quot;, &quot;D&quot;, &quot;F&quot; and &quot;DOM&quot;.</p> <h2>EXAMPLES</h2>
<p>If you nest your code in braces and use a &quot;package&quot; declaration like so, you can avoid polluting the calling package's namespace:</p>

<pre>  my $d;
  {
      package XML::LibXML::LazyBuilder;
      $d = DOM (E A =&gt; {at1 =&gt; &quot;val1&quot;, at2 =&gt; &quot;val2&quot;},
                ((E B =&gt; {}, ((E &quot;C&quot;),
                              (E D =&gt; {}, &quot;Content of D&quot;))),
                 (E E =&gt; {}, ((E F =&gt; {}, &quot;Content of F&quot;),
                              (E &quot;G&quot;)))));
  }
</pre>
<p>Then, &quot;$d-&gt;toString&quot; will generate XML like this:</p>

<pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;utf-8&quot;?&gt;
  &lt;A at1=&quot;val1&quot; at2=&quot;val2&quot;&gt;&lt;B&gt;&lt;C/&gt;&lt;D&gt;Content of D&lt;/D&gt;&lt;/B&gt;&lt;E&gt;&lt;F&gt;Content of F&lt;/F&gt;&lt;G/&gt;&lt;/E&gt;&lt;/A&gt;
</pre> <h2>SEE ALSO</h2>
<p>XML::LibXML</p>
<p>The Python module lxml.etree &lt;http://lxml.de/tutorial.html&gt;</p> <h2>AUTHOR</h2>
<p>Toru Hisai &lt;mailto:toru@torus.jp&gt;</p>
<p>Namespace and non-element support by Dorian Taylor &lt;mailto:dorian@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008, 2012 by Toru Hisai</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
