---
title: "Mojolicious::Plugin::Minion::Admin(3)"
name: "mojolicious-plugin-minion-admin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-minion-admin/"
description: "Mojolicious::Plugin::Minion::Admin – Admin UI"
---

<p>Mojolicious::Plugin::Minion::Admin – Admin UI</p> <h2>SYNOPSIS</h2>
<pre><code>  # Mojolicious
  $self-&gt;plugin('Minion::Admin');
  # Mojolicious::Lite
  plugin 'Minion::Admin';
  # Secure access to the admin ui with Basic authentication
  my $under = $self-&gt;routes-&gt;under('/minion' =&gt;sub ($c) {
    return 1 if $c-&gt;req-&gt;url-&gt;to_abs-&gt;userinfo eq 'Bender:rocks';
    $c-&gt;res-&gt;headers-&gt;www_authenticate('Basic');
    $c-&gt;render(text =&gt; 'Authentication required!', status =&gt; 401);
    return undef;
  });
  $self-&gt;plugin('Minion::Admin' =&gt; {route =&gt; $under});</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::Minion::Admin is a Mojolicious plugin providing an admin ui for the Minion job queue.</p> <h2>OPTIONS</h2>
<p>Mojolicious::Plugin::Minion::Admin supports the following options.</p> <h3>return_to</h3>
<pre>  # Mojolicious::Lite
  plugin 'Minion::Admin' =&gt; {return_to =&gt; 'some_route'};
</pre>
<p>Name of route or path to return to when leaving the admin ui, defaults to &quot;/&quot;.</p> <h3>route</h3>
<pre>  # Mojolicious::Lite
  plugin 'Minion::Admin' =&gt; {route =&gt; app-&gt;routes-&gt;any('/admin')};
</pre>
<p>Mojolicious::Routes::Route object to attach the admin ui to, defaults to generating a new one with the prefix &quot;/minion&quot;.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin::Minion::Admin inherits all methods from Mojolicious::Plugin and implements the following new ones.</p> <h3>register</h3>
<pre>  $plugin-&gt;register(Mojolicious-&gt;new);
</pre>
<p>Register plugin in Mojolicious application.</p> <h2>SEE ALSO</h2>
<p>Minion, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
