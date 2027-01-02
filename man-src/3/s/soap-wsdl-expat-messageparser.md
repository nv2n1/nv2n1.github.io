---
title: "SOAP::WSDL::Expat::MessageParser(3)"
name: "soap-wsdl-expat-messageparser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-expat-messageparser/"
description: "SOAP::WSDL::Expat::MessageParser – Convert SOAP messages to custom object trees"
---

<p>SOAP::WSDL::Expat::MessageParser – Convert SOAP messages to custom object trees</p> <h2>SYNOPSIS</h2>
<pre><code> my $parser = SOAP::WSDL::Expat::MessageParser-&gt;new({
    class_resolver =&gt; 'My::Resolver'
 });
 $parser-&gt;parse( $xml );
 my $obj = $parser-&gt;get_data();</code></pre><h2>DESCRIPTION</h2>
<p>Real fast expat based SOAP message parser.</p>
<p>See SOAP::WSDL::Manual::Parser for details.</p> <h3>Skipping unwanted items</h3>
<p>Sometimes there's unnecessary information transported in SOAP messages.</p>
<p>To skip XML nodes (including all child nodes), just edit the type map for the message, set the type map entry to '__SKIP__', and comment out all child elements you want to skip.</p> <h2>Bugs and Limitations</h2>
<ul> <li>Ignores all namespaces</li> <li>Does not handle mixed content</li> <li>The SOAP header is ignored</li>
</ul> <h2>AUTHOR</h2>
<p>Replace the whitespace by @ for E-Mail Address.</p>

<pre> Martin Kutter E&lt;lt&gt;martin.kutter fen-net.deE&lt;gt&gt;
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>Repository information</h2>
<pre> $Id: MessageParser.pm 851 2009-05-15 22:45:18Z kutterma $
 $LastChangedDate: 2009-05-16 00:45:18 +0200 (Sa, 16. Mai 2009) $
 $LastChangedRevision: 851 $
 $LastChangedBy: kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Expat/MessageParser.pm $
</pre>
