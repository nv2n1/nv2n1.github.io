---
title: "MCP::Server::Session(3)"
name: "mcp-server-session"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-server-session/"
description: "MCP::Server::Session – Session container"
---

<p>MCP::Server::Session – Session container</p> <h2>SYNOPSIS</h2>
<pre><code>  use MCP::Server::Session;
  my $session = MCP::Server::Session-&gt;new(id =&gt; '12345');
  $session-&gt;touch;</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Server::Session is a container for per-session state.</p> <h2>ATTRIBUTES</h2>
<p>MCP::Server::Session implements the following attributes.</p> <h3>id</h3>
<pre>  my $id   = $session-&gt;id;
  $session = $session-&gt;id('12345');
</pre>
<p>The session identifier.</p> <h3>last_used</h3>
<pre>  my $time = $session-&gt;last_used;
  $session = $session-&gt;last_used(time);
</pre>
<p>Epoch seconds of the last activity on this session, defaults to the time the session was created. Updated by &quot;touch&quot;.</p> <h3>stream</h3>
<pre>  my $stream = $session-&gt;stream;
  $session   = $session-&gt;stream(Mojolicious::Controller-&gt;new);
</pre>
<p>The Mojolicious::Controller currently serving the server-to-client SSE stream for this session, or &quot;undef&quot; if no stream is open.</p> <h2>METHODS</h2>
<p>MCP::Server::Session inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>touch</h3>
<pre>  $session = $session-&gt;touch;
</pre>
<p>Set &quot;last_used&quot; to the current time.</p> <h2>SEE ALSO</h2>
<p>MCP, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
