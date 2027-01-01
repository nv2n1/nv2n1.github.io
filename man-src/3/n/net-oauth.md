---
title: "Net::OAuth(3)"
name: "net-oauth"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth/"
description: "Net::OAuth – OAuth 1.0 for Perl"
---

<p>Net::OAuth – OAuth 1.0 for Perl</p> <h2>SYNOPSIS</h2>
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
  print $response-&gt;decoded_content;</code></pre><h2>IMPORTANT</h2>
<p>Net::OAuth provides a low-level API for reading and writing OAuth messages.</p>
<p>You probably should start with Net::OAuth::Client.</p> <h2>ABSTRACT</h2>
<p>OAuth is</p>
<p>&quot;An open protocol to allow secure API authentication in a simple and standard method from desktop and web applications.&quot;</p>
<p>In practical terms, OAuth is a mechanism for a Consumer to request protected resources from a Service Provider on behalf of a user.</p>
<p>Please refer to the OAuth spec: &lt;http://oauth.net/documentation/spec&gt;</p>
<p>Net::OAuth provides:</p>
<ul> <li>classes that encapsulate OAuth messages (requests and responses).</li> <li>message signing</li> <li>message serialization and parsing.</li> <li>2-legged requests (aka. tokenless requests, aka. consumer requests), see &quot;CONSUMER REQUESTS&quot;</li>
</ul>
<p>Net::OAuth does not provide:</p>
<ul> <li>Consumer or Service Provider encapsulation</li> <li>token/nonce/key storage/management</li>
</ul> <h2>DESCRIPTION</h2> <h3>OAUTH MESSAGES</h3>
<p>An OAuth message is a set of key-value pairs. The following message types are supported:</p>
<p>Requests</p>
<ul> <li>Request Token (Net::OAuth::RequestTokenRequest)</li> <li>Access Token (Net::OAuth::AccessTokenRequest)</li> <li>User Authentication (Net::OAuth::UserAuthRequest)</li> <li>Protected Resource (Net::OAuth::ProtectedResourceRequest)</li> <li>Consumer Request (Net::OAuth::ConsumerRequest) (2-legged / token-less request)</li>
</ul>
<p>Responses</p>
<ul> <li>Request Token (Net::OAuth::RequestTokenResponse)</li> <li>Access Token (Net::OAuth:AccessTokenResponse)</li> <li>User Authentication (Net::OAuth::UserAuthResponse)</li>
</ul>
<p>Each OAuth message type has one or more required parameters, zero or more optional parameters, and most allow arbitrary parameters.</p>
<p>All OAuth requests must be signed by the Consumer. Responses from the Service Provider, however, are not signed.</p>
<p>To create a message, the easiest way is to use the factory methods (Net::OAuth-&gt;request, Net::OAuth-&gt;response, Net::OAuth-&gt;message). The following method invocations are all equivalent:</p>

<pre> $request = Net::OAuth-&gt;request('user authentication')-&gt;new(%params);
 $request = Net::OAuth-&gt;request('user_auth')-&gt;new(%params);
 $request = Net::OAuth-&gt;request('UserAuth')-&gt;new(%params);
 $request = Net::OAuth-&gt;message('UserAuthRequest')-&gt;new(%params);
</pre>
<p>The more verbose way is to use the class directly:</p>

<pre> use Net::OAuth::UserAuthRequest;
 $request = Net::OAuth::UserAuthRequest-&gt;new(%params);
</pre>
<p>You can also create a message by deserializing it from a Authorization header, URL, query hash, or POST body</p>

<pre> $request = Net::OAuth-&gt;request('protected resource')-&gt;from_authorization_header($ENV{HTTP_AUTHORIZATION}, %api_params);
 $request = Net::OAuth-&gt;request('protected resource')-&gt;from_url($url, %api_params);
 $request = Net::OAuth-&gt;request('protected resource')-&gt;from_hash({$q-&gt;Vars}, %api_params); # CGI
 $request = Net::OAuth-&gt;request('protected resource')-&gt;from_hash($c-&gt;request-&gt;params, %api_params); # Catalyst
 $response = Net::OAuth-&gt;response('request token')-&gt;from_post_body($response_content, %api_params);
</pre>
<p>Note that the deserialization methods (as opposed to <b>new()</b>) expect OAuth protocol parameters to be prefixed with 'oauth_', as you would expect in a valid OAuth message.</p>
<p>Before sending a request, the Consumer must first sign it:</p>

<pre> $request-&gt;sign;
</pre>
<p>When receiving a request, the Service Provider should first verify the signature, and should say which signature methods it is willing to accept:</p>

