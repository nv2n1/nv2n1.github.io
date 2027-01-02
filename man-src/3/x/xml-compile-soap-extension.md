---
title: "XML::Compile::SOAP::Extension(3)"
name: "xml-compile-soap-extension"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap-extension/"
description: "XML::Compile::SOAP::Extension – plugins for standards"
---

<p>XML::Compile::SOAP::Extension – plugins for standards</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::SOAP::Extension is extended by
   XML::Compile::SOAP::WSA
   XML::Compile::Transport
</pre> <h2>SYNOPSIS</h2>
<pre><code> # only as base-class</code></pre><h2>DESCRIPTION</h2>
<p>This module defines hooks which are used to implement the SOAP and WSDL extensions. Hooks are created on critial spots, where additional standards play tricks with the logic of SOAP and WSDL. There are a lot of those standards, for instance Web Service Addressing (WSA, XML::Compile::SOAP::WSA)</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>XML::Compile::SOAP::Extension-&gt;<b>new</b>(%options)</dt> 

</dl> <h3>WSDL11</h3>
<dl> 
<dt>$obj-&gt;<b>wsdl11Init</b>($wsdl, $args)</dt> 
 
<dt>XML::Compile::SOAP::Extension-&gt;<b>wsdl11Init</b>($wsdl, $args)</dt> 
<dd>Do not use this hook for adding WSDLs or schemas, unless those are used to interpret $wsdl or SOAP files correctly.</dd>
</dl> <h3>SOAP11</h3>
<dl> 
<dt>$obj-&gt;<b>soap11ClientWrapper</b>($operation, $call, $args)</dt> 
 
<dt>$obj-&gt;<b>soap11HandlerWrapper</b>($operation, $callback, $args)</dt> 
<dd>Called before the handler is created, to influence the encoder and decoder. Returned is a wrapped callback, or the same.</dd> 
<dt>$obj-&gt;<b>soap11OperationInit</b>($operation, $args)</dt> 
 
<dt>XML::Compile::SOAP::Extension-&gt;<b>soap11OperationInit</b>($operation, $args)</dt> 
<dd>$args is a reference.</dd>
</dl> <h3>SOAP12</h3>
<dl> 
<dt>$obj-&gt;<b>soap12ClientWrapper</b>($operation, $call, $args)</dt> 
 
<dt>$obj-&gt;<b>soap12HandlerWrapper</b>($operation, $callback, $args)</dt> 
<dd>Called before the handler is created, to influence the encoder and decoder. Returned is a wrapped callback, or the same.</dd> 
<dt>$obj-&gt;<b>soap12OperationInit</b>($operation, $args)</dt> 
 
<dt>XML::Compile::SOAP::Extension-&gt;<b>soap12OperationInit</b>($operation, $args)</dt> 
<dd>$args is a reference.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
