---
title: "CatalystX::SimpleLogin::Manual(3)"
name: "catalystx-simplelogin-manual"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalystx-simplelogin-manual/"
description: "CatalystX::SimpleLogin::Manual – How to use and customise CatalystX::SimpleLogin."
---

<p>CatalystX::SimpleLogin::Manual – How to use and customise CatalystX::SimpleLogin.</p> <h3>Tutorial</h3>
<p>We're using a sample application here, to make the instructions a little easier. This assumes that you have Catalyst, Catalyst::Devel, Template Toolkit, and the Catalyst authentication and session plugins installed.</p>

<pre>    catalyst.pl MyApp
    cd MyApp
    script/myapp_create.pl view HTML TT
</pre>
<p>Edit lib/MyApp.pm and add CatalystX::SimpleLogin, Authenticate, and the Session plugins to the use Catalyst plugin list:</p>

<pre>    use Catalyst qw/-Debug
                    ConfigLoader
                    +CatalystX::SimpleLogin
                    Authentication
                    Session
                    Session::Store::File
                    Session::State::Cookie
                    Static::Simple/;
</pre>
<p>Add the following config for authentication, including two sample users:</p>

<pre>    __PACKAGE__-&gt;config(
        'Plugin::Authentication' =&gt; {
            default =&gt; {
                credential =&gt; {
                    class =&gt; 'Password',
                    password_field =&gt; 'password',
                    password_type =&gt; 'clear'
                },
                store =&gt; {
                    class =&gt; 'Minimal',
                    users =&gt; {
                        bob =&gt; {
                            password =&gt; &quot;bobpw&quot;,
                        },
                        william =&gt; {
                            password =&gt; &quot;billpw&quot;,
                        },
                    },
                },
            },
        },
    );
</pre>
<p>Execute &quot; script/myapp_server.pl &quot; and, as part of the debug output, you should see:</p>

<pre>    [debug] Loaded Chained actions:
    .-------------------------------------+--------------------------------------.
    | Path Spec                           | Private                              |
    +-------------------------------------+--------------------------------------+
    | /login                              | /login/login                         |
    | /logout                             | /login/logout                        |
    '-------------------------------------+--------------------------------------'
</pre>
<p>Go to &quot; localhost:3000 &quot; and you should see the Catalyst welcome screen. Go to &quot; localhost:3000/login &quot; and you should get a login screen containing username and password text fields, a 'Remember' checkbox, and a 'Login' button. Enter 'bob' and 'bobpw'. You should be logged in and taken to the welcome screen. If you execute &quot; localhost:3000/logout &quot; you will be logged out, and should see this in the debug output (the welcome screen will stay the same).</p>
<p>Now go to &quot; lib/MyApp/Controller/Root.pm &quot; and remove the lines saying:</p>

<pre>    use strict;
    use warnings;
    use parent 'Catalyst::Controller';
</pre>
<p>and add the following lines:</p>

<pre>    use Moose;
    use namespace::autoclean;
    BEGIN { extends 'Catalyst::Controller' }
</pre>
<p>Now add a new action to &quot; lib/MyApp/Controller/Root.pm &quot; and include &quot; Does('NeedsLogin') &quot; to use the Catalyst ActionRole that is part of SimpleLogin:</p>

<pre>    sub hello_user : Local Does('NeedsLogin') {
        my ( $self, $c ) = @_;
        $c-&gt;res-&gt;body('&lt;h2&gt;Hello, user!&lt;/h2&gt;');
    }
</pre>
<p>Restart the server and you can see the new action. Go to &quot;htp://localhost:3000/hello_user&quot; and you'll get the 'Hello, user!' page. Now execute &quot;http://localhost:3000/logout&quot; and try &quot;http://localhost:3000/hello_user&quot; again. You will be presented with a login screen.</p>
<p><i>Authorization</i></p>
<p>CatalystX::SimpleLogin also provides /login/required and /login/not_required for easy chaining off of for actions which should only be available to authenticated users.</p>

<pre>    package MyApp::Controller::Secure;
    sub setup : Chained('/login/required') PathPart('') CaptureArgs(1) {
        my ( $self, $c, $id ) = @_;
        # setup actions for authenticated-user-only access
        $c-&gt;stash-&gt;{id} = $id;
    }
    sub something_secure : Chained('setup') PathPart Args(0) {
        my ( $self, $c ) = @_;
        # only authenticated users will have access to this action
    }
    sub open_to_all : Chained('/login/not_required') PathPart Args(0) {
        my ( $self, $c ) = @_;
        # this is available to everyone
    }
