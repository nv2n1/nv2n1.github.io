---
title: "Test::HTML::Content::XPathExtensions(3)"
name: "test-html-content-xpathextensions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-html-content-xpathextensions/"
description: "Test::HTML::Content::XPathExtensions – Perlish XPath extensions"
---

<p>Test::HTML::Content::XPathExtensions – Perlish XPath extensions</p> <h2>SYNOPSIS</h2>
<pre><code>  # This module patches the XML::XPath::Function namespace
  use Test::HTML::Content::XPathExtensions;</code></pre><h2>DESCRIPTION</h2>
<p>This is the module that provides RE support for XML::XPath and support for matching comments through the two functions &quot;matches&quot; and &quot;comment&quot;.</p>
<p>The two functions are modeled after what I found on the Saxon website on the &quot;fn:&quot; namespace :</p>
<ul> <li>http://saxon.sourceforge.net/saxon7.3.1/functions.html</li> <li>http://www.w3.org/TR/xquery-operators/</li>
</ul> <h3>EXPORT</h3>
<p>Nothing. It stomps over the XML::XPath::Function namespace.</p> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Max Maischein, corion@cpan.org</p> <h2>SEE ALSO</h2>
<p>XML::XPath</p>
