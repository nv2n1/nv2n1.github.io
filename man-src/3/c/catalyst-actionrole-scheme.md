---
title: "Catalyst::ActionRole::Scheme(3)"
name: "catalyst-actionrole-scheme"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-actionrole-scheme/"
description: "Catalyst::ActionRole::Scheme – Match on HTTP Request Scheme"
---

<p>Catalyst::ActionRole::Scheme – Match on HTTP Request Scheme</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Web::Controller::MyController;
    use base 'Catalyst::Controller';
    sub is_http :Path(scheme) Scheme(http) Args(0) {
      my ($self, $c) = @_;
      Test::More::is $c-&gt;action-&gt;scheme, 'http';
      $c-&gt;response-&gt;body("is_http");
    }
    sub is_https :Path(scheme) Scheme(https) Args(0)  {
      my ($self, $c) = @_;
      Test::More::is $c-&gt;action-&gt;scheme, 'https';
      $c-&gt;response-&gt;body("is_https");
    }
    1;</code></pre><h2>DESCRIPTION</h2>
<p>This is an action role that lets your Catalyst::Action match on the scheme type of the request. Typically this is &quot;http&quot; or &quot;https&quot; but other common schemes that Catalyst can handle include &quot;ws&quot; and &quot;wss&quot; (web socket and web socket secure).</p>
<p>This also ensures that if you use &quot;uri_for&quot; on an action that specifies a match scheme, that the generated URI object sets its scheme to that automatically (rather than the scheme of the current request object, which is and remains the default behavior.)</p>
<p>For matching purposes, we match strings but the casing is insensitive.</p> <h2>REQUIRES</h2>
<p>This role requires the following methods in the consuming class.</p> <h3>match</h3> <h3>match_captures</h3>
<p>Returns 1 if the action matches the existing request and zero if not.</p> <h2>METHODS</h2>
<p>This role defines the following methods</p> <h3>match</h3> <h3>match_captures</h3>
<p>Around method modifier that return 1 if the scheme matches</p> <h3>list_extra_info</h3>
<p>Add the scheme declaration if present to the debug screen.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst</p> <h2>COPYRIGHT</h2>
<p>See Catalyst</p>
