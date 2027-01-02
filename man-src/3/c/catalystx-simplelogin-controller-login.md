---
title: "CatalystX::SimpleLogin::Controller::Login(3)"
name: "catalystx-simplelogin-controller-login"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalystx-simplelogin-controller-login/"
description: "CatalystX::SimpleLogin::Controller::Login – Configurable login controller"
---

<p>CatalystX::SimpleLogin::Controller::Login – Configurable login controller</p> <h2>SYNOPSIS</h2>
<pre><code>    # For simple useage exmple, see CatalystX::SimpleLogin, this is a
    # full config example
    __PACKAGE__-&gt;config(
        'Controller::Login' =&gt; {
            traits =&gt; [
                'WithRedirect', # Optional, enables redirect-back feature
                '-RenderAsTTTemplate', # Optional, allows you to use your own template
            ],
            actions =&gt; {
                login =&gt; { # Also optional
                    PathPart =&gt; ['theloginpage'], # Change login action to /theloginpage
                },
            },
        },
    );</code></pre><p>See CatalystX::SimpleLogin::Form::Login for configuring the form.</p><h2>DESCRIPTION</h2>
<p>Controller base class which exists to have login roles composed onto it for the login and logout actions.</p> <h2>ATTRIBUTES</h2> <h3>login_form_class</h3>
<p>A class attribute containing the class of the form to be initialised. One can override it in a derived class with the class of a new form, possibly subclassing CatalystX::SimpleLogin::Form::Login. For example:</p>

<pre>    package MyApp::Controller::Login;
    use Moose;
    extends('CatalystX::SimpleLogin::Controller::Login');
    has '+login_form_class' =&gt; (
        default =&gt; &quot;MyApp::Form::Login&quot;,
    );
    1;
</pre> <h3>login_form_class_roles</h3>
<p>An attribute containing an array reference of roles to be consumed by the form. One can override it in a similar way to &quot;login_form_class&quot;:</p>

<pre>    package MyApp::Controller::Login;
    use Moose;
    extends('CatalystX::SimpleLogin::Controller::Login');
    has '+login_form_class_roles' =&gt; (
        default =&gt; sub { [qw(MyApp::FormRole::Foo MyApp::FormRole::Bar)] },
    );
    1;
</pre> <h2>METHODS</h2> <h3>BUILD</h3>
<p>Cause form instance to be built at application startup.</p> <h3>do_post_login_redirect</h3>
<p>This method does a post-login redirect. <b>TODO</b> for BOBTFISH - should it even be public? If it does need to be public, then document it because the Pod coverage test failed.</p> <h3>login</h3>
<p>Login action.</p> <h3>login_redirect</h3>
<p>Redirect to the login action.</p> <h3>login_GET</h3>
<p>Displays the login form</p> <h3>login_POST</h3>
<p>Processes a submitted login form, and if correct, logs the user in and redirects</p> <h3>not_required</h3>
<p>A stub action that is anchored at the root of the site (&quot;/&quot;) and does not require registration (hence the name).</p> <h3>redirect_after_login_uri</h3>
<p>If you are using WithRedirect (i.e. by default), then this method is overridden to redirect the user back to the page they initially hit which required authentication.</p>
<p>Note that even if the original URI was a post, then the redirect back will only be a GET.</p>
<p>If you choose <b>NOT</b> to compose the WithRedirect trait, then you can set the uri users are redirected to with the &quot;redirect_after_login_uri&quot; config key, or by overriding the redirect_after_login_uri method in your own login controller if you need custom logic.</p> <h3>render_login_form</h3>
<p>Renders the login form. By default it just calls the form's render method. If you want to do something different, like rendering the form with a template through your view, this is the place to hook into.</p> <h3>required</h3>
<p>A stub action that is anchored at the root of the site (&quot;/&quot;) and does require registration (hence the name).</p> <h3>remember_me</h3>
<p>An action that is called to deal with whether the remember me flag has been set or not. If it has been it extends the session expiry time.</p>
<p>This is only called if there was a successful login so if you want a hook into that part of the process this is a good place to hook into.</p>
<p>It is also obviously a good place to hook into if you want to change the behaviour of the remember me flag.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CatalystX::SimpleLogin::TraitFor::Controller::Login::WithRedirect</dt> 
 
<dt>CatalystX::SimpleLogin::Form::Login</dt> 

</dl> <h2>AUTHORS</h2>
<p>See CatalystX::SimpleLogin for authors.</p> <h2>LICENSE</h2>
<p>See CatalystX::SimpleLogin for license.</p>
