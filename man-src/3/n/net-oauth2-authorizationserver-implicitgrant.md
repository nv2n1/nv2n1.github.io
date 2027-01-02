---
title: "Net::OAuth2::AuthorizationServer::ImplicitGrant(3)"
name: "net-oauth2-authorizationserver-implicitgrant"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth2-authorizationserver-implicitgrant/"
description: "Net::OAuth2::AuthorizationServer::ImplicitGrant – OAuth2 Resource Owner Implicit Grant"
---

<p>Net::OAuth2::AuthorizationServer::ImplicitGrant – OAuth2 Resource Owner Implicit Grant</p>
<p>You &quot;SHOULD NOT&quot; use this grant type (see &lt;https://tools.ietf.org/html/draft-ietf-oauth-security-topics-15&gt;)</p> <h2>SYNOPSIS</h2>
<pre><code>  my $Grant = Net::OAuth2::AuthorizationServer::ImplicitGrant-&gt;new(
    clients =&gt; {
      TrendyNewService =&gt; {
        # optional
        redirect_uri  =&gt; 'https://...',
        # optional
        scopes        =&gt; {
          post_images   =&gt; 1,
          annoy_friends =&gt; 1,
        },
      },
    }
  );
  # verify a client against known clients
  my ( $is_valid,$error,$scopes ) = $Grant-&gt;verify_client(
    client_id     =&gt; $client_id,
    redirect_uri  =&gt; $uri,                     # optional
    scopes        =&gt; [ qw/ list of scopes / ], # optional
  );
  if ( ! $Grant-&gt;login_resource_owner ) {
    # resource owner needs to login
    ...
  }
  # have resource owner confirm (and perhaps modify) scopes
  my ( $confirmed,$error,$scopes_ref ) = $Grant-&gt;confirm_by_resource_owner(
    client_id       =&gt; $client_id,
    scopes          =&gt; [ qw/ list of scopes / ],
  );
  # generate a token
  my $token = $Grant-&gt;token(
    client_id       =&gt; $client_id,
    scopes          =&gt; $scopes_ref,
    redirect_uri    =&gt; $redirect_uri,
    user_id         =&gt; $user_id,      # optional
        jwt_claims_cb   =&gt; sub { ... },   # optional, see jwt_claims_cb in Manual
  );
  # store access token
  $Grant-&gt;store_access_token(
    client_id         =&gt; $client,
    access_token      =&gt; $access_token,
    scopes            =&gt; $scopes_ref,
  );
  # verify an access token
  my ( $is_valid,$error ) = $Grant-&gt;verify_access_token(
    access_token     =&gt; $access_token,
    scopes           =&gt; $scopes_ref,
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the OAuth2 &quot;Resource Owner Implicit Grant&quot; flow as described at &lt;http://tools.ietf.org/html/rfc6749#section-4.2&gt;.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Along with those detailed at &quot;CONSTRUCTOR ARGUMENTS&quot; in Net::OAuth2::AuthorizationServer::Manual the following are supported by this grant type:</p> <h2>CALLBACK FUNCTIONS</h2>
<p>The following callbacks are supported by this grant type:</p>

<pre>  verify_client_cb
  login_resource_owner_cb
  confirm_by_resource_owner_cb
  store_access_token_cb
  verify_access_token_cb
</pre>
<p>Please see &quot;CALLBACK FUNCTIONS&quot; in Net::OAuth2::AuthorizationServer::Manual for documentation on each callback function.</p> <h2>AUTHOR</h2>
<p>Lee Johnson - &quot;leejo@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. If you would like to contribute documentation or file a bug report then please raise an issue / pull request:</p>

<pre>    https://github.com/Humanstate/net-oauth2-authorizationserver
</pre>
