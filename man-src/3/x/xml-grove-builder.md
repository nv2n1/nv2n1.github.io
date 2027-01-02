---
title: "XML::Grove::Builder(3)"
name: "xml-grove-builder"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grove-builder/"
description: "XML::Grove::Builder – PerlSAX handler for building an XML::Grove"
---

<p>XML::Grove::Builder – PerlSAX handler for building an XML::Grove</p> <h2>SYNOPSIS</h2>
<pre><code> use PerlSAXParser;
 use XML::Grove::Builder;
 $builder = XML::Grove::Builder-&gt;new();
 $parser = PerlSAXParser-&gt;new( Handler =&gt; $builder );
 $grove = $parser-&gt;parse( Source =&gt; [SOURCE] );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Grove::Builder&quot; is a PerlSAX handler for building an XML::Grove.</p>
<p>&quot;XML::Grove::Builder&quot; is used by creating a new instance of &quot;XML::Grove::Builder&quot; and providing it as the Handler for a PerlSAX parser. Calling `&quot;parse()&quot;' on the PerlSAX parser will return the grove built from that parse.</p> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Grove</b>(3), PerlSAX.pod</p>
<p>Extensible Markup Language (XML) &lt;http://www.w3c.org/XML&gt;</p>