<pre> $request = Net::OAuth-&gt;request('protected resource')-&gt;from_authorization_header(
     $ENV{HTTP_AUTHORIZATION},
     %api_params,
     allowed_signature_methods =&gt; [qw/HMAC-SHA1 HMAC-SHA256/],
 );
 die &quot;Signature verification failed&quot; unless $request-&gt;verify;
</pre>
<p>See &quot;VERIFYING MESSAGES&quot; for why the second part matters.</p> <h3>VERIFYING MESSAGES</h3>
<p>&quot;oauth_signature_method&quot; is a message parameter: it is chosen by whoever sent the message, and on the receiving side it arrives from the network along with the signature it describes. &quot;verify&quot; dispatches on it, so without an &quot;allowed_signature_methods&quot; list the sender is choosing which algorithm - and therefore which key - the receiver checks their signature with.</p>
<p>That is a real problem for a Service Provider deployed with RSA-SHA1, because it holds only the Consumer's <b>public</b> key. An attacker who sends &quot;oauth_signature_method=HMAC-SHA1&quot; instead moves verification onto the symmetric path, whose key &quot;signature_key&quot; in Net::OAuth::Request derives from &quot;consumer_secret&quot; and &quot;token_secret&quot; - fields RSA-SHA1 does not use and which such a deployment has no reason to keep secret. The equivalent downgrade between two symmetric methods (HMAC-SHA256 to HMAC-SHA1, or to PLAINTEXT) is weaker but is the same mechanism.</p>
<p>Pass &quot;allowed_signature_methods&quot; as an API parameter to any message you are going to &quot;verify&quot;:</p>

<pre> allowed_signature_methods =&gt; [qw/RSA-SHA1/]
</pre>
<p>&quot;verify&quot; croaks if the message names anything else. Deployments that cannot reach every call site - because verification happens inside a framework or a wrapper module - can set the process-wide default instead:</p>

<pre> @Net::OAuth::ALLOWED_SIGNATURE_METHODS = qw/RSA-SHA1/;
</pre>
<p>An &quot;allowed_signature_methods&quot; on the message overrides that default.</p>
<p>If neither is set, &quot;verify&quot; croaks. There is no method it could safely assume on your behalf: only you know which one your Consumers registered with, and taking the answer from the message is the problem this list exists to solve.</p>
<p>Signing is not affected: a Consumer choosing the method for a message it is about to send is choosing for itself, not on someone else's behalf.</p>
<p><i>Upgrading</i></p>
<p>This is a breaking change. Before this release &quot;verify&quot; took the algorithm from the message; every existing caller is therefore unpinned, and will croak until it says what it accepts. The migration is one parameter per verifying call site, or one package variable per process, naming the method your Consumers already use - for the great majority of deployments:</p>

<pre> @Net::OAuth::ALLOWED_SIGNATURE_METHODS = qw/HMAC-SHA1/;
</pre>
<p>The break is deliberate: a warning would have left every deployment that does not read release notes verifying with an attacker-chosen algorithm.</p>
<p>When sending a message the last step is to serialize it and send it to wherever it needs to go. The following serialization methods are available:</p>

<pre> $response-&gt;to_post_body # a application/x-www-form-urlencoded POST body
 $request-&gt;to_url # the query string of a URL
 $request-&gt;to_authorization_header # the value of an HTTP Authorization header
 $request-&gt;to_hash # a hash that could be used for some other serialization
</pre> <h3>API PARAMETERS vs MESSAGE PARAMETERS</h3>
<p>Net::OAuth defines 'message parameters' as parameters that are part of the transmitted OAuth message. These include any protocol parameter (prefixed with 'oauth_' in the message), and any additional message parameters (the extra_params hash).</p>
<p>'API parameters' are parameters required to build a message object that are not transmitted with the message, e.g. consumer_secret, token_secret, request_url, request_method.</p>
<p>There are various methods to inspect a message class to see what parameters are defined:</p>

<pre> $request-&gt;required_message_params;
 $request-&gt;optional_message_params;
 $request-&gt;all_message_params;
 $request-&gt;required_api_params;
 $request-&gt;optional_api_params;
 $request-&gt;all_api_params;
 $request-&gt;all_params;
</pre>
<p>E.g.</p>

<pre> use Net::OAuth;
 use Data::Dumper;
 print Dumper(Net::OAuth-&gt;request(&quot;protected resource&quot;)-&gt;required_message_params);
 $VAR1 = [
          'consumer_key',
          'signature_method',
          'timestamp',
          'nonce',
          'token'
        ];
</pre> <h3>ACCESSING PARAMETERS</h3>
<p>All parameters can be get/set using accessor methods. E.g.</p>

<pre> my $consumer_key = $request-&gt;consumer_key;
 $request-&gt;request_method('POST');
</pre> <h3>THE REQUEST_URL PARAMETER</h3>
<p>Any query parameters in the request_url are removed and added to the extra_params hash when generating the signature.</p>
<p>E.g. the following requests are pretty much equivalent:</p>

