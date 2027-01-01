---
title: "Mojo::SSE(3)"
name: "mojo-sse"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-sse/"
description: "Mojo::SSE – Server-Sent Events"
---

<p>Mojo::SSE – Server-Sent Events</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::SSE qw(build_event parse_event);</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::SSE implements the Server-Sent Events protocol. Note that this module is <b>EXPERIMENTAL</b> and may change without warning!</p> <h2>FUNCTIONS</h2>
<p>Mojo::SSE implements the following functions, which can be imported individually.</p> <h3>build_event</h3>
<pre>  my $bytes = build_event $event, $chars;
</pre>
<p>Build Server-Sent Event.</p> <h3>parse_event</h3>
<pre>  my $event = parse_event \$bytes;
</pre>
<p>Parse Server-Sent Event. Returns &quot;undef&quot; if no complete event was found.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
