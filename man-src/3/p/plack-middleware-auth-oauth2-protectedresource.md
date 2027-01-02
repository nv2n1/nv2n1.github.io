---
title: "Plack::Middleware::Auth::OAuth2::ProtectedResource(3)"
name: "plack-middleware-auth-oauth2-protectedresource"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-auth-oauth2-protectedresource/"
description: "Plack::Middleware::Auth::OAuth2::ProtectedResource – middleware for OAuth 2.0 Protected Resource endpoint"
---

<p>Plack::Middleware::Auth::OAuth2::ProtectedResource – middleware for OAuth 2.0 Protected Resource endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>    my $app = sub {...};
    builder {
        enable "Plack::Middleware::Auth::OAuth2::ProtectedResource",
            data_handler =&gt; "YourApp::DataHandler",
            error_uri    =&gt; q{http://example.org/error/description};
        enable "Plack::Middleware::JSONP";
        enable "Plack::Middleware::ContentLength";
        $app;
    };
    # and on your controller
    $plack_request-&gt;env-&gt;{REMOTE_USER};
    $plack_request-&gt;env-&gt;{X_OAUTH_CLIENT_ID};
    $plack_request-&gt;env-&gt;{X_OAUTH_SCOPE};</code></pre><h2>DESCRIPTION</h2>
<p>middleware for OAuth 2.0 Protected Resource endpoint</p> <h2>METHODS</h2> <h3>call( $env )</h3>
<p>This method parses access token. If access token is valid, authorization information are set to environment variables.</p> <h2>ENV VALUES</h2>
<p>After successful verifying authorization within middleware layer, Following 3 type of values are set in env.</p>
<dl> 
<dt>REMOTE_USER</dt> 
<dd>Identifier of user who grant the client to access the user's protected resource that is stored on service provider.</dd> 
<dt>X_OAUTH_CLIENT</dt> 
<dd>Identifier of the client that accesses to user's protected resource on beharf of the user.</dd> 
<dt>X_OAUTH_SCOPE</dt> 
<dd>Scope parameter that represents what kind of resources that the user grant client to access.</dd>
</dl> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