<pre> my $request = Net::OAuth-&gt;request('Request Token')-&gt;new(
  %params,
  request_url =&gt; 'https://photos.example.net/request_token',
  extra_params =&gt; {
   foo =&gt; 'bar'
  },
);
 my $request = Net::OAuth-&gt;request('Request Token')-&gt;new(
  %params,
  request_url =&gt; 'https://photos.example.net/request_token?foo=bar',
 );
</pre>
<p>Calling $request-&gt;request_url will still return whatever you set it to originally. If you want to get the request_url with the query parameters removed, you can do:</p>

<pre>    my $url = $request-&gt;normalized_request_url;
</pre> <h3>SIGNATURE METHODS</h3>
<p>The following signature methods are supported:</p>
<ul> <li>PLAINTEXT</li> <li>HMAC-SHA1</li> <li>HMAC-SHA256</li> <li>RSA-SHA1</li>
</ul>
<p>The signature method is determined by the value of the signature_method parameter that is passed to the message constructor.</p>
<p>If an unknown signature method is specified, the signing/verification will throw an exception.</p>
<p><i>PLAINTEXT SIGNATURES</i></p>
<p>This method is a trivial signature which adds no security. Not recommended.</p>
<p><i>HMAC-SHA1 SIGNATURES</i></p>
<p>This method is available if you have Digest::SHA installed. This is by far the most commonly used method.</p>
<p><i>HMAC-SHA256 SIGNATURES</i></p>
<p>This method is available if you have Digest::SHA installed.</p>
<p><i>RSA-SHA1 SIGNATURES</i></p>
<p>To use RSA-SHA1 signatures, pass in a Crypt::OpenSSL::RSA object (or any object that can do $o-&gt;sign($str) and/or $o-&gt;verify($str, $sig))</p>
<p>E.g.</p>
<p>Consumer:</p>

<pre> use Crypt::OpenSSL::RSA;
 use File::Slurp;
 $keystring = read_file('private_key.pem');
 $private_key = Crypt::OpenSSL::RSA-&gt;new_private_key($keystring);
 $request = Net::OAuth-&gt;request('request token')-&gt;new(%params);
 $request-&gt;sign($private_key);
</pre>
<p>Service Provider:</p>

<pre> use Crypt::OpenSSL::RSA;
 use File::Slurp;
 $keystring = read_file('public_key.pem');
 $public_key = Crypt::OpenSSL::RSA-&gt;new_public_key($keystring);
 $request = Net::OAuth-&gt;request('request token')-&gt;new(
     %params,
     allowed_signature_methods =&gt; ['RSA-SHA1'],
 );
 if (!$request-&gt;verify($public_key)) {
        die &quot;Signature verification failed&quot;;
 }
</pre>
<p>A Service Provider deployed this way holds only the Consumer's public key, so it is the deployment with the most to lose from letting the message choose the algorithm: without &quot;allowed_signature_methods&quot; a request naming HMAC-SHA1 would be checked against &quot;consumer_secret&quot;, which RSA-SHA1 does not use and such a deployment has no reason to keep secret. See &quot;VERIFYING MESSAGES&quot;.</p>
<p>Note that you can pass the key in as a parameter called 'signature_key' to the message constructor, rather than passing it to the sign/verify method, if you like.</p> <h3>CONSUMER REQUESTS</h3>
<p>To send a request without including a token, use a Consumer Request:</p>

<pre>    my $request = Net::OAuth-&gt;request('consumer')-&gt;new(
            consumer_key =&gt; 'dpf43f3p2l4k3l03',
            consumer_secret =&gt; 'kd94hf93k423kf44',
            request_url =&gt; 'http://provider.example.net/profile',
            request_method =&gt; 'GET',
            signature_method =&gt; 'HMAC-SHA1',
            timestamp =&gt; '1191242096',
            nonce =&gt; 'kllo9940pd9333jh',
    );
    $request-&gt;sign;
</pre>
<p>See Net::OAuth::ConsumerRequest</p> <h3>I18N</h3>
<p>Per the OAuth spec, when making the signature Net::OAuth first encodes parameters to UTF-8. This means that any parameters you pass to Net::OAuth, if they might be outside of ASCII character set, should be run through <b>Encode::decode()</b> (or an equivalent PerlIO layer) first to decode them to Perl's internal character structure.</p> <h3>OAUTH 1.0A</h3>
<p>Background:</p>
<p>&lt;http://mojodna.net/2009/05/20/an-idiots-guide-to-oauth-10a.html&gt;</p>
<p>&lt;http://oauth.googlecode.com/svn/spec/core/1.0a/drafts/3/oauth-core-1_0a.html&gt;</p>
<p>Net::OAuth defaults to OAuth 1.0 spec compliance, and supports OAuth 1.0 Rev A with an optional switch:</p>

