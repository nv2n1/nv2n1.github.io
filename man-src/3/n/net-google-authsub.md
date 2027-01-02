---
title: "Net::Google::AuthSub(3)"
name: "net-google-authsub"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-google-authsub/"
description: "Net::Google::AuthSub – interact with sites that implement Google style AuthSub"
---

<p>Net::Google::AuthSub – interact with sites that implement Google style AuthSub</p> <h2>SYNOPSIS</h2>
<pre><code>    my $auth = Net::Google::AuthSub-&gt;new;
    my $response = $auth-&gt;login($user, $pass);
    if ($response-&gt;is_success) {
        print "Hurrah! Logged in\n";
    } else {
        die "Login failed: ".$response-&gt;error."\n";
    }
    my %params = $auth-&gt;auth_params;
    $params{Content_Type}             = 'application/atom+xml; charset=UTF-8';
    $params{Content}                  = $xml;
    $params{'X-HTTP-Method-Override'} = 'DELETE';        
    my $request = POST $url, %params;
    my $r = $user_agent-&gt;request( $request );</code></pre><h2>ABOUT AUTHSUB</h2>
<p>AuthSub is Google's method of authentication for their web services. It is also used by other web sites.</p>
<p>You can read more about it here.</p>

<pre>    http://code.google.com/apis/accounts/Authentication.html
</pre>
<p>A Google Group for AuthSub is here.</p>

<pre>    http://groups.google.com/group/Google-Accounts-API
</pre> <h2>DEALING WITH CAPTCHAS</h2>
<p>If a login response fails then it may set the error code to 'CaptchRequired' and the response object will allow you to retrieve the &quot;captchatoken&quot; and &quot;captchaurl&quot; fields.</p>
<p>The &quot;captchaurl&quot; will be the url to a captcha image or you can show the user the web page</p>

<pre>    https://www.google.com/accounts/DisplayUnlockCaptcha
</pre>
<p>Then retry the login attempt passing in the parameters &quot;logintoken&quot; (which is the value of &quot;captchatoken&quot;) and &quot;logincaptcha&quot; which is the user's answer to the CAPTCHA.</p>

<pre>    my $auth = Net::Google::AuthSub-&gt;new;
    my $res  = $auth-&gt;login($user, $pass);
    if (!$res-&gt;is_success &amp;&amp; $res-&gt;error eq 'CaptchaRequired') {
        my $answer = display_captcha($res-&gt;captchaurl);
        $auth-&gt;login($user, $pass, logintoken =&gt; $res-&gt;captchatoken, logincaptcha =&gt; $answer);
    }
</pre>
<p>You can read more here</p>

<pre>    http://code.google.com/apis/accounts/AuthForInstalledApps.html#Using
</pre> <h2>METHODS</h2> <h3>new [param[s]]</h3>
<p>Return a new authorisation object. The options are</p>
<dl> 
<dt>url</dt> 
<dd>The base url of the web service to authenticate against. <p>Defaults to &quot;https://google.com/account&quot;</p> </dd> 
<dt>service</dt> 
<dd>Name of the Google service for which authorization is requested such as 'cl' for Calendar. <p>Defaults to 'xapi' for calendar.</p> </dd> 
<dt>source</dt> 
<dd>Short string identifying your application, for logging purposes. <p>Defaults to 'Net::Google::AuthSub-&lt;VERSION&gt;'</p> </dd> 
<dt>accountType</dt> 
<dd>Type of account to be authenticated. <p>Defaults to 'HOSTED_OR_GOOGLE'.</p> </dd>
</dl>
<p>See http://code.google.com/apis/accounts/AuthForInstalledApps.html#ClientLogin for more details.</p> <h3>login &lt;username&gt; &lt;password&gt; [opt[s]]</h3>
<p>Login to google using your username and password.</p>
<p>Can optionally take a hash of options which will override the default login params.</p>
<p>Returns a &quot;Net::Google::AuthSub::Response&quot; object.</p> <h3>authorised</h3>
<p>Whether or not we're authorised.</p> <h3>authorized</h3>
<p>An alias for authorized.</p> <h3>auth &lt;username&gt; &lt;token&gt;</h3>
<p>Use the AuthSub method for access.</p>
<p>See http://code.google.com/apis/accounts/AuthForWebApps.html for details.</p> <h3>auth_token [token]</h3>
<p>Get or set the current auth token</p> <h3>auth_type [type]</h3>
<p>Get or set the current auth type</p>
<p>Returns either $Net::Google::AuthSub::CLIENT_LOGIN or $Net::Google::AuthSub::AUTH_SUB.</p> <h3>request_token &lt;next&gt; &lt;scope&gt; [option[s]]</h3>
<p>Return a URI object representing the URL which the user should be directed to in order to aquire a single use token.</p>
<p>The parameters are</p>
<dl> 
<dt>next (required)</dt> 
<dd>URL the user should be redirected to after a successful login. This value should be a page on the web application site, and can include query parameters.</dd> 
<dt>scope (required)</dt> 
<dd>URL identifying the service to be accessed. The resulting token will enable access to the specified service only. Some services may limit scope further, such as read-only access. <p>For example</p>  <pre>    http://www.google.com/calendar/feed
    </pre> </dd> 
<dt>secure</dt> 
<dd>Boolean flag indicating whether the authentication transaction should issue a secure token (1) or a non-secure token (0). Secure tokens are available to registered applications only.</dd> 
<dt>session</dt> 
<dd>Boolean flag indicating whether the one-time-use token may be exchanged for a session token (1) or not (0).</dd>
</dl> <h3>session_token</h3>
<p>Exchange the temporary token for a long-lived session token.</p>
<p>The single-use token is acquired by visiting the url generated by calling request_token.</p>
<p>Returns the token if success and undef if failure.</p> <h3>revoke_token</h3>
<p>Revoke a valid session token. Session tokens have no expiration date and will remain valid unless revoked.</p>
<p>Returns 1 if success and undef if failure.</p> <h3>token_info</h3>
<p>Call AuthSubTokenInfo to test whether a given session token is valid. This method validates the token in the same way that a Google service would; application developers can use this method to verify that their application is getting valid tokens and handling them appropriately without involving a call to the Google service. It can also be used to get information about the token, including next URL, scope, and secure status, as specified in the original token request.</p>
<p>Returns a &quot;Net::Google::AuthSub::Response&quot; object on success or undef on failure.</p> <h3>auth_params</h3>
<p>Return any parameters needed in an HTTP request to authorise your app.</p> <h2>AUTHOR</h2>
<p>Simon Wistow &lt;simon@thegestalt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright, 2007 - Simon Wistow</p>
<p>Released under the same terms as Perl itself</p>
