---
title: "Flickr::API(3)"
name: "flickr-api"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flickr-api/"
description: "Flickr::API – Perl interface to the Flickr API"
---

<p>Flickr::API – Perl interface to the Flickr API</p> <h2>SYNOPSIS</h2>
<h3>Using OAuth to call a <b>method</b> not requiring authentication</h3><pre><code>  use Flickr::API;
  my $api = Flickr::API-&gt;new({
        'consumer_key'    =&gt; 'your_api_key',
        'consumer_secret' =&gt; 'your_app_secret',
    });
  my $response = $api-&gt;execute_method('flickr.test.echo', {
        'foo' =&gt; 'bar',
        'baz' =&gt; 'quux',
    });
  my $config_file = $HOME/saved-flickr.st;
  $api-&gt;export_storable_config($config_file);</code></pre><h3>Non-OAuth method calling <b>method</b> not requiring authentication</h3><pre><code>  use Flickr::API;
  # key deprecated in favor of api_key
  # secret deprecated in favor of api_secret
  #
  my $api = Flickr::API-&gt;new({
        'api_key'    =&gt; 'your_api_key',
        'api_secret' =&gt; 'your_app_secret',
    });
  my $response = $api-&gt;execute_method('flickr.test.echo', {
        'foo' =&gt; 'bar',
        'baz' =&gt; 'quux',
    });</code></pre><h3>Alternatively, Using OAuth for non-authenticated <b>request</b></h3><pre><code>  use Flickr::API;
  use Flickr::API::Request;
  my $api = Flickr::API-&gt;new({'consumer_key' =&gt; 'your_api_key','consumer_secret' =&gt; 'your_app_secret'});
  my $request = Flickr::API::Request-&gt;new({
        'method' =&gt; 'flickr.test.echo',
        'args' =&gt; {},
    });
  my $response = $api-&gt;execute_request($request);</code></pre><h3>Authenticate an OAuth API Object starting with saved configuration</h3><pre><code>  use Flickr::API;
  use Term::ReadLine;
  my $config_file = "$ENV{HOME}/saved-flickr.st";
  my $term   = Term::ReadLine-&gt;new('Testing Flickr::API');
  $term-&gt;ornaments(0);
  my $api = Flickr::API-&gt;import_storable_config($config_file);
  my $rt_rc =  $api-&gt;oauth_request_token( { 'callback' =&gt; 'https://127.0.0.1/' } );
  my %request_token;
  if ( $rt_rc eq 'ok' ) {
      my $uri = $api-&gt;oauth_authorize_uri({ 'perms' =&gt; 'read' });
      my $prompt = "\n\n$uri\n\n" .
          "Copy the above url to a browser, and authenticate with Flickr\n" .
          "Press [ENTER] once you get the redirect: ";
      my $input = $term-&gt;readline($prompt);
      $prompt = "\n\nCopy the redirect URL from your browser and enter it\nHere: ";
      $input = $term-&gt;readline($prompt);
      chomp($input);
      my ($callback_returned,$token_received) = split(/\?/,$input);
      my (@parms) = split(/\&amp;/,$token_received);
      foreach my $pair (@parms) {
          my ($key,$val) = split(/=/,$pair);
          $key =~ s/oauth_//;
          $request_token{$key}=$val;
      }
  }
  my $ac_rc = $api-&gt;oauth_access_token(\%request_token);
  if ( $ac_rc eq 'ok' ) {
      $api-&gt;export_storable_config($config_file);
      my $response = $api-&gt;execute_method('flickr.auth.oauth.checkToken');
      my $hash_ref = $response-&gt;as_hash();
      $response    = $api-&gt;execute_method('flickr.prefs.getPrivacy');
      my $rsp_node = $response-&gt;as_tree();
  }</code></pre><h3>The OAuth authorization uri will look something like:</h3><pre><code>  https://api.flickr.com/services/oauth/authorize?oauth_token=12345678901234567-890abcdefedcba98&amp;perms=read</code></pre><h3>The callback is called with a token and verifier such as:</h3><pre><code>  https://127.0.0.1/?oauth_token=12345678901234567-890abcdefedcba98&amp;oauth_verifier=cafe12345678feed</code></pre><h2>DESCRIPTION</h2>
