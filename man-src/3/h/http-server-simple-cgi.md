---
title: "HTTP::Server::Simple::CGI(3)"
name: "http-server-simple-cgi"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-server-simple-cgi/"
description: "HTTP::Server::Simple::CGI – CGI.pm-style version of HTTP::Server::Simple"
---

<p>HTTP::Server::Simple::CGI – CGI.pm-style version of HTTP::Server::Simple</p> <h2>DESCRIPTION</h2>
<p>HTTP::Server::Simple was already simple, but some smart-ass pointed out that there is no CGI in HTTP, and so this module was born to isolate the CGI.pm-related parts of this handler.</p> <h3>accept_hook</h3>
<p>The accept_hook in this sub-class clears the environment to the start-up state.</p> <h3>post_setup_hook</h3>
<p>Initializes the global CGI object, as well as other environment settings.</p> <h3>cgi_class [Classname]</h3>
<p>Gets or sets the class to use for creating the $cgi object passed to &quot;handle_request&quot;.</p>
<p>Called with a single argument, it sets the coderef. Called with no arguments, it returns this field's current value.</p>
<p>To provide an initialization subroutine to be run in the post_setup_hook, see &quot;cgi_init&quot;.</p>
<p>e.g.</p>

<pre>    $server-&gt;cgi_class('CGI');
    $server-&gt;cgi_init(sub {
        require CGI;
        CGI::initialize_globals();
    });
</pre>
<p>or, if you want to use CGI::Simple,</p>

<pre>    $server-&gt;cgi_class('CGI::Simple');
    $server-&gt;cgi_init(sub {
        require CGI::Simple;
    });
</pre> <h3>cgi_init [CODEREF]</h3>
<p>A coderef to run in the post_setup_hook.</p>
<p>Called with a single argument, it sets the coderef. Called with no arguments, it returns this field's current value.</p> <h3>setup</h3>
<p>This method sets up CGI environment variables based on various meta-headers, like the protocol, remote host name, request path, etc.</p>
<p>See the docs in HTTP::Server::Simple for more detail.</p> <h3>handle_request CGI</h3>
<p>This routine is called whenever your server gets a request it can handle.</p>
<p>It's called with a CGI object that's been pre-initialized. You want to override this method in your subclass</p> <h3>handler</h3>
<p>Handler implemented as part of HTTP::Server::Simple API</p>
