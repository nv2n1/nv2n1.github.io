---
title: "XML::RSS::LibXML::MagicElement(3)"
name: "xml-rss-libxml-magicelement"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rss-libxml-magicelement/"
description: "XML::RSS::LibXML::MagicElement – Represent A Non-Trivial RSS Element"
---

<p>XML::RSS::LibXML::MagicElement – Represent A Non-Trivial RSS Element</p> <h2>SYNOPSIS</h2>
<pre><code>  us XML::RS::LibXML::MagicElement;
  my $xml = XML::RSS::LibXML::MagicElement-&gt;new(
    content =&gt; $textContent,
    attributes =&gt; \@attributes
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module is a handy object that allows users to access non-trivial RSS elements in XML::RSS style. For example, suppose you have an RSS feed with an element like the following:</p>

<pre>  &lt;channel&gt;
    &lt;title&gt;Example&lt;/title&gt;
    &lt;tag attr1=&quot;foo&quot; attr2=&quot;bar&quot;&gt;baz&lt;/tag&gt;
    ...
  &lt;/channel&gt;
</pre>
<p>While it is simple to access the title element like this:</p>

<pre>  $rss-&gt;{channel}-&gt;{title};
</pre>
<p>It was slightly non-trivial for the second tag. With this module, &lt;tag&gt; is parsed as a XML::RSS::LibXML::MagicElement object and then you can access all the elements like so:</p>

<pre>  $rss-&gt;{channel}-&gt;{tag};  # &quot;baz&quot;
  $rss-&gt;{channel}-&gt;{tag}-&gt;{attr1}; # &quot;foo&quot;
  $rss-&gt;{channel}-&gt;{tag}-&gt;{attr2}; # &quot;bar&quot;
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new MagicElement object.</p> <h3>attributes</h3>
<p>Returns the list of attributes associated with this element</p> <h3>toString</h3>
<p>Returns the string representation of this object. By default we use the &quot;text content&quot; of the found tag, but for XML::RSS compatibility, we use the concatenation of the attributes if no content is found.</p> <h2>AUTHOR</h2>
<p>Copyright 2005 Daisuke Maki &lt;dmaki@cpan.org&gt;. All rights reserved.</p>
<p>Development partially funded by Brazil, Ltd. &lt;http://b.razil.jp&gt;</p>
