---
title: "Net::Google::AuthSub::Response(3)"
name: "net-google-authsub-response"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-google-authsub-response/"
description: "Net::Google::AuthSub::Response – a response from a Net::Google::AuthSub request"
---

<p>Net::Google::AuthSub::Response – a response from a Net::Google::AuthSub request</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $auth-&gt;login($user, $pass);
    
    if ($response-&gt;is_success) {
        print "Yay!\n";
    } else {
        if ($response-&gt;error eq 'CaptchaRequired') {
            print "Captcha Image ".$response-&gt;captchaurl;
        }
    }</code></pre><h2>METHODS</h2> <h3>new &quot;HTTP::Response&quot; &quot;base url&quot;</h3>
<p>Create a new response.</p> <h3>is_success</h3>
<p>Returns whether the response was a sucess or not.</p> <h2>SUCCESS METHODS</h2>
<p>Methods available if the response was a success.</p> <h3>auth</h3>
<p>The authorisation token if the response is a success.</p> <h3>sid</h3>
<p>Not used yet.</p> <h3>lsid</h3>
<p>Not used yet.</p> <h2>ERROR METHODS</h2>
<p>Methods available if the response was an error.</p> <h3>error</h3>
<p>The error code. Can be one of</p>
<dl> 
<dt>BadAuthentication</dt> 
<dd>The login request used a username or password that is not recognized.</dd> 
<dt>NotVerified</dt> 
<dd>The account email address has not been verified. The user will need to access their Google account directly to resolve the issue before logging in using a non-Google application.</dd> 
<dt>TermsNotAgreed</dt> 
<dd>The user has not agreed to terms. The user will need to access their Google account directly to resolve the issue before logging in using a non-Google application.</dd> 
<dt>CaptchaRequired</dt> 
<dd>A CAPTCHA is required. (A response with this error code will also contain an image URL and a CAPTCHA token.)</dd> 
<dt>Unknown</dt> 
<dd>The error is unknown or unspecified; the request contained invalid input or was malformed.</dd> 
<dt>AccountDeleted</dt> 
<dd>The user account has been deleted.</dd> 
<dt>AccountDisabled</dt> 
<dd>The user account has been disabled.</dd> 
<dt>ServiceDisabled</dt> 
<dd>The user's access to the specified service has been disabled. (The user account may still be valid.)</dd> 
<dt>ServiceUnavailable</dt> 
<dd>The service is not available; try again later.</dd>
</dl> <h3>url</h3>
<p>The url of a page describing the error.</p> <h3>captchatoken</h3>
<p>The token required to authenticate a captcha.</p> <h3>captchaurl</h3>
<p>The full url of the captcha image.</p>
