---
title: "POE::Component::Server::SOAP::Response(3)"
name: "poe-component-server-soap-response"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-server-soap-response/"
description: "POE::Component::Server::SOAP::Response – Emulates a SimpleHTTP::Response object, used to store SOAP data"
---

<p>POE::Component::Server::SOAP::Response – Emulates a SimpleHTTP::Response object, used to store SOAP data</p> <h2>SYNOPSIS</h2>
<pre><code>        use POE::Component::Server::SOAP;
        # Get the response object from SOAP
        my $response = $_[ARG0];
        print $response-&gt;soapmethod;</code></pre><h2>DESCRIPTION</h2>
<pre>        This module is used as a drop-in replacement, because we need to store some SOAP data for the response.
</pre> <h3>METHODS</h3>
<pre>        # Get the response object from SOAP
        my $response = $_[ARG0];
        $response-&gt;soaprequest()        # Returns the original HTTP::Request object from SimpleHTTP
        $response-&gt;soapservice()        # Returns the service that triggered this SOAP instance
        $response-&gt;soapmethod()         # Returns the method that triggered this SOAP instance
        $response-&gt;soapuri()            # Returns the original URI of the request without the method
        $response-&gt;soapheaders()        # Returns an arrayref of SOAP::Header objects ( undef if none )
        $response-&gt;soapbody()           # Returns the body as a hashref ( undef if no arguments )
</pre> <h3>EXPORT</h3>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<pre>        L&lt;POE::Component::Server::SimpleHTTP&gt;
        L&lt;POE::Component::Server::SimpleHTTP::Connection&gt;
        L&lt;POE::Component::Server::SOAP&gt;
        L&lt;SOAP::Lite&gt;
</pre> <h2>AUTHOR</h2>
<p>Apocalypse &lt;apocal@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009 by Apocalypse</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
