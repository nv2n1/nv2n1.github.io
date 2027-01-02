---
title: "SOAP::WSDL::Expat::WSDLParser(3)"
name: "soap-wsdl-expat-wsdlparser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-expat-wsdlparser/"
description: "SOAP::WSDL::Expat::WSDLParser – Parse WSDL files into object trees"
---

<p>SOAP::WSDL::Expat::WSDLParser – Parse WSDL files into object trees</p> <h2>SYNOPSIS</h2>
<pre><code> my $parser = SOAP::WSDL::Expat::WSDLParser-&gt;new();
 $parser-&gt;parse( $xml );
 my $obj = $parser-&gt;get_data();</code></pre><h2>DESCRIPTION</h2>
<p>WSDL parser used by SOAP::WSDL.</p> <h2>AUTHOR</h2>
<p>Replace the whitespace by @ for E-Mail Address.</p>

<pre> Martin Kutter E&lt;lt&gt;martin.kutter fen-net.deE&lt;gt&gt;
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>Repository information</h2>
<pre> $Id: WSDLParser.pm 851 2009-05-15 22:45:18Z kutterma $
 $LastChangedDate: 2009-05-16 00:45:18 +0200 (Sa, 16. Mai 2009) $
 $LastChangedRevision: 851 $
 $LastChangedBy: kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Expat/WSDLParser.pm $
</pre>
