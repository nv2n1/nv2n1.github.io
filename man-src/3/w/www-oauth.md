---
title: "WWW::OAuth(3)"
name: "www-oauth"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-oauth/"
description: "WWW::OAuth – Portable OAuth 1.0 authentication"
---

<p>WWW::OAuth – Portable OAuth 1.0 authentication</p> <h2>SYNOPSIS</h2>
<pre><code> use WWW::OAuth;
 
 my $oauth = WWW::OAuth-&gt;new(
   client_id =&gt; $client_id,
   client_secret =&gt; $client_secret,
   token =&gt; $token,
   token_secret =&gt; $token_secret,
 );
 
 # Just retrieve authorization header
 my $auth_header = $oauth-&gt;authorization_header($http_request, { oauth_callback =&gt; $url });
 $http_request-&gt;header(Authorization =&gt; $auth_header);
 
 # HTTP::Tiny
 use HTTP::Tiny;
 my $res = $oauth-&gt;authenticate(Basic =&gt; { method =&gt; 'GET', url =&gt; $url })
   -&gt;request_with(HTTP::Tiny-&gt;new);
 
 # HTTP::Request
 use HTTP::Request::Common;
 use LWP::UserAgent;
 my $res = $oauth-&gt;authenticate(GET $url)-&gt;request_with(LWP::UserAgent-&gt;new);
 
 # Mojo::Message::Request
 use Mojo::UserAgent;
 my $tx = $ua-&gt;build_tx(get =&gt; $url);
 $tx = $oauth-&gt;authenticate($tx-&gt;req)-&gt;request_with(Mojo::UserAgent-&gt;new);</code></pre><h2>DESCRIPTION</h2>
<p>WWW::OAuth implements OAuth 1.0 request authentication according to RFC 5849 &lt;http://tools.ietf.org/html/rfc5849&gt; (sometimes referred to as OAuth 1.0A). It does not implement the user agent requests needed for the complete OAuth 1.0 authorization flow; it only prepares and signs requests, leaving the rest up to your application. It can authenticate requests for LWP::UserAgent, Mojo::UserAgent, HTTP::Tiny, and can be extended to operate on other types of requests.</p>
<p>Some user agents can be configured to automatically authenticate each request with a WWW::OAuth object.</p>

<pre> # LWP::UserAgent
 my $ua = LWP::UserAgent-&gt;new;
 $ua-&gt;add_handler(request_prepare =&gt; sub { $oauth-&gt;authenticate($_[0]) });
 
 # Mojo::UserAgent
 my $ua = Mojo::UserAgent-&gt;new;
 $ua-&gt;on(start =&gt; sub { $oauth-&gt;authenticate($_[1]-&gt;req) });
</pre> <h2>RETRIEVING ACCESS TOKENS</h2>
<p>The process of retrieving access tokens and token secrets for authorization on behalf of a user may differ among various APIs, but it follows this general format (error checking is left as an exercise to the reader):</p>

<pre> use WWW::OAuth;
 use WWW::OAuth::Util 'form_urldecode';
 use HTTP::Tiny;
 my $ua = HTTP::Tiny-&gt;new;
 my $oauth = WWW::OAuth-&gt;new(
   client_id =&gt; $client_id,
   client_secret =&gt; $client_secret,
 );
 
 # Request token request
 my $res = $oauth-&gt;authenticate({ method =&gt; 'POST', url =&gt; $request_token_url },
   { oauth_callback =&gt; $callback_url })-&gt;request_with($ua);
 my %res_data = @{form_urldecode $res-&gt;{content}};
 my ($request_token, $request_secret) = @res_data{'oauth_token','oauth_token_secret'};
</pre>
<p>Now, the returned request token must be used to construct a URL for the user to go to and authorize your application. The exact method differs by API. The user will usually be redirected to the $callback_url passed earlier after authorizing, with a verifier token that can be used to retrieve the access token and secret.</p>

<pre> # Access token request
 $oauth-&gt;token($request_token);
 $oauth-&gt;token_secret($request_secret);
 my $res = $oauth-&gt;authenticate({ method =&gt; 'POST', url =&gt; $access_token_url },
   { oauth_verifier =&gt; $verifier_token })-&gt;request_with($ua);
 my %res_data = @{form_urldecode $res-&gt;{content}};
 my ($access_token, $access_secret) = @res_data{'oauth_token','oauth_token_secret'};
</pre>
<p>Finally, the access token and secret can now be stored and used to authorize your application on behalf of this user.</p>

<pre> $oauth-&gt;token($access_token);
 $oauth-&gt;token_secret($access_secret);
</pre> <h2>ATTRIBUTES</h2>
<p>WWW::OAuth implements the following attributes.</p> <h3>client_id</h3>
<pre> my $client_id = $oauth-&gt;client_id;
 $oauth        = $oauth-&gt;client_id($client_id);