<p>An interface for using the Flickr API.</p>
<p>&quot;Flickr::API&quot; is a subclass of LWP::UserAgent, so all of the various proxy, request limits, caching, etc are available. &quot;Flickr::API&quot; can instantiate using either the Flickr Authentication (deprecated) or the OAuth Authentication. OAuth is handled using Net::OAuth.</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>&quot;new({ opt =&gt; 'value', ... })&quot;</dt> 
<dd>Returns as new Flickr::API object. The options are as follows:</dd>
</dl> <dl> 
<dt>either &quot;api_key&quot; for the Flickr auth or &quot;consumer_key&quot; for OAuth</dt> 
<dd>Your API key (one or the other form is required)</dd> 
<dt>either &quot;api_secret&quot; for the Flickr auth or &quot;consumer_secret&quot; for OAuth</dt> 
<dd>Your API key's secret (the one matching the api_key/consumer_key is required)</dd> 
<dt>&quot;rest_uri&quot; &amp; &quot;auth_uri&quot;</dt> 
<dd>Override the URIs used for contacting the API.</dd> 
<dt>&quot;lwpobj&quot;</dt> 
<dd>Base the &quot;Flickr::API&quot; on this object, instead of creating a new instance of LWP::UserAgent. This is useful for using the features of e.g. LWP::UserAgent::Cached.</dd> 
<dt>&quot;unicode&quot;</dt> 
<dd>This flag controls whether Flickr::API expects you to pass UTF-8 bytes (unicode=0, the default) or actual unicode strings (unicode=1) in the request.</dd> 
<dt>&quot;nonce&quot;, &quot;timestamp&quot;, &quot;request_method&quot;, &quot;signature_method&quot;, &quot;request_url&quot;</dt> 
<dd>These values are used by Net::OAuth to assemble and sign OAuth <i>consumer</i> request Flickr API calls. The defaults are usually fine.</dd> 
<dt>&quot;callback&quot;</dt> 
<dd>The callback is used in oauth authentication. When Flickr authorizes you, it returns the access token and access token secret in a callback URL. This defaults to https://127.0.0.1/</dd> 
<dt>&quot;token&quot; and &quot;token_secret&quot;</dt> 
<dd>These values are used by Net::OAuth to assemble and sign OAuth <i>protected resource</i> request Flickr API calls.</dd>
</dl> 
<dl> 
<dt>&quot;execute_method($method, $args)&quot;</dt> 
<dd>Constructs a Flickr::API::Request object and executes it, returning a Flickr::API::Response object.</dd> 
<dt>execute_request($request)</dt> 
<dd>Executes a Flickr::API::Request object, returning a Flickr::API::Response object. Calls are signed if a secret was specified when creating the Flickr::API object.</dd> 
<dt>&quot;request_auth_url($perms,$frob)&quot;</dt> 
<dd>Returns a URI object representing the URL that an application must redirect a user to for approving an authentication token. <p>$perms must be <b>read</b>, <b>write</b>, or <b>delete</b>.</p> <p>For web-based applications <i>$frob</i><i></i> is an optional parameter.</p> <p>Returns undef if a secret was not specified when creating the &quot;Flickr::API&quot; object.</p> </dd> 
<dt>&quot;export_config([$type,$params])&quot;</dt> 
<dd>Returns a hash of all or part of the persistent parts of the Flickr::API object with additional behaviors for Flickr::API objects using OAuth.</dd>
</dl> <dl> 
<dt>oauth message type: one of &quot;Consumer&quot;, &quot;Protected Resource&quot;, &quot;Request Token&quot;, &quot;Authorize User&quot; or &quot;Access Token&quot;</dt> 
<dd>This is one of the the message type that Net::OAuth handles. Message type is optional.</dd> 
<dt>oauth parameter set: &quot;message&quot; or &quot;API&quot; or undef.</dt> 
<dd>Net::OAuth will return message params, api params or all params depending on what is requested. All params is the default.</dd>
</dl> <p>If the Flickr::API object identifies as Flickr original authentication, return a hashref</p>

<pre>  $VAR1 = {
            'frob' =&gt; '12332112332112300-feedabcde123456c-1234567',
            'api_key' =&gt; 'cafefeedbeef13579246801234567890',
            'api_secret' =&gt; 'beef321432154321',
            'token' =&gt; '97531086421234567-cafe123456789abc'
          };
</pre>
<p>or the subset thereof depending on what has been used by the API. If the older form of key/secret was used, the constructor will change these to the api_key/api_secret forms.</p>
<p>If the API object identifies as OAuth authentication, and &quot;message type&quot; is specified, then export_config will return a hash of the OAuth parameters for the specified Net::OAuth message type. Further, if parameter is specified, then export_config returns either either the set of <b>message</b> parameters or <b>api</b> parameters for the message type. If parameter is not specified then both parameter type are returned. For example:</p>

<pre>  my %config = $api-&gt;export_config('protected resource');
</pre>
<p>or</p>

<pre>  my %config = $api-&gt;export_config('protected resource','message');
</pre>
<p>When export_config is called without arguments, then it returns the OAuth portion of the Flickr::API object. If present the Net::OAuth <i>Request Token</i> and <i>Access Token</i> objects are also included.</p>

