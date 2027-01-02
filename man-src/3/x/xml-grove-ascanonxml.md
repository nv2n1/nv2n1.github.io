---
title: "XML::Grove::AsCanonXML(3)"
name: "xml-grove-ascanonxml"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grove-ascanonxml/"
description: "XML::Grove::AsCanonXML – output XML objects in canonical XML"
---

<p>XML::Grove::AsCanonXML – output XML objects in canonical XML</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Grove::AsCanonXML;
 # Using as_canon_xml method on XML::Grove objects:
 $string = $xml_object-&gt;as_canon_xml( OPTIONS );
 # Using an XML::Grove::AsCanonXML instance:
 $writer = XML::Grove::AsCanonXML-&gt;new( OPTIONS );
 $string = $writer-&gt;as_canon_xml($xml_object);
 $writer-&gt;as_canon_xml($xml_object, $file_handle);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Grove::AsCanonXML&quot; will return a string or write a stream of canonical XML for an XML object and it's content (if any).</p>
<p>&quot;XML::Grove::AsCanonXML&quot; objects hold the options used for writing the XML objects. Options can be supplied when the the object is created,</p>

<pre>    $writer = XML::Grove::AsCanonXML-&gt;new( Comments =&gt; 1 );
</pre>
<p>or modified at any time before writing an XML object by setting the option directly in the `$writer' hash.</p> <h2>OPTIONS</h2>
<dl> 
<dt>Comments</dt> 
<dd>By default comments are not written to the output. Setting comment to TRUE will include comments in the output.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Parser</b>(3), <b>XML::Grove</b>(3).</p>
<p>James Clark's Canonical XML definition &lt;http://www.jclark.com/xml/canonxml.html&gt;</p>
