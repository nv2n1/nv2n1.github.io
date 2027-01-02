---
title: "Mojolicious::Plugin::OAuth2::Mock(3)"
name: "mojolicious-plugin-oauth2-mock"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-oauth2-mock/"
description: "Mojolicious::Plugin::OAuth2::Mock – Mock an Oauth2 and/or OpenID Connect provider"
---

<p>Mojolicious::Plugin::OAuth2::Mock – Mock an Oauth2 and/or OpenID Connect provider</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Plugin::OAuth2::Mock;
  use Mojolicious;
  my $app = Mojolicious-&gt;new;
  Mojolicious::Plugin::OAuth2::Mock-&gt;apply_to($app);</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::OAuth2::Mock is an EXPERIMENTAL module to make it easier to test your Mojolicious::Plugin::OAuth2 based code.</p> <h2>METHODS</h2> <h3>apply_to</h3>
<pre>  Mojolicious::Plugin::OAuth2::Mock-&gt;apply_to($app, \%provider_args);
  $mock-&gt;apply_to($app, \%provider_args);
</pre>
<p>Used to add mocked routes to a Mojolicious application, based on all the keys in %provider_args that end with &quot;_url&quot;. Example:</p>

<pre>  * authorize_url              =&gt; /mocked/oauth/authorize
  * authorization_endpoint_url =&gt; /mocked/oauth2/authorize
  * end_session_endpoint_url   =&gt; /mocked/oauth2/logout
  * issuer_url                 =&gt; /mocked/oauth2/v2.0
  * jwks_url                   =&gt; /mocked/oauth2/keys
  * token_url                  =&gt; /mocked/oauth/token
  * token_endpoint_url         =&gt; /mocked/oauth2/token
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::OAuth2.</p>
