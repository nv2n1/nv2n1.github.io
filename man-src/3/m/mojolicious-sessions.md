---
title: "Mojolicious::Sessions(3)"
name: "mojolicious-sessions"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-sessions/"
description: "Mojolicious::Sessions – Session manager based on signed cookies"
---

<p>Mojolicious::Sessions – Session manager based on signed cookies</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Sessions;
  my $sessions = Mojolicious::Sessions-&gt;new;
  $sessions-&gt;cookie_name('myapp');
  $sessions-&gt;default_expiration(86400);</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Sessions manages sessions based on signed cookies for Mojolicious. All data gets serialized with Mojo::JSON and stored Base64 encoded on the client-side, but is protected from unwanted changes with a HMAC-SHA256 signature.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Sessions implements the following attributes.</p> <h3>cookie_domain</h3>
<pre>  my $domain = $sessions-&gt;cookie_domain;
  $sessions  = $sessions-&gt;cookie_domain('.example.com');
</pre>
<p>Domain for session cookies, not defined by default.</p> <h3>cookie_name</h3>
<pre>  my $name  = $sessions-&gt;cookie_name;
  $sessions = $sessions-&gt;cookie_name('session');
</pre>
<p>Name for session cookies, defaults to &quot;mojolicious&quot;.</p> <h3>cookie_path</h3>
<pre>  my $path  = $sessions-&gt;cookie_path;
  $sessions = $sessions-&gt;cookie_path('/foo');
</pre>
<p>Path for session cookies, defaults to &quot;/&quot;.</p> <h3>default_expiration</h3>
<pre>  my $time  = $sessions-&gt;default_expiration;
  $sessions = $sessions-&gt;default_expiration(3600);
</pre>
<p>Default time for sessions to expire in seconds from now, defaults to 3600. The expiration timeout gets refreshed for every request. Setting the value to 0 will allow sessions to persist until the browser window is closed, this can have security implications though. For more control you can also use the &quot;expiration&quot; and &quot;expires&quot; session values.</p>

<pre>  # Expiration date in seconds from now (persists between requests)
  $c-&gt;session(expiration =&gt; 604800);
  # Expiration date as absolute epoch time (only valid for one request)
  $c-&gt;session(expires =&gt; time + 604800);
  # Delete whole session by setting an expiration date in the past
  $c-&gt;session(expires =&gt; 1);
</pre> <h3>deserialize</h3>
<pre>  my $cb    = $sessions-&gt;deserialize;
  $sessions = $sessions-&gt;deserialize(sub ($bytes) {...});
</pre>
<p>A callback used to deserialize sessions, defaults to &quot;j&quot; in Mojo::JSON.</p>

<pre>  $sessions-&gt;deserialize(sub ($bytes) { return {} });
</pre> <h3>encrypted</h3>
<pre>  my $bool  = $sessions-&gt;encrypted;
  $sessions = $sessions-&gt;encrypted($bool);
</pre>
<p>Use encrypted session cookies instead of merely cryptographically signed ones.</p> <h3>samesite</h3>
<pre>  my $samesite = $sessions-&gt;samesite;
  $sessions    = $sessions-&gt;samesite('Strict');
</pre>
<p>Set the SameSite value on all session cookies, defaults to &quot;Lax&quot;.</p>

<pre>  # Disable SameSite feature
  $sessions-&gt;samesite(undef);
</pre> <h3>secure</h3>
<pre>  my $bool  = $sessions-&gt;secure;
  $sessions = $sessions-&gt;secure($bool);
</pre>
<p>Set the secure flag on all session cookies, so that browsers send them only over HTTPS connections.</p> <h3>serialize</h3>
<pre>  my $cb    = $sessions-&gt;serialize;
  $sessions = $sessions-&gt;serialize(sub ($hash) {...});
</pre>
<p>A callback used to serialize sessions, defaults to &quot;encode_json&quot; in Mojo::JSON.</p>

<pre>  $sessions-&gt;serialize(sub ($hash) { return '' });
</pre> <h2>METHODS</h2>
<p>Mojolicious::Sessions inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>load</h3>
<pre>  $sessions-&gt;load(Mojolicious::Controller-&gt;new);
</pre>
<p>Load session data from signed cookie.</p> <h3>store</h3>
<pre>  $sessions-&gt;store(Mojolicious::Controller-&gt;new);
</pre>
<p>Store session data in signed cookie.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
