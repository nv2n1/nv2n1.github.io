---
title: "SOAP::WSDL::Expat::Message2Hash(3)"
name: "soap-wsdl-expat-message2hash"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-expat-message2hash/"
description: "SOAP::WSDL::Expat::Message2Hash – Convert SOAP messages to perl hash refs"
---

<p>SOAP::WSDL::Expat::Message2Hash – Convert SOAP messages to perl hash refs</p> <h2>SYNOPSIS</h2>
<pre><code> my $parser = SOAP::WSDL::Expat::MessageParser-&gt;new({
    class_resolver =&gt; 'My::Resolver'
 });
 $parser-&gt;parse( $xml );
 my $obj = $parser-&gt;get_data();</code></pre><h2>DESCRIPTION</h2>
<p>Real fast expat based SOAP message parser.</p>
<p>See SOAP::WSDL::Manual::Parser for details.</p> <h2>Bugs and Limitations</h2>
<ul> <li>Ignores all namespaces</li> <li>Ignores all attributes</li> <li>Does not handle mixed content</li> <li>The SOAP header is ignored</li>
</ul> <h2>AUTHOR</h2>
<p>Replace the whitespace by @ for E-Mail Address.</p>

<pre> Martin Kutter E&lt;lt&gt;martin.kutter fen-net.deE&lt;gt&gt;
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>Repository information</h2>
<pre> $Id: $
 $LastChangedDate: 2007-09-10 18:19:23 +0200 (Mo, 10 Sep 2007) $
 $LastChangedRevision: 218 $
 $LastChangedBy: kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Expat/MessageParser.pm $
</pre>
