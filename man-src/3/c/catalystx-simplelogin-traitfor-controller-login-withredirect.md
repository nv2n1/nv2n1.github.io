---
title: "CatalystX::SimpleLogin::TraitFor::Controller::Login::WithRedirect(3)"
name: "catalystx-simplelogin-traitfor-controller-login-withredirect"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalystx-simplelogin-traitfor-controller-login-withredirect/"
description: "CatalystX::SimpleLogin::TraitFor::Controller::Login::WithRedirect – redirect users who login back to the page they originally requested."
---

<p>CatalystX::SimpleLogin::TraitFor::Controller::Login::WithRedirect – redirect users who login back to the page they originally requested.</p> <h2>SYNOPSIS</h2>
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
    # Turn on in config
    MyApp-&gt;config('Contoller::Login' =&gt; { traits =&gt; 'WithRedirect' });</code></pre><h2>DESCRIPTION</h2>
<p>Provides the &quot;login&quot; action with a wrapper to redirect to a page which needs authentication, from which the user was previously redirected. Goes hand in hand with Catalyst::ActionRole::NeedsLogin</p> <h2>WRAPPED METHODS</h2> <h3>redirect_after_login_uri</h3>
<p>Make it use and extract &quot;$c-&gt;session-&gt;{redirect_to_after_login}&quot; if it exists.</p> <h2>METHODS</h2> <h3>$controller-&gt;login_redirect($c, $message)</h3>
<p>This sets the error message to $message and sets &quot;$c-&gt;session-&gt;{redirect_to_after_login}&quot; to the current URL.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CatalystX::SimpleLogin::Controller::Login</dt> 
 
<dt>CatalystX::SimpleLogin::Form::Login</dt> 

</dl> <h2>AUTHORS</h2>
<p>See CatalystX::SimpleLogin for authors.</p> <h2>LICENSE</h2>
<p>See CatalystX::SimpleLogin for license.</p>
