---
title: "Net::OAuth::Client(3)"
name: "net-oauth-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth-client/"
description: "Net::OAuth::Client – OAuth 1.0A Client"
---

<p>Net::OAuth::Client – OAuth 1.0A Client</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OAuth::Client;
  # client_id is the Consumer Key, client_secret the Consumer Secret.
  # Framework-agnostic: supply your own redirect and session handling.
  my $client = Net::OAuth::Client-&gt;new(
      $client_id,
      $client_secret,
      site               =&gt; 'https://provider.example/',
      request_token_path =&gt; '/oauth/request_token',
      authorize_path     =&gt; '/oauth/authorize',
      access_token_path  =&gt; '/oauth/access_token',
      callback           =&gt; 'https://you.example/auth/callback',
      session            =&gt; \&amp;session,
  );
  # 1. Send the user to the provider to authorize.
  $client-&gt;authorize_url;
  # 2. They return to your callback with oauth_token and oauth_verifier.
  my $access_token = $client-&gt;get_access_token($token, $verifier);
  # 3. Use the access token to fetch a protected resource.
  my $response = $access_token-&gt;get('/profile');
  die $response-&gt;status_line unless $response-&gt;is_success;
  print $response-&gt;decoded_content;</code></pre><h2>DESCRIPTION</h2>
<p>Net::OAuth::Client represents an OAuth client or consumer.</p>
<p>WARNING: Net::OAuth::Client is alpha code. The rest of Net::OAuth is quite stable but this particular module is new, and is under-documented and under-tested.</p> <h2>METHODS</h2>
<dl> 
<dt>new($client_id, $client_secret, %params)</dt> 
<dd>Create a new Client</dd>
</dl> <ul> <li>$client_id <p>AKA Consumer Key - you get this from the service provider when you register your application.</p> </li> <li>$client_secret <p>AKA Consumer Secret - you get this from the service provider when you register your application.</p> </li> <li>$params{site}</li> <li>$params{request_token_path}</li> <li>$params{authorize_path}</li> <li>$params{access_token_path}</li> <li>$params{callback}</li> <li>$params{session}</li> <li>$params{allow_v1a_downgrade} <p>Permit the fallback to OAuth 1.0 described in &quot;OAUTH 1.0A AND THE CALLBACK CONFIRMATION&quot;. Off by default.</p> </li>
</ul>  <h3>OAUTH 1.0A AND THE CALLBACK CONFIRMATION</h3>
<p>Passing a &quot;callback&quot; to &quot;new&quot; selects OAuth 1.0a. In 1.0a the service provider echoes &quot;oauth_callback_confirmed&quot; in its request token response, and later hands the user back with an &quot;oauth_verifier&quot; that the client must present when it exchanges the request token for an access token.</p>
<p>If the provider's request token response does not contain &quot;oauth_callback_confirmed&quot;, this client cannot use 1.0a. It used to drop back to plain OAuth 1.0 by itself, and that fallback was invisible: the access token request is then built from the 1.0 message class, which has no &quot;verifier&quot; parameter, so &quot;oauth_verifier&quot; is quietly left off the wire even when the caller passed one to &quot;get_access_token&quot;. The verifier is exactly what 1.0a added to stop an attacker starting a flow, getting a victim to authorize the attacker's request token, and then completing the exchange - so an application that asked for 1.0a and silently got 1.0 is open to that, with nothing to tell it so.</p>
<p>&quot;get_request_token&quot; now croaks in that situation instead. An application that has to talk to a provider which is not 1.0a can opt in with</p>

<pre>  allow_v1a_downgrade =&gt; 1
</pre>
<p>which restores the fallback and warns rather than dying.</p> <h2>AUTHOR</h2>
<p>Originally by Keith Grennan &lt;foss@nearlyfree.org&gt;</p>
<p>Currently maintained by Robert Rothenberg &lt;perl@rhizomnic.com&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007-2012, 2024-2026 Keith Grennan</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