</pre>
<p>For more fine-grained control, you can use ACL checks to refine access control policies. This functionality is provided via Catalyst::ActionRole::ACL. Please consult the ACL documentation for steps to setup your application. The ACL checks work by allowing you to add additional attributes on your actions which control the particular role(s) required or allowed.</p>

<pre>    package MyApp;
    __PACKAGE__-&gt;config(
        'Controller::Login' =&gt; {
            actions =&gt; {
                required =&gt; {
                    Does =&gt; ['ACL'],
                    AllowedRole =&gt; ['admin', 'poweruser'], # ANY of these
                    # RequiresRole =&gt; ['extranet'], # ALL of these
                    ACLDetachTo =&gt; 'login',
                },
            },
        },
    );
    package MyApp::Controller::Foo;
    BEGIN { extends 'Catalyst::Controller' }
    sub do_something : Chained('/login/required')
                     : Does('ACL') RequiresRole('createinvoice') ACLDetachTo('/login') {}
</pre>
<p>You can also add a message, which will be put into the flash key 'error_msg'. Add the following to the hello_user action:</p>

<pre>  : LoginRedirectMessage('Please Login to view this Action')
</pre>
<p>Now we'll create a Template Toolkit template that can be customized. Create a &quot; root/login/login.tt &quot; file with the following lines.</p>

<pre>  [% error_msg %]
  [% render_login_form %]
</pre>
<p>Now edit &quot; lib/MyApp.pm &quot; and add the config shown below to remove the 'RenderAsTTTemplate' trait, and add 'flash_to_stash' for Catalyst::Plugin::Session (to allow the error message to be passed to the next request):</p>

<pre>    __PACKAGE__-&gt;config(
        'Plugin::Session' =&gt; {
            flash_to_stash =&gt; 1
        },
        'Controller::Login' =&gt; {
            traits =&gt; ['-RenderAsTTTemplate'],
        },
        # Other config..
    );
</pre>
<p>Restart the server and try to view the hello_user page without being logged in. You should be redireced to the login page with the error message displayed at the top.</p>
<p>You can replace &quot; [% render_login_form %] &quot; with your own html, and customize it as you please.</p>

<pre>    &lt;div class=&quot;error&quot;&gt;[% error_msg %]&lt;/div&gt;
    &lt;form id=&quot;login_form&quot; method=&quot;post&quot; &gt;
    &lt;fieldset class=&quot;main_fieldset&quot;&gt;
    &lt;div&gt;&lt;label class=&quot;label&quot; for=&quot;username&quot;&gt;Username:
    &lt;/label&gt;&lt;input type=&quot;text&quot; name=&quot;username&quot; id=&quot;username&quot; value=&quot;&quot; /&gt;
    &lt;/div&gt;
    &lt;div&gt;&lt;label class=&quot;label&quot; for=&quot;password&quot;&gt;Password: &lt;/label&gt;
    &lt;input type=&quot;password&quot; name=&quot;password&quot; id=&quot;password&quot; value=&quot;&quot; /&gt;
    &lt;/div&gt;
    &lt;div&gt;&lt;label class=&quot;label&quot; for=&quot;remember&quot;&gt;Remember: &lt;/label&gt;
    &lt;input type=&quot;checkbox&quot; name=&quot;remember&quot; id=&quot;remember&quot; value=&quot;1&quot; /&gt;
    &lt;/div&gt;
    &lt;div&gt;&lt;input type=&quot;submit&quot; name=&quot;submit&quot; id=&quot;submit&quot; value=&quot;Login&quot; /&gt;
    &lt;/div&gt;
    &lt;/fieldset&gt;&lt;/form&gt;
</pre>
<p>Or you can customize it using HTML::FormHandler HTML rendering features, and the 'login_form_args' config key.</p>
<p>To alter the amount the remember me extends the session by alter the &quot;remember_me_expiry&quot; configuration setting.</p>

<pre>    __PACKAGE__-&gt;config(
        'Controller::Login' =&gt; {
            remember_me_expiry =&gt; 999999999, # the default is about 32 years.
        },
        # Other config..
    );
</pre>
