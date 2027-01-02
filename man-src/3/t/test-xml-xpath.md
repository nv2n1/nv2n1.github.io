---
title: "Test::XML::XPath(3)"
name: "test-xml-xpath"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-xml-xpath/"
description: "Test::XML::XPath – Test XPath assertions"
---

<p>Test::XML::XPath – Test XPath assertions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::XML::XPath tests =&gt; 3;
  like_xpath( '&lt;foo /&gt;', '/foo' );   # PASS
  like_xpath( '&lt;foo /&gt;', '/bar' );   # FAIL
  unlike_xpath( '&lt;foo /&gt;', '/bar' ); # PASS
  is_xpath( '&lt;foo&gt;bar&lt;/foo&gt;', '/foo', 'bar' ); # PASS
  is_xpath( '&lt;foo&gt;bar&lt;/foo&gt;', '/bar', 'foo' ); # FAIL
  # More interesting examples of xpath assertions.
  my $xml = '&lt;foo attrib="1"&gt;&lt;bish&gt;&lt;bosh args="42"&gt;pub&lt;/bosh&gt;&lt;/bish&gt;&lt;/foo&gt;';
  # Do testing for attributes.
  like_xpath( $xml, '/foo[@attrib="1"]' ); # PASS
  # Find an element anywhere in the document.
  like_xpath( $xml, '//bosh' ); # PASS
  # Both.
  like_xpath( $xml, '//bosh[@args="42"]' ); # PASS</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to assert statements about your XML in the form of XPath statements. You can say that a piece of XML must contain certain tags, with so-and-so attributes, etc. It will try to use any installed XPath module that it knows about. Currently, this means XML::LibXML and XML::XPath, in that order.</p>
<p><b>NB</b>: Normally in XPath processing, the statement occurs from a <i>context</i> node. In the case of <b>like_xpath()</b>, the context node will always be the root node. In practice, this means that these two statements are identical:</p>

<pre>   # Absolute path.
   like_xpath( '&lt;foo/&gt;', '/foo' );
   # Path relative to root.
   like_xpath( '&lt;foo/&gt;', 'foo' );
</pre>
<p>It's probably best to use absolute paths everywhere in order to keep things simple.</p>
<p><b>NB</b>: Beware of specifying attributes. Because they use an @-sign, perl will complain about trying to interpolate arrays if you don't escape them or use single quotes.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>like_xpath ( XML, XPATH [, NAME ] )</dt> 
<dd>Assert that XML (a string containing XML) matches the statement XPATH. NAME is the name of the test. <p>Returns true or false depending upon test success.</p> </dd> 
<dt>unlike_xpath ( XML, XPATH [, NAME ] )</dt> 
<dd>This is the reverse of <b>like_xpath()</b>. The test will only pass if XPATH <i>does not</i> generates any matches in XML. <p>Returns true or false depending upon test success.</p> </dd> 
<dt>is_xpath ( XML, XPATH, EXPECTED [, NAME ] )</dt> 
<dd>Evaluates XPATH against XML, and pass the test if the is EXPECTED. Uses <b>findvalue()</b> internally. <p>Returns true or false depending upon test success.</p> </dd> 
<dt>set_xpath_processor ( CLASS )</dt> 
<dd>Set the class name of the XPath processor used. It is up to you to ensure that this class is loaded.</dd>
</dl>
<p>In all cases, XML must be well formed, or the test will fail.</p> <h2>SEE ALSO</h2>
<p>Test::XML.</p>
<p>XML::XPath, which is the basis for this module.</p>
<p>If you are not conversant with XPath, there are many tutorials available on the web. Google will point you at them. The first one that I saw was: &lt;http://www.zvon.org/xxl/XPathTutorial/&gt;, which appears to offer interactive XPath as well as the tutorials.</p> <h2>AUTHOR</h2>
<p>Dominic Mitchell &lt;cpan2 (at) semantico.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002 by semantico</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
