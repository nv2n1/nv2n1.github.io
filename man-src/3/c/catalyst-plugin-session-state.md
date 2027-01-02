---
title: "Catalyst::Plugin::Session::State(3)"
name: "catalyst-plugin-session-state"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-session-state/"
description: "Catalyst::Plugin::Session::State – Base class for session state preservation plugins."
---

<p>Catalyst::Plugin::Session::State – Base class for session state preservation plugins.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Catalyst::Plugin::Session::State::MyBackend;
    use base qw/Catalyst::Plugin::Session::State/;</code></pre><h2>DESCRIPTION</h2>
<p>This class doesn't actually provide any functionality, but when the &quot;Catalyst::Plugin::Session&quot; module sets up it will check to see that &quot;YourApp-&gt;isa(&quot;Catalyst::Plugin::Session::State&quot;)&quot;.</p>
<p>When you write a session state plugin you should subclass this module this reason only.</p> <h2>WRITING STATE PLUGINS</h2>
<p>To write a session state plugin you usually need to extend two methods:</p>
<dl> 
<dt>prepare_(action|cookies|whatever)</dt> 
<dd>Set &quot;sessionid&quot; (accessor) at <b>prepare</b> time using data in the request. <p>Note that this must happen <b>before</b> other &quot;prepare_action&quot; instances, in order to get along with Catalyst::Plugin::Session. Overriding &quot;prepare_cookies&quot; is probably the stablest approach.</p> </dd> 
<dt>finalize</dt> 
<dd>Modify the response at to include the session ID if &quot;sessionid&quot; is defined, using whatever scheme you use. For example, set a cookie.</dd>
</dl>
