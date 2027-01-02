---
title: "SOAP::WSDL::Client::Base(3)"
name: "soap-wsdl-client-base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-client-base/"
description: "SOAP::WSDL::Client::Base – Factory class for WSDL-based SOAP access"
---

<p>SOAP::WSDL::Client::Base – Factory class for WSDL-based SOAP access</p> <h2>SYNOPSIS</h2>
<pre><code> package MySoapInterface;
 use SOAP::WSDL::Client::Base;
 __PACKAGE__-&gt;__create_methods( qw(one two three) );
 1;</code></pre><h2>DESCRIPTION</h2>
<p>Factory class for creating interface classes. Should probably be renamed to SOAP::WSDL::Factory::Interface...</p> <h2>METHODS</h2> <h3>call</h3>
<p>Abstraction layer method between the generated interfaces and SOAP::WSDL::Client.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: Base.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Client/Base.pm $
</pre>
