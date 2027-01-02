---
title: "XML::Compile::SOAP::Util(3)"
name: "xml-compile-soap-util"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap-util/"
description: "XML::Compile::SOAP::Util – general purpose routines for XML::Compile::SOAP"
---

<p>XML::Compile::SOAP::Util – general purpose routines for XML::Compile::SOAP</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::SOAP::Util
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code> use XML::Compile::SOAP::Util qw/:soap11 WSDL11/;</code></pre><h2>DESCRIPTION</h2>
<p>This module collects functions which are useful on many places in the SOAP implementation, just as XML::Compile::Util does for general XML implementations (often you will needs things from both).</p>
<p>On the moment, only a long list of constant URIs are exported.</p> <h2>FUNCTIONS</h2> <h3>Constants</h3>
<p>The export TAG &quot;:soap11&quot; groups the SOAP version 1.1 related exported constants &quot;SOAP11ENV&quot;, &quot;SOAP11ENC&quot;, actor &quot;SOAP11NEXT&quot;, and http indicator &quot;SOAP11HTTP&quot;.</p>
<p>The export TAG &quot;:wsdl11&quot; groups the exported WSDL version 1.1 related constants &quot;WSDL11&quot;, &quot;WSDL11SOAP&quot;, &quot;WSDL11HTTP&quot;, &quot;WSDL11MIME&quot;, &quot;WSDL11SOAP12&quot;.</p>
<p>The export TAG &quot;:daemon&quot; refers currently only to the constant &quot;MSEXT&quot;, which refers to the MicroSoft Extension Framework namespace.</p>
<p>Besides, this tag also defines namespaces for server implementations: &quot;XC_DAEMON_NS&quot; refers to the XML::Compile::SOAP::Daemon server.</p>
<p>The export TAG &quot;:xop10&quot; refers to &quot;XOP10&quot;, &quot;XMIME10&quot; and &quot;XMIME11&quot;</p> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
