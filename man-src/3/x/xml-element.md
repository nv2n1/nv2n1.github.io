---
title: "XML::Element(3)"
name: "xml-element"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-element/"
description: "XML::Element – XML elements with the same interface as HTML::Element"
---

<p>XML::Element – XML elements with the same interface as HTML::Element</p> <h2>SYNOPSIS</h2>
<pre><code>  [See HTML::Element]</code></pre><h2>METHODS AND ATTRIBUTES</h2> <h3>delete_ignorable_whitespace</h3>
<p>TODO: test and document this: with no tagname set, assumes ALL all-whitespace nodes are ignorable!</p> <h3>endtag</h3>
<p>Redirects to endtag_XML</p> <h3>starttag</h3>
<p>Redirects to starttag_XML</p> <h3>as_XML</h3>
<pre>  $s = $doc-&gt;as_XML()
</pre>
<p>Returns a string representing in XML the element and its descendants.</p> <h3>starttag_XML</h3>
<pre>  $start = $doc-&gt;starttag_XML();
</pre>
<p>Returns a string representing the complete start tag for the element. Except for CDATA.</p> <h3>endtag_XML</h3>
<pre>  $end = $doc-&gt;endtag_XML();
</pre>
<p>Returns a string representing the complete end tag for this element. I.e., &quot;&lt;/&quot;, tag name, and &quot;&gt;&quot;. Except for CDATA.</p> <h2>DESCRIPTION</h2>
<p>This is just a subclass of HTML::Element. It works basically the same as HTML::Element, except that tagnames and attribute names aren't forced to lowercase, as they are in HTML::Element.</p>
<p>HTML::Element describes everything you can do with this class.</p> <h2>CAVEATS</h2>
<p>Has currently no handling of namespaces.</p> <h2>SEE ALSO</h2>
<p>XML::TreeBuilder for a class that actually builds XML::Element structures.</p>
<p>HTML::Element for all documentation.</p>
<p>XML::DOM and XML::Twig for other XML document tree interfaces.</p>
<p>XML::Generator for more fun.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2000,2004 Sean M. Burke. All rights reserved. Copyright (c) 2010,2011,2013 Jeff Fearn. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Current Author: 	Jeff Fearn &lt;jfearn@cpan.org&gt;.</p>
<p>Former Authors: 	Sean M. Burke, &lt;sburke@cpan.org&gt;</p>
