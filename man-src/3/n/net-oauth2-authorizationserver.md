---
title: "Net::OAuth2::AuthorizationServer(3)"
name: "net-oauth2-authorizationserver"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth2-authorizationserver/"
description: "Net::OAuth2::AuthorizationServer – Easier implementation of an OAuth2 Authorization Server"
---

<p>Net::OAuth2::AuthorizationServer – Easier implementation of an OAuth2 Authorization Server</p> <h2>VERSION</h2>
<p>0.28</p> <h2>SYNOPSIS</h2>
<pre><code>    my $Server = Net::OAuth2::AuthorizationServer-&gt;new;
    my $Grant  = $Server-&gt;$grant_type(
        ...
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module is the gateway to the various OAuth2 grant flows, as documented at &lt;https://tools.ietf.org/html/rfc6749&gt;. Each module implements a specific grant flow and is designed to &quot;just work&quot; with minimal detail and effort.</p>
<p>Please see Net::OAuth2::AuthorizationServer::Manual for more information on how to use this module and the various grant types. You should use the manual in conjunction with the grant type module you are using to understand how to override the defaults if the &quot;just work&quot; mode isn't good enough for you.</p> <h2>GRANT TYPES</h2> <h3>auth_code_grant</h3>
<p>OAuth Authorisation Code Grant as document at &lt;http://tools.ietf.org/html/rfc6749#section-4.1&gt;.</p>
<p>See Net::OAuth2::AuthorizationServer::AuthorizationCodeGrant.</p> <h3>implicit_grant</h3>
<p>OAuth Implicit Grant as document at &lt;https://tools.ietf.org/html/rfc6749#section-4.2&gt;.</p>
<p>See Net::OAuth2::AuthorizationServer::ImplicitGrant.</p> <h3>password_grant</h3>
<p>OAuth Resource Owner Password Grant as document at &lt;http://tools.ietf.org/html/rfc6749#section-4.3&gt;.</p>
<p>See Net::OAuth2::AuthorizationServer::PasswordGrant.</p> <h3>client_credentials_grant</h3>
<p>OAuth Client Credentials Grant as document at &lt;http://tools.ietf.org/html/rfc6749#section-4.4&gt;.</p>
<p>See Net::OAuth2::AuthorizationServer::ClientCredentialsGrant.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::OAuth2::Server - A Mojolicious plugin using this module</p>
<p>Crypt::JWT - encode/decode JWTs</p> <h2>AUTHOR &amp; CONTRIBUTORS</h2>
<p>Lee Johnson - &quot;leejo@cpan.org&quot;</p>
<p>With contributions from:</p>
<p>Martin Renvoize - &quot;martin.renvoize@ptfs-europe.com&quot;</p>
<p>Pierre VIGIER - &quot;pierre.vigier@gmail.com&quot;</p>
<p>Ian Sillitoe - &lt;https://github.com/sillitoe&gt;</p>
<p>Mirko Tietgen - mirko@abunchofthings.net</p>
<p>Dylan William Hardison - dylan@hardison.net</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. If you would like to contribute documentation or file a bug report then please raise an issue / pull request:</p>

<pre>    https://github.com/Humanstate/net-oauth2-authorizationserver
</pre>
