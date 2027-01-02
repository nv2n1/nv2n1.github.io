---
title: "SOAP::WSDL::Expat::MessageStreamParser(3)"
name: "soap-wsdl-expat-messagestreamparser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-expat-messagestreamparser/"
description: "SOAP::WSDL::Expat::MessageStreamParser – Convert SOAP messages to custom object trees"
---

<p>SOAP::WSDL::Expat::MessageStreamParser – Convert SOAP messages to custom object trees</p> <h2>SYNOPSIS</h2>
<pre><code> my $lwp = LWP::UserAgent-&gt;new();
 my $parser = SOAP::WSDL::Expat::MessageParser-&gt;new({
    class_resolver =&gt; 'My::Resolver'
 });
 my $chunk_parser = $parser-&gt;init();
 # process response while it comes in, trying to read 32k chunks.
 $lwp-&gt;request( $request, sub { $chunk_parser-&gt;parse_more($_[0]) } , 32468 );
 $chunk_parser-&gt;parse_done();
 my $obj = $parser-&gt;get_data();</code></pre><h2>DESCRIPTION</h2>
<p>ExpatNB based parser for parsing huge documents.</p>
<p>See SOAP::WSDL::Manual::Parser for details.</p> <h2>Bugs and Limitations</h2>
<p>See SOAP::WSDL::Expat::MessageParser</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: MessageStreamParser.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Expat/MessageStreamParser.pm $
</pre>