<pre>  VAR1 = {
            'access_token' =&gt; bless( {
                                       'extra_params' =&gt; {
                                                           'fullname' =&gt; 'Louis',
                                                           'user_nsid' =&gt; '12345678@N00',
                                                           'username' =&gt; 'meanameicallmyself'
                                                         },
                                       'from_hash' =&gt; 1,
                                       'token' =&gt; '12345678901234567-cafe123098765432',
                                       'token_secret' =&gt; 'eebeef000fedbca1'
                                     }, 'Net::OAuth::AccessTokenResponse' ),
            'callback' =&gt; 'https://127.0.0.1',
            'consumer_key' =&gt; 'cafefeedbeef13579246801234567890',
            'consumer_secret' =&gt; 'fedcba9876543210',
            'nonce' =&gt; '917fa882fa7babd5a1b7702e7d19502a',
            'request_method' =&gt; 'GET',
            'request_url' =&gt; 'https://api.flickr.com/services/rest/',
            'signature_method' =&gt; 'HMAC-SHA1',
            'timestamp' =&gt; 1436129308,
            'token' =&gt; '12345678901234567-cafe123098765432',
            'token_secret' =&gt; 'eebeef000fedbca1',
            'version' =&gt; '1.0'
          };
  my %config = $api-&gt;export_config();
</pre> <p>This method can be used to extract and save the API parameters for future use.</p>
<dl> 
<dt>export_storable_config(filename)</dt> 
<dd>This method wraps export_config with a file open and storable store_fd to add some persistence to a Flickr::API object.</dd> 
<dt>import_storable_config(filename)</dt> 
<dd>This method retrieves a storable config of a Flickr::API object and revivifies the object.</dd> 
<dt>get_oauth_request_type()</dt> 
<dd>Returns the oauth request type in the Flickr::API object. Some Flickr methods will require a &quot;protected resource&quot; request type and others a simple &quot;consumer&quot; request type.</dd> 
<dt>oauth_request_token(\%args)</dt> 
<dd>Assembles, signs, and makes the OAuth <b>Request Token</b> call, and if successful stores the Net::OAuth <i>Request Token</i> in the Flickr::API object. <p>The required parameters are:</p> </dd>
</dl> <dl> 
<dt>&quot;consumer_key&quot;</dt> 
<dd>Your API Key</dd> 
<dt>&quot;consumer_secret&quot;</dt> 
<dd>Your API Key's secret</dd> 
<dt>&quot;request_method&quot;</dt> 
<dd>The URI Method: GET or POST</dd> 
<dt>&quot;request_url&quot;</dt> 
<dd>Defaults to: &lt;https://api.flickr.com/services/oauth/request_token&gt;</dd>
</dl> 
<dl> 
<dt>&quot;flickr_access_token&quot;</dt> 
<dd>The required parameters are:</dd>
</dl> <dl> 
<dt>&quot;key&quot;</dt> 

</dl> 
<dl> 
<dt>oauth_access_token(\%args)</dt> 
<dd>Assembles, signs, and makes the OAuth <b>Access Token</b> call, and if successful stores the Net::OAuth <i>Access Token</i> in the Flickr::API object. <p>The required parameters are:</p> </dd>
</dl> <dl> 
<dt>&quot;consumer_key&quot;</dt> 
<dd>Your API Key</dd> 
<dt>&quot;consumer_secret&quot;</dt> 
<dd>Your API Key's secret</dd> 
<dt>&quot;request_method&quot;</dt> 
<dd>The URI Method: GET or POST</dd> 
<dt>&quot;request_url&quot;</dt> 
<dd>Defaults to: &lt;https://api.flickr.com/services/oauth/access_token&gt;</dd> 
<dt>&quot;token_secret&quot;</dt> 
<dd>The request token secret from the Net::OAuth <i>Request Token</i> object returned from the <i>oauth_request_token</i> call.</dd>
</dl> 
<dl> 
<dt>oauth_authorize_uri(\%args)</dt> 
<dd>Returns a URI object representing the URL that an application must redirect a user to for approving a request token.</dd>
</dl> <dl> 
<dt>&quot;perms&quot;</dt> 
<dd>Permission the application is requesting, one of <b>read, write, or delete</b>, defaults to <b>read</b>.</dd>
</dl> 
<dl> 
<dt>&quot;is_oauth&quot;</dt> 
<dd>Returns <b>1</b> if the Flickr::API object is OAuth flavored, <b>0</b> otherwise.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cal Henderson, &lt;cal@iamcal.com&gt;</p>
<p>Auth API patches provided by Aaron Straup Cope</p>
<p>Subclassing patch from AHP</p>
<p>OAuth patches and additions Louis B. Moore &lt;lbmoore@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2004-2013, Cal Henderson, &lt;cal@iamcal.com&gt;</p>
<p>OAuth patches and additions Copyright (C) 2014-2016 Louis B. Moore &lt;lbmoore@cpan.org&gt;</p>
<p>This program is released under the Artistic License 2.0 by The Perl Foundation.</p> <h2>SEE ALSO</h2>
<p>Flickr::API::Request, Flickr::API::Response, Net::OAuth, XML::Parser::Lite, Flickr &lt;http://www.flickr.com/&gt;, &lt;http://www.flickr.com/services/api/&gt; &lt;https://www.flickr.com/services/api/auth.oauth.html&gt; &lt;https://github.com/iamcal/perl-Flickr-API&gt;</p>
