---
title: "CatalystX::SimpleLogin::TraitFor::Controller::Login::OpenID(3)"
name: "catalystx-simplelogin-traitfor-controller-login-openid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalystx-simplelogin-traitfor-controller-login-openid/"
description: "CatalystX::SimpleLogin::TraitFor::Controller::Login::OpenID – allows a User to login via OpenID"
---

<p>CatalystX::SimpleLogin::TraitFor::Controller::Login::OpenID – allows a User to login via OpenID</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Controller::NeedsAuth;
    sub something : Path Does('NeedsLogin') {
        # Redirects to /login if not logged in
    }
    # Turn on in config
    MyApp-&gt;config('Contoller::Login' =&gt; { traits =&gt; 'Login::OpenID' });</code></pre><h2>DESCRIPTION</h2>
<p>Provides the &quot;login&quot; action with a wrapper to redirect to a page which needs authentication, from which the user was previously redirected. Goes hand in hand with Catalyst::ActionRole::NeedsLogin .</p> <h2>WRAPPED METHODS</h2> <h3>login_GET</h3>
<p>Wrap around an openid authentication if the 'openid.mode' request parameter is set. Otherwise, use the default <b>login_GET()</b> method.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CatalystX::SimpleLogin::Controller::Login</dt> 
 
<dt>CatalystX::SimpleLogin::Form::Login</dt> 

</dl> <h2>AUTHORS</h2>
<p>See CatalystX::SimpleLogin for authors.</p> <h2>LICENSE</h2>
<p>See CatalystX::SimpleLogin for license.</p>
