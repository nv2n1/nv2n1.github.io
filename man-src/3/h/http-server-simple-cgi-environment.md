---
title: "HTTP::Server::Simple::CGI::Environment(3)"
name: "http-server-simple-cgi-environment"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-server-simple-cgi-environment/"
description: "HTTP::Server::Simple::CGI::Environment – a HTTP::Server::Simple mixin to provide the CGI protocol"
---

<p>HTTP::Server::Simple::CGI::Environment – a HTTP::Server::Simple mixin to provide the CGI protocol</p> <h2>DESCRIPTION</h2>
<p>This mixin abstracts the CGI protocol out from HTTP::Server::Simple::CGI so that it's easier to provide your own CGI handlers with HTTP::Server::Simple which <b>don't</b> use CGI.pm</p> <h3>setup_environment</h3>
<p>&quot;setup_environemnt&quot; is usually called in the superclass's accept_hook</p>
<p>This routine in this sub-class clears the environment to the start-up state.</p> <h3>setup_server_url</h3>
<p>Sets up the &quot;SERVER_URL&quot; environment variable</p> <h3>setup_environment_from_metadata</h3>
<p>This method sets up CGI environment variables based on various meta-headers, like the protocol, remote host name, request path, etc.</p>
<p>See the docs in HTTP::Server::Simple for more detail.</p> <h3>header</h3>
<p>&quot;header&quot; turns a single HTTP headers into CGI environment variables.</p>
