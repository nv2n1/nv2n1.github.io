---
title: "CatalystX::SimpleLogin::TraitFor::Controller::Login::Logout(3)"
name: "catalystx-simplelogin-traitfor-controller-login-logout"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalystx-simplelogin-traitfor-controller-login-logout/"
description: "CatalystX::SimpleLogin::TraitFor::Controller::Login::Logout – log users out"
---

<p>CatalystX::SimpleLogin::TraitFor::Controller::Login::Logout – log users out</p> <h2>DESCRIPTION</h2>
<p>Simple controller role for logging users out. Provides a &quot;logout&quot; action (at /logout by default) which redirects the user to the homepage by default.</p> <h2>ACTIONS</h2> <h3>logout : Chained('/') PathPart('logout') <b>Args</b>(0)</h3>
<p>Calls &quot;$c-&gt;logout&quot;, then redirects to the logout uri retuned by &quot;$self-&gt;redirect_after_logout_uri&quot;.</p> <h2>METHODS</h2> <h3>redirect_after_logout_uri</h3>
<p>Returns the uri to redirect to after logout.</p>
<p>Defaults to &quot;$c-&gt;uri_for('/');&quot; you can override this by setting the &quot;&lt;redirect_after_logout_uri&quot;&gt; key in config to a path to be passed to &quot;$c-&gt;uri_for&quot;.</p>
<p>Alternatively, you can write your own redirect_after_logout_uri in your Login controller if you are extending CatalystX::SimpleLogin and it will override the method from this role.</p> <h3>do_clear_session_on_logout</h3>
<p>Deletes the session after a logout.</p>
<p>To enable this use the following in your config: <br/> __PACKAGE__-&gt;config('Controller::Login' =&gt; { clear_session_on_logout =&gt; 1 });</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CatalystX::SimpleLogin::Controller::Login</dt> 

</dl> <h2>AUTHORS</h2>
<p>See CatalystX::SimpleLogin for authors.</p> <h2>LICENSE</h2>
<p>See CatalystX::SimpleLogin for license.</p>
