---
title: "Net::OAuth2::Profile(3)"
name: "net-oauth2-profile"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth2-profile/"
description: "Net::OAuth2::Profile – OAuth2 access profiles"
---

<p>Net::OAuth2::Profile – OAuth2 access profiles</p> <h2>INHERITANCE</h2>
<pre> Net::OAuth2::Profile is extended by
   Net::OAuth2::Profile::Password
   Net::OAuth2::Profile::WebServer
</pre> <h2>SYNOPSIS</h2>
<pre><code>  See Net::OAuth2::Profile::WebServer 
  and Net::OAuth2::Profile::Password</code></pre><h2>DESCRIPTION</h2>
<p>Base class for OAuth `profiles'. Currently implemented:</p>
<ul> <li>Net::OAuth2::Profile::WebServer</li> <li>Net::OAuth2::Profile::Password</li>
</ul>
<p>You may want to use the OAuth2 documentation at Google &lt;https://developers.google.com/accounts/docs/OAuth2WebServer&gt; to understand the process and the parameters.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>Net::OAuth2::Profile-&gt;<b>new</b>(%options)</dt> 
<dd>Next to the %options listed below, it is possible to provide settings for each of the &lt;${commands}&gt; &quot;access_token&quot;, &quot;protected_resource&quot;, &quot;authorize&quot;, and &quot;refresh_token&quot;. For each command, you can set</dd>
</dl> <ul> <li>${command}_url =&gt; URI|STRING <p>The absolute uri which needs to be used to be addressed to execute the $command. May be specified as URI object or STRING.</p> </li> <li>${command}_path =&gt; PATH <p>As previous, but relative to the &quot;site&quot; option value.</p> </li> <li>${command}_method =&gt; 'GET'|'POST' <p>Which method to use for the call (by default POST).</p> </li> <li>${command}_param =&gt; [] <p>Additional parameters for the command.</p> </li>
</ul> 
<pre> -Option           --Default
  client_id          &lt;required&gt;
  client_secret      &lt;required&gt;
  grant_type         &lt;required&gt;
  hd                 undef
  scope              undef
  secrets_in_params  &lt;true&gt;
  site               undef
  state              undef
  token_scheme       'auth-header:Bearer'
  user_agent         &lt;created internally&gt;
</pre>
<dl> 
<dt>client_id =&gt; STRING</dt> 
 
<dt>client_secret =&gt; STRING</dt> 
 
<dt>grant_type =&gt; STRING</dt> 
 
<dt>hd =&gt; STRING</dt> 
<dd>Passthrough parameter that allows you to restrict one's login to a particular Google Apps domain. The application making the call should check that the returned value for hd matches the expected domain, as the user can change the hd parameter in the original request. <p>See <i>https://developers.google.com/identity/protocols/OpenIDConnect#hd-param</i> for more details.</p> </dd> 
<dt>scope =&gt; STRING</dt> 
 
<dt>secrets_in_params =&gt; BOOLEAN</dt> 
<dd>The client secrets are passed both via an Authentication header, as via query parameters in the URI. The former is required to be accepted by rfc6749, the latter is optional. However: many servers use the query parameters only. <p>QQ Catalyst, on the other hand, does refuse requests with these parameters in the query. So, with this flag explicitly set to false, only the Auth header gets included.</p> </dd> 
<dt>site =&gt; URI</dt> 
 
<dt>state =&gt; STRING</dt> 
 
<dt>token_scheme =&gt; SCHEME</dt> 
<dd>See <b>add_token()</b> for the supported SCHEMEs. Scheme &quot;auth-header&quot; is probably the only sane default, because that works with any kind of http requests, where the other options have limited or possible disturbing application. <p>Before [0.53], the default was 'auth-header:OAuth'.</p> <p>Specify the method to submit authenticated requests to the service. By default, add the access token as a header, such as: &quot;Authorization: Bearer TOKEN&quot;. Some services require that the header will be different, i.e. &quot;Authorization: OAuth TOKEN&quot;, for which case specify token_scheme 'auth-header:Oauth'.</p> <p>To add the access token as a uri-parameter: 'uri-query:oauth_token' (in this case, the parameter name will be oauth_token) Merge the access token inside a form body via 'form-body:oauth_token'</p> </dd> 
<dt>user_agent =&gt; LWP::UserAgent object</dt> 

</dl>  <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>bearer_token_scheme</b>()</dt> 
 
<dt>$obj-&gt;<b>grant_type</b>()</dt> 
 
<dt>$obj-&gt;<b>hd</b>()</dt> 
 
<dt>$obj-&gt;<b>id</b>()</dt> 
 
<dt>$obj-&gt;<b>scope</b>()</dt> 
 
<dt>$obj-&gt;<b>secret</b>()</dt> 
 
<dt>$obj-&gt;<b>site</b>()</dt> 
 
<dt>$obj-&gt;<b>state</b>()</dt> 
 
<dt>$obj-&gt;<b>user_agent</b>()</dt> 

</dl> <h3>Actions</h3>
<p><i>HTTP</i></p>
<dl> 
<dt>$obj-&gt;<b>request</b>( $request, [$more] )</dt> 
<dd>Send the $request (a HTTP::Request object) to the server, calling LWP::UserAgent method &quot;request()&quot;. This method will NOT add security token information to the message.</dd> 
<dt>$obj-&gt;<b>request_auth</b>( $token, &lt;$request | &lt;$method, $uri, [$header, $content]&gt;&gt; )</dt> 
<dd>Send an authorized request: the $token information gets included in the request object. Returns the answer (HTTP::Response). <p>example:</p>  <pre>  my $auth  = Net::OAuth2::Profile::WebServer-&gt;new(...);
  my $token = $auth-&gt;get_access_token($code, ...);
  # possible...
  my $resp  = $auth-&gt;request_auth($token, GET =&gt; $uri, $header, $content);
  my $resp  = $auth-&gt;request_auth($token, $request);
  # nicer (?)
  my $resp  = $token-&gt;get($uri, $header, $content);
  my $resp  = $token-&gt;request($request);
    </pre> </dd>
</dl> <h3>Helpers</h3>
<dl> 
<dt>$obj-&gt;<b>add_token</b>($request, $token, $scheme)</dt> 
<dd>Merge information from the $token into the $request following the the bearer token $scheme. Supported schemes:</dd>
</dl> <ul> <li>auth-header or auth-header:REALM <p>Adds an &quot;Authorization&quot; header to requests. The default REALM is &quot;OAuth&quot;, but &quot;Bearer&quot; and &quot;OAuth2&quot; may work as well.</p> </li> <li>uri-query or uri-query:FIELD <p>Adds the token to the query parameter list. The default FIELD name used is &quot;oauth_token&quot;.</p> </li> <li>form-body or form-body:FIELD <p>Adds the token to the www-form-urlencoded body of the request. The default FIELD name used is &quot;oauth_token&quot;.</p> </li>
</ul> 
<dl> 
<dt>$obj-&gt;<b>build_request</b>($method, $uri, $params)</dt> 
<dd>Returns a HTTP::Request object. $params is an HASH or an ARRAY-of-PAIRS of query parameters.</dd> 
<dt>$obj-&gt;<b>params_from_response</b>($response, $reason)</dt> 
<dd>Decode information from the $response by the server (an HTTP::Response object). The $reason for this answer is used in error messages.</dd> 
<dt>$obj-&gt;<b>site_url</b>( &lt;$uri|$path&gt;, $params )</dt> 
<dd>Construct a URL to address the site. When a full $uri is passed, it appends the $params as query parameters. When a $path is provided, it is relative to new(site).</dd>
</dl> <h2>COPYRIGHTS</h2>
<p>Copyrights 2013-2019 on the perl code and the related documentation <br/> by [Mark Overmeer &lt;markov@cpan.org&gt;] for SURFnet bv, The Netherlands. For other contributors see &quot;Changes&quot;.</p>
<p>Copyrights 2011-2012 by Keith Grennan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
