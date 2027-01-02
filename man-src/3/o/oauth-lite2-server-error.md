---
title: "OAuth::Lite2::Server::Error(3)"
name: "oauth-lite2-server-error"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-server-error/"
description: "OAuth::Lite2::Server::Error – OAuth 2.0 server errors"
---

<p>OAuth::Lite2::Server::Error – OAuth 2.0 server errors</p> <h2>SYNOPSIS</h2>
<pre><code>    # At End-User Endpoint
    try {
        if ($something_wrong) {
            OAuth::Lite2::Server::Error::InvalidRequest-&gt;throw(
                description =&gt; q{Something wrong},
                # state     =&gt; q{foo},
            );
        }
    } catch {
        if ($_-&gt;isa("OAuth::Lite2::Server::Error")) {
            my $uri = URI-&gt;new( $client_callback_uri );
            my %error_params = ( error =&gt; $_-&gt;type );
            $error_params{error_description} = $_-&gt;description if $_-&gt;description;
            $error_params{state} = $_-&gt;state if $_-&gt;state;
            $uri-&gt;query_form(%error_params);
            $your_app-&gt;redirect( $uri-&gt;as_string );
        } else {
            # Internal Server Error
        }
    };
    # At token-endpoint
    try {
    } catch {
        if ($_-&gt;isa("OAuth::Lite2::Server::Error")) {
            my %error_params = ( error =&gt; $_-&gt;type );
            $error_params{error_description} = $_-&gt;description if $_-&gt;description;
            $error_params{scope} = $_-&gt;scope if $_-&gt;scope;
            $req-&gt;new_response($_-&gt;code,
                [ "Content-Type" =&gt; $formatter-&gt;type, "Cache-Control" =&gt; "no-store" ],
                [ $formatter-&gt;format(\%error_params) ],
            );
        } else {
            # rethrow
            die $_;
        }
    };</code></pre><h2>DESCRIPTION</h2>
<p>OAuth 2.0 error classes.</p>
<p>See &lt;http://tools.ietf.org/html/draft-ietf-oauth-v2-09&gt;, &lt;http://tools.ietf.org/html/rfc6749&gt;,</p> <h2>METHODS</h2>
<p>There are following errors</p> <h2>ERRORS</h2>
<dl> 
<dt>OAuth::Lite2::Server::Error::InvalidRequest</dt> 
 
<dt>OAuth::Lite2::Server::Error::InvalidClient</dt> 
 
<dt>OAuth::Lite2::Server::Error::UnauthorizedClient</dt> 
 
<dt>OAuth::Lite2::Server::Error::RedirectURIMismatch</dt> 
 
<dt>OAuth::Lite2::Server::Error::AccessDenied</dt> 
 
<dt>OAuth::Lite2::Server::Error::UnsupportedResponseType</dt> 
 
<dt>OAuth::Lite2::Server::Error::UnsupportedResourceType</dt> 
 
<dt>OAuth::Lite2::Server::Error::InvalidGrant</dt> 
 
<dt>OAuth::Lite2::Server::Error::UnsupportedGrantType</dt> 
 
<dt>OAuth::Lite2::Server::Error::InvalidScope</dt> 
 
<dt>OAuth::Lite2::Server::Error::InvalidToken</dt> 
 
<dt>OAuth::Lite2::Server::Error::ExpiredTokenLegacy</dt> 
 
<dt>OAuth::Lite2::Server::Error::ExpiredToken</dt> 
 
<dt>OAuth::Lite2::Server::Error::InsufficientScope</dt> 
 
<dt>OAuth::Lite2::Server::Error::InvalidServerState</dt> 
 
<dt>OAuth::Lite2::Server::Error::TemporarilyUnavailable</dt> 
 
<dt>OAuth::Lite2::Server::Error::ServerError</dt> 

</dl> <h2>AUTHOR</h2>
<p>Ryo Ito, &lt;ritou.06@gmail.com&gt;</p>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
