---
title: "Catalyst::Authentication::Credential::NoPassword(3)"
name: "catalyst-authentication-credential-nopassword"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-credential-nopassword/"
description: "Catalyst::Authentication::Credential::NoPassword – Authenticate a user without a password."
---

<p>Catalyst::Authentication::Credential::NoPassword – Authenticate a user without a password.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst qw/
      Authentication
      /;
    package MyApp::Controller::Auth;
    sub login_as_another_user : Local {
        my ($self, $c) = @_;
        if ($c-&gt;user_exists() and $c-&gt;user-&gt;username() eq 'root') {
            $c-&gt;authenticate( {id =&gt; c-&gt;req-&gt;params-&gt;{user_id}}, 'nopassword' );
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This authentication credential checker takes authentication information (most often a username) and retrieves the user from the store. No validation of any credentials is done. This is intended for administrative backdoors, SAML logins and so on when you have identified the new user by other means.</p> <h2>CONFIGURATION</h2>
<pre>    # example
    &lt;Plugin::Authentication&gt;
        &lt;nopassword&gt;
            &lt;credential&gt;
                class = NoPassword
            &lt;/credential&gt;
            &lt;store&gt;
                class = DBIx::Class
                user_model = DB::User
                role_relation = roles
                role_field = name
            &lt;/store&gt;
        &lt;/nopassword&gt;
    &lt;/Plugin::Authentication&gt;
</pre> <h2>METHODS</h2> <h3>authenticate ( $c, $realm, $authinfo )</h3>
<p>Try to log a user in.</p>
