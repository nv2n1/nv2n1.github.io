---
title: "XML::Perl2SAX(3)"
name: "xml-perl2sax"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-perl2sax/"
description: "XML::SAX2Perl – translate Perl SAX methods to Java/CORBA style methods"
---

<p>XML::SAX2Perl -- translate Perl SAX methods to Java/CORBA style methods</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Perl2SAX;
 $perl2sax = XML::Perl2SAX(handler =&gt; $java_style_handler);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Perl2SAX&quot; is a SAX filter that translates Perl style SAX methods to Java/CORBA style method calls. This module performs the inverse operation from &quot;XML::SAX2Perl&quot;.</p>
<p>&quot;Perl2SAX&quot; is a Perl SAX document handler. The `&quot;new&quot;' method takes a `&quot;handler&quot;' argument that is a Java/CORBA style handler that the new Perl2SAX instance will call. The SAX interfaces are defined at &lt;http://www.megginson.com/SAX/&gt;.</p> <h2>AUTHOR</h2>
<p>Ken MacLeod &lt;ken@bitsko.slc.ut.us&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Perl2SAX</b>(3).</p>

<pre> Extensible Markup Language (XML) &lt;http://www.w3c.org/XML/&gt;
 Simple API for XML (SAX) &lt;http://www.megginson.com/SAX/&gt;
</pre>
