---
title: "Net::OAuth2::AuthorizationServer::AuthorizationCodeGrant(3)"
name: "net-oauth2-authorizationserver-authorizationcodegrant"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth2-authorizationserver-authorizationcodegrant/"
description: "Net::OAuth2::AuthorizationServer::AuthorizationCodeGrant – OAuth2 Authorization Code Grant"
---

<p>Net::OAuth2::AuthorizationServer::AuthorizationCodeGrant – OAuth2 Authorization Code Grant</p> <h2>SYNOPSIS</h2>
<pre><code>  my $Grant = Net::OAuth2::AuthorizationServer::AuthorizationCodeGrant-&gt;new(
    clients =&gt; {
      TrendyNewService =&gt; {
        client_secret =&gt; 'TopSecretClientSecret',
        scopes        =&gt; {
          post_images   =&gt; 1,
          annoy_friends =&gt; 1,
        },
      },
    }
  );
  # verify a client against known clients
  my ( $is_valid,$error ) = $Grant-&gt;verify_client(
    client_id =&gt; $client_id,
    scopes    =&gt; [ qw/ list of scopes / ],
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
    type            =&gt; 'auth', # one of: auth, access, refresh
    redirect_uri    =&gt; $redirect_uri,
    user_id         =&gt; $user_id,      # optional
        jwt_claims_cb   =&gt; sub { ... },   # optional, see jwt_claims_cb in Manual
  );
  # store the auth code
  $Grant-&gt;store_auth_code(
    auth_code       =&gt; $auth_code,
    client_id       =&gt; $client_id,
    redirect_uri    =&gt; $uri,
    scopes          =&gt; $scopes_ref,
  );
  # verify an auth code
  my ( $client,$error,$scope,$user_id ) = $Grant-&gt;verify_auth_code(
    client_id       =&gt; $client_id,
    client_secret   =&gt; $client_secret,
    auth_code       =&gt; $auth_code,
    redirect_uri    =&gt; $uri,
  );
  # store access token
  $Grant-&gt;store_access_token(
    client_id         =&gt; $client,
    auth_code         =&gt; $auth_code,
    access_token      =&gt; $access_token,
    refresh_token     =&gt; $refresh_token,
    scopes            =&gt; $scopes_ref,
    old_refresh_token =&gt; $old_refresh_token,
  );
  # verify an access token
  my ( $is_valid,$error ) = $Grant-&gt;verify_access_token(
    access_token     =&gt; $access_token,
    scopes           =&gt; [ qw/ list of scopes / ],
    is_refresh_token =&gt; 0,
  );
  # or:
  my ( $client,$error,$scope,$user_id ) = $Grant-&gt;verify_token_and_scope(
    refresh_token    =&gt; $refresh_token,
    auth_header      =&gt; $http_authorization_header,
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the OAuth2 &quot;Authorization Code Grant&quot; flow as described at &lt;http://tools.ietf.org/html/rfc6749#section-4.1&gt;.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Along with those detailed at &quot;CONSTRUCTOR ARGUMENTS&quot; in Net::OAuth2::AuthorizationServer::Manual the following are supported by this grant type:</p> <h3>auth_code_ttl</h3>
<p>The validity period of the generated authorization code in seconds. Defaults to 600 seconds (10 minutes)</p> <h2>CALLBACK FUNCTIONS</h2>
<p>The following callbacks are supported by this grant type:</p>

<pre>  verify_client_cb
  login_resource_owner_cb
  confirm_by_resource_owner_cb
  store_auth_code_cb
  verify_auth_code_cb
  store_access_token_cb
  verify_access_token_cb
</pre>
<p>Please see &quot;CALLBACK FUNCTIONS&quot; in Net::OAuth2::AuthorizationServer::Manual for documentation on each callback function.</p> <h2>AUTHOR</h2>
<p>Lee Johnson - &quot;leejo@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. If you would like to contribute documentation or file a bug report then please raise an issue / pull request:</p>

<pre>    https://github.com/Humanstate/net-oauth2-authorizationserver
</pre>
