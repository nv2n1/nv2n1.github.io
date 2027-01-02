---
title: "MCP::Server::Transport(3)"
name: "mcp-server-transport"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-server-transport/"
description: "MCP:Transport – Transport base class"
---

<p>MCP:Transport – Transport base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyMCPTransport;
  use Mojo::Base 'MCP::Server::Transport';
  1;</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Server::Transport is a base class for MCP (Model Context Protocol) transport implementations.</p> <h2>ATTRIBUTES</h2>
<p>MCP::Server::Transport implements the following attributes.</p> <h3>server</h3>
<pre>  my $server = $transport-&gt;server;
  $transport = $transport-&gt;server(MCP::Server-&gt;new);
</pre>
<p>The server instance that this transport is associated with.</p> <h2>METHODS</h2>
<p>MCP::Server::Transport implements the following methods.</p> <h3>notifications</h3>
<pre>  my $bool = $transport-&gt;notifications;
</pre>
<p>True when the transport can push server-to-client notifications outside an in-flight response.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
