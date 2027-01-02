---
title: "MCP::Server::Context(3)"
name: "mcp-server-context"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-server-context/"
description: "MCP::Server::Context – Request context container"
---

<p>MCP::Server::Context – Request context container</p> <h2>SYNOPSIS</h2>
<pre><code>  use MCP::Server::Context;
  my $context = MCP::Server::Context-&gt;new;
  $context-&gt;notify_progress(1, 2, 'halfway');</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Server::Context is a container for per-invocation request context.</p> <h2>ATTRIBUTES</h2>
<p>MCP::Server::Context implements the following attributes.</p> <h3>controller</h3>
<pre>  my $c    = $context-&gt;controller;
  $context = $context-&gt;controller(Mojolicious::Controller-&gt;new);
</pre>
<p>The Mojolicious::Controller serving the current request, when the HTTP transport is in use.</p> <h3>progress_token</h3>
<pre>  my $token = $context-&gt;progress_token;
  $context  = $context-&gt;progress_token('tok-1');
</pre>
<p>The progress token provided by the client in &quot;_meta.progressToken&quot;, or &quot;undef&quot; if none was sent.</p> <h3>session_id</h3>
<pre>  my $id   = $context-&gt;session_id;
  $context = $context-&gt;session_id('12345');
</pre>
<p>Identifier of the session this request belongs to.</p> <h3>transport</h3>
<pre>  my $transport = $context-&gt;transport;
  $context      = $context-&gt;transport(MCP::Server::Transport::HTTP-&gt;new);
</pre>
<p>The transport handling the current request.</p> <h2>METHODS</h2>
<p>MCP::Server::Context inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>notify</h3>
<pre>  my $bool = $context-&gt;notify($method);
  my $bool = $context-&gt;notify($method, {foo =&gt; 'bar'});
</pre>
<p>Send a JSON-RPC notification to the client associated with the current request. Returns true on success, or &quot;undef&quot; if no notification could be delivered.</p> <h3>notify_progress</h3>
<pre>  my $bool = $context-&gt;notify_progress($progress);
  my $bool = $context-&gt;notify_progress($progress, $total);
  my $bool = $context-&gt;notify_progress($progress, $total, $message);
</pre>
<p>Send a &quot;notifications/progress&quot; JSON-RPC notification for the progress token associated with the current request. Returns true on success, or &quot;undef&quot; if no progress token was provided by the client.</p> <h2>SEE ALSO</h2>
<p>MCP, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
