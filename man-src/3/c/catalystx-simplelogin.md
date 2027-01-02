---
title: "CatalystX::SimpleLogin(3)"
name: "catalystx-simplelogin"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalystx-simplelogin/"
description: "CatalystX::SimpleLogin – Provide a simple Login controller which can be reused"
---

<p>CatalystX::SimpleLogin – Provide a simple Login controller which can be reused</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use Moose;
    use namespace::autoclean;
    use Catalyst qw/
        +CatalystX::SimpleLogin
        Authentication
        Session
        Session::State::Cookie
        Session::Store::File
    /;
    extends 'Catalyst';
    __PACKAGE__-&gt;config(
        'Plugin::Authentication' =&gt; { # Auth config here }
    );
   __PACKAGE__-&gt;config(
        'Controller::Login' =&gt; { # SimpleLogin config here }
   );
   __PACKAGE__-&gt;setup;</code></pre><h2>ATTENTION!</h2>
<p>If you're new here, you should start by reading CatalystX::SimpleLogin::Manual, which provides a gentler introduction to using this code. Come back here when you're done there.</p> <h2>DESCRIPTION</h2>
<p>CatalystX::SimpleLogin is an application class Moose::Role which will inject a Catalyst::Controller which is an instance of CatalystX::SimpleLogin::Controller::Login into your application. This provides a simple login and logout page with the addition of only one line of code and one template to your application.</p> <h2>REQUIREMENTS</h2>
<dl> 
<dt>A Catalyst application</dt> 
 
<dt>Working authentication configuration</dt> 
 
<dt>Working session configuration</dt> 
 
<dt>A view</dt> 

</dl> <h2>CUSTOMISATION</h2>
<p>CatalystX::SimpleLogin is a prototype for CatalystX::Elements. As such, one of the goals is to make it easy for users to customise the provided component to the maximum degree possible, and also, to have a linear relationship between effort invested and level of customisation achieved.</p>
<p>Three traits are shipped with SimpleLogin: WithRedirect, Logout, and RenderAsTTTemplate. These traits are set in the config:</p>

<pre>   __PACKAGE__-&gt;config(
        'Controller::Login' =&gt; {
            traits =&gt; [qw/ Logout WithRedirect RenderAsTTTemplate /],
            login_form_args =&gt; { # see the login form },
   );
</pre> <h2>COMPONENTS</h2>
<ul> <li>CatalystX::SimpleLogin::Controller::Login - first point of call for customisation. Override the action configs to reconfigure the paths of the login or logout actions. Subclass to be able to apply method modifiers to run before / after the login or logout actions or override methods.</li> <li>CatalystX::SimpleLogin::TraitFor::Controller::Login::Logout - provides the &quot;logout&quot; action and associated methods. You can compose this manually yourself if you want just that action. <p>This trait is set by default, but if you set another trait in your config, you will have to include it.</p> </li> <li>CatalystX::SimpleLogin::TraitFor::Controller::Login::WithRedirect - provides the &quot;login&quot; action with a wrapper to redirect to a page which needs authentication, from which the user was previously redirected. Goes hand in hand with Catalyst::ActionRole::NeedsLogin</li> <li>CatalystX::SimpleLogin::TraitFor::Controller::Login::RenderAsTTTemplate - sets the stash variable 'template' to point to a string reference containing the rendered template so that it's not necessary to have a login.tt template file.</li> <li>CatalystX::SimpleLogin::Form::Login - the HTML::FormHandler form for the login form.</li> <li>Catalyst::ActionRole::NeedsLogin - Used to cause a specific path to redirect to the login page if a user is not authenticated.</li>
</ul> <h2>TODO</h2>
<p>Here's a list of what I think needs working on, in no particular order.</p>
<p>Please feel free to add to or re-arrange this list :)</p>
<dl> 
<dt>Fix extension documentation</dt> 
 
<dt>Document all this stuff.</dt> 
 
<dt>Examples of use / customisation in documentation</dt> 
 
<dt>Fixing one uninitialized value warning in LoginRedirect</dt> 
 
<dt>Disable the use of NeedsLogin ActionRole when WithRedirect is not loaded</dt> 

</dl> <h2>SOURCE CODE</h2>
<pre>    http://github.com/bobtfish/catalystx-simplelogin/tree/master
    git://github.com/bobtfish/catalystx-simplelogin.git
</pre>
<p>Forks and patches are welcome. #formhandler or #catalyst (irc.perl.org) are both good places to ask about using or developing this code.</p> <h2>SEE ALSO</h2>
<ul> <li>Catalyst</li> <li>Moose and Moose::Role</li> <li>MooseX::MethodAttributes::Role - Actions composed from Moose::Role.</li> <li>CatalystX::InjectComponent - Injects the controller class</li> <li>HTML::FormHandler - Generates the login form</li> <li>Catalyst::Plugin::Authentication - Responsible for the actual heavy lifting of authenticating the user</li> <li>Catalyst::Plugin::Session</li> <li>Catalyst::Controller - Allows you to decorate actions with roles (E.g Catalyst::ActionRole::NeedsLogin)</li> <li>CatalystX::Component::Traits - Allows Moose::Role to be composed onto components from config</li>
</ul> <h2>AUTHORS</h2>
<dl> 
<dt>Tomas Doran (t0m) &quot;bobtfish@bobtfish.net&quot;</dt> 
 
<dt>Zbigniew Lukasiak</dt> 
 
<dt>Stephan Jauernick (stephan48) &quot;stephan@stejau.de&quot;</dt> 
 
<dt>Gerda Shank (gshank) &quot;gshank@cpan.org&quot;</dt> 
 
<dt>Florian Ragwitz &quot;rafl@debian.org&quot;</dt> 
 
<dt>Shlomi Fish</dt> 
 
<dt>Oleg Kostyuk (cub-uanic) &quot;cub@cpan.org&quot;</dt> 

</dl> <h2>LICENSE</h2>
<p>Copyright 2009 Tomas Doran. Some rights reserved.</p>
<p>This software is free software, and is licensed under the same terms as perl itself.</p>
