---
title: "Catalyst::ActionRole::NeedsLogin(3)"
name: "catalyst-actionrole-needslogin"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-actionrole-needslogin/"
description: "Catalyst::ActionRole::NeedsLogin – checks if a user is logged in and if not redirects him to login page"
---

<p>Catalyst::ActionRole::NeedsLogin – checks if a user is logged in and if not redirects him to login page</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Controller::NeedsAuth;
    use Moose;
    use namespace::autoclean;
    # One needs to inherit from Catalyst::Controller in order
    # to get the Does('NeedsLogin') functionality.
    BEGIN { extends 'Catalyst::Controller'; }
    sub inbox : Path Does('NeedsLogin') {
        # Redirects to /login if not logged in
        my ($self, $c) = @_;
        $c-&gt;stash-&gt;{template} = "inbox.tt2";
        return;
    }
    sub inbox : Path Does('NeedsLogin') :LoginRedirectMessage('Your custom Message') {
        # Redirects to /login if not logged in-
    }
    # Turn on in config
    MyApp-&gt;config('Contoller::Login' =&gt; { traits =&gt; ['WithRedirect'] });</code></pre><h2>DESCRIPTION</h2>
<p>Provides a ActionRole for forcing the user to login.</p> <h2>WRAPPED METHODS</h2> <h3>execute</h3>
<p>If there is no logged-in user, call the <b>login_redirect()</b> method in the 'Login' controller with the Catalyst context object, $c, and the message specified by the &quot;:LoginRedirectMessage('Message here')&quot; method attribute (see the synopsis).</p>
<p>If there is a user logged-in (i.e: &quot;$c-&gt;user&quot; is true), execute the body of the action as it is.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CatalystX::SimpleLogin::TraitFor::Controller::Login::WithRedirect</dt> 
 
<dt>CatalystX::SimpleLogin::Controller::Login</dt> 
 
<dt>CatalystX::SimpleLogin::Form::Login</dt> 

</dl> <h2>AUTHORS</h2>
<p>See CatalystX::SimpleLogin for authors.</p> <h2>LICENSE</h2>
<p>See CatalystX::SimpleLogin for license.</p>