<pre> use Net::OAuth
 $Net::OAuth::PROTOCOL_VERSION = Net::OAuth::PROTOCOL_VERSION_1_0A;
</pre>
<p>It is recommended that any new projects use this switch if possible, and existing projects move to supporting this switch as soon as possible. Probably the easiest way for existing projects to do this is to turn on the switch and run your test suite. The Net::OAuth constructor will throw an exception where the new protocol parameters (callback, callback_confirmed, verifier) are missing.</p>
<p>Internally, the Net::OAuth::Message constructor checks $Net::OAuth::PROTOCOL_VERSION and attempts to load the equivalent subclass in the Net::OAuth::V1_0A:: namespace. So if you instantiate a Net::OAuth::RequestTokenRequest object, you will end up with a Net::OAuth::V1_0A::RequestTokenRequest (a subclass of Net::OAuth::RequestTokenRequest) if the protocol version is set to PROTOCOL_VERSION_1_0A. You can also select a 1.0a subclass on a per-message basis by passing</p>

<pre>    protocol_version =&gt; Net::OAuth::PROTOCOL_VERSION_1_0A
</pre>
<p>in the API parameters hash.</p>
<p>If you are not sure whether the entity you are communicating with is 1.0A compliant, you can try instantiating a 1.0A message first and then fall back to 1.0 if that fails:</p>

<pre>    use Net::OAuth
    $Net::OAuth::PROTOCOL_VERSION = Net::OAuth::PROTOCOL_VERSION_1_0A;
    my $is_oauth_1_0 = 0;
    my $response = eval{Net::OAuth-&gt;response('request token')-&gt;from_post_body($res-&gt;content)};
    if ($@) {
        if ($@ =~ /Missing required parameter 'callback_confirmed'/) {
            # fall back to OAuth 1.0
            $response = Net::OAuth-&gt;response('request token')-&gt;from_post_body(
                $res-&gt;content,
                protocol_version =&gt; Net::OAuth::PROTOCOL_VERSION_1_0
            );
            $is_oauth_1_0 = 1; # from now on treat the server as OAuth 1.0 compliant
        }
        else {
            die $@;
        }
    }
</pre>
<p>At some point in the future, Net::OAuth will default to Net::OAuth::PROTOCOL_VERSION_1_0A.</p> <h2>SEE ALSO</h2>
<p>&lt;http://oauth.net&gt;</p>
<p>Check out Net::OAuth::Simple - it has a simpler API that may be more to your liking</p>
<p>Check out Net::Twitter::OAuth for a Twitter-specific OAuth API</p>
<p>Check out WWW::Netflix::API for a Netflix-specific OAuth API</p> <h2>TODO</h2>
<ul> <li>Support for repeating/multivalued parameters</li> <li>Add convenience methods for SPs <p>Something like:</p>  <pre>    # direct from CGI.pm object
    $request = Net::OAuth-&gt;request('Request Token')-&gt;from_cgi_query($cgi, %api_params);
    # direct from Catalyst::Request object
    $request = Net::OAuth-&gt;request('Request Token')-&gt;from_catalyst_request($c-&gt;req, %api_params);
    # from Auth header and GET and POST params in one
    local $/;
    my $post_body = &lt;STDIN&gt;;
    $request = Net::OAuth-&gt;request('Request Token')-&gt;from_auth_get_and_post(
        $ENV{HTTP_AUTHORIZATION},
        $ENV{QUERY_STRING},
        $post_body,
        %api_params
    );
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Originally by Keith Grennan &lt;foss@nearlyfree.org&gt;</p>
<p>Currently maintained by Robert Rothenberg &lt;perl@rhizomnic.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Adam Taylor</p>
<p>Brad Whitaker</p>
<p>Cosimo Streppone &lt;cosimo@cpan.org&gt;</p>
<p>Daisuke Maki</p>
<p>Gregor Herrmann</p>
<p>James Raspass &lt;jraspass@gmail.com&gt;</p>
<p>Jeff Dairiki</p>
<p>Jens Rehsack</p>
<p>Katou Akira</p>
<p>Masayoshi Sekimura</p>
<p>Marc Mims</p>
<p>Mike Schleif</p>
<p>Nobuo Danjou</p>
<p>Pattawan Gerlings-Kaewduangdee (oiami)</p>
<p>Sergey Romanov &lt;sromanov-dev@yandex.ru&gt;</p>
<p>Shawn Moore &lt;cpan@sartak.org&gt;</p>
<p>Simon Wistow</p>
<p>Tomaž Šolc &lt;avian@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007-2012, 2024-2026 Keith Grennan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