</pre>
<p>Client ID used to identify application (sometimes called an API key or consumer key). Required for all requests.</p> <h3>client_secret</h3>
<pre> my $client_secret = $oauth-&gt;client_secret;
 $oauth            = $oauth-&gt;client_secret($client_secret);
</pre>
<p>Client secret used to authenticate application (sometimes called an API secret or consumer secret). Required for all requests.</p> <h3>token</h3>
<pre> my $token = $oauth-&gt;token;
 $oauth    = $oauth-&gt;token($token);
</pre>
<p>Request or access token used to identify resource owner. Leave undefined for temporary credentials requests (request token requests).</p> <h3>token_secret</h3>
<pre> my $token_secret = $oauth-&gt;token_secret;
 $oauth           = $oauth-&gt;token_secret($token_secret);
</pre>
<p>Request or access token secret used to authenticate on behalf of resource owner. Leave undefined for temporary credentials requests (request token requests).</p> <h3>signature_method</h3>
<pre> my $method = $oauth-&gt;signature_method;
 $oauth     = $oauth-&gt;signature_method($method);
</pre>
<p>Signature method, can be &quot;PLAINTEXT&quot;, &quot;HMAC-SHA1&quot;, &quot;RSA-SHA1&quot;, or a custom signature method. For &quot;RSA-SHA1&quot; or custom signature methods, a &quot;signer&quot; must be provided. Defaults to &quot;HMAC-SHA1&quot;.</p> <h3>signer</h3>
<pre> my $signer = $oauth-&gt;signer;
 $oauth     = $oauth-&gt;signer(sub {
   my ($base_str, $client_secret, $token_secret) = @_;
   ...
   return $signature;
 });
</pre>
<p>Coderef which implements the &quot;signature_method&quot;. A default signer is provided for signature methods &quot;PLAINTEXT&quot; and &quot;HMAC-SHA1&quot;; this attribute is required for other signature methods. For signature method &quot;RSA-SHA1&quot;, this attribute may also be an object which has a &quot;sign&quot; method like Crypt::OpenSSL::RSA.</p>
<p>The signer is passed the computed signature base string, the client secret, and (if present) the token secret, and must return the signature string.</p> <h2>METHODS</h2>
<p>WWW::OAuth implements the following methods.</p> <h3>authenticate</h3>
<pre> $container = $oauth-&gt;authenticate($container, \%oauth_params);
 my $container = $oauth-&gt;authenticate($http_request, \%oauth_params);
 my $container = $oauth-&gt;authenticate(Basic =&gt; { method =&gt; 'GET', url =&gt; $url }, \%oauth_params);
</pre>
<p>Wraps the HTTP request in a container with &quot;oauth_request&quot; in WWW::OAuth::Util, then sets the Authorization header using &quot;authorization_header&quot; to sign the request for OAuth 1.0. An optional hashref of OAuth parameters will be passed through to &quot;authorization_header&quot;. Returns the container object.</p> <h3>authorization_header</h3>
<pre> my $auth_header = $oauth-&gt;authorization_header($container, \%oauth_params);
 my $auth_header = $oauth-&gt;authorization_header($http_request, \%oauth_params);
 my $auth_header = $oauth-&gt;authorization_header(Basic =&gt; { method =&gt; 'GET', url =&gt; $url }, \%oauth_params);
</pre>
<p>Forms an OAuth 1.0 signed Authorization header for the passed request. As in &quot;authenticate&quot;, the request may be specified in any form accepted by &quot;oauth_request&quot; in WWW::OAuth::Util. OAuth protocol parameters (starting with &quot;oauth_&quot; or the special parameter &quot;realm&quot;) may be optionally specified in a hashref and will override any generated protocol parameters of the same name (they should not be present in the request URL or body parameters). Returns the signed header value.</p> <h2>HTTP REQUEST CONTAINERS</h2>
<p>Request containers provide a unified interface for &quot;authenticate&quot; to parse and update HTTP requests. They must perform the Role::Tiny role WWW::OAuth::Request. Custom container classes can be instantiated directly or via &quot;oauth_request&quot; in WWW::OAuth::Util.</p> <h3>Basic</h3>
<p>WWW::OAuth::Request::Basic contains the request attributes directly, for user agents such as HTTP::Tiny that do not use request objects.</p> <h3>HTTP_Request</h3>
<p>WWW::OAuth::Request::HTTP_Request wraps a HTTP::Request object, which is compatible with several user agents including LWP::UserAgent, HTTP::Thin, and Net::Async::HTTP.</p> <h3>Mojo</h3>
<p>WWW::OAuth::Request::Mojo wraps a Mojo::Message::Request object, which is used by Mojo::UserAgent via Mojo::Transaction.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p>
<p>This module was developed primarily to interface with the Twitter API, which is now functionally unusable, so further development of this module is unlikely without another use case.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>Net::OAuth, Mojolicious::Plugin::OAuth2</p>
