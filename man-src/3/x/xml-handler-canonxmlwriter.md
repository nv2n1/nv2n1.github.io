---
title: "XML::Handler::CanonXMLWriter(3)"
name: "xml-handler-canonxmlwriter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-handler-canonxmlwriter/"
description: "XML::Handler::CanonXMLWriter – output XML in canonical XML format"
---

<p>XML::Handler::CanonXMLWriter – output XML in canonical XML format</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Handler::CanonXMLWriter;
 $writer = XML::Handler::CanonXMLWriter OPTIONS;
 $parser-&gt;parse(Handler =&gt; $writer);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Handler::CanonXMLWriter&quot; is a PerlSAX handler that will return a string or write a stream of canonical XML for an XML instance and it's content.</p>
<p>&quot;XML::Handler::CanonXMLWriter&quot; objects hold the options used for writing the XML objects. Options can be supplied when the the object is created,</p>

<pre>    $writer = new XML::Handler::CanonXMLWriter PrintComments =&gt; 1;
</pre>
<p>or modified at any time before calling the parser's `&quot;parse()&quot;' method:</p>

<pre>    $writer-&gt;{PrintComments} = 0;
</pre> <h2>OPTIONS</h2>
<dl> 
<dt>IOHandle</dt> 
<dd>IOHandle contains a handle for writing the canonical XML to. If an IOHandle is not provided, the canonical XML string will be returned from `&quot;parse()&quot;'.</dd> 
<dt>PrintComments</dt> 
<dd>By default comments are not written to the output. Setting comment to a true value will include comments in the output.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), PerlSAX</p>
<p>James Clark's Canonical XML definition &lt;http://www.jclark.com/xml/canonxml.html&gt;</p>
