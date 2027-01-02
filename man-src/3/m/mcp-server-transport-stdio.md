---
title: "MCP::Server::Transport::Stdio(3)"
name: "mcp-server-transport-stdio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-server-transport-stdio/"
description: "MCP::Server::Transport::Stdio – Stdio transport for MCP servers"
---

<p>MCP::Server::Transport::Stdio – Stdio transport for MCP servers</p> <h2>SYNOPSIS</h2>
<pre><code>  use MCP::Server::Transport::Stdio;
  my $stdio = MCP::Server::Transport::Stdio-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Server::Transport::Stdio is a transport for MCP (Model Context Protocol) server that reads requests from standard input (STDIN) and writes responses to standard output (STDOUT). It is designed for command-line tools and debugging tasks.</p> <h2>ATTRIBUTES</h2>
<p>MCP::Server::Transport::Stdio inherits all attributes from MCP::Server::Transport.</p> <h2>METHODS</h2>
<p>MCP::Server::Transport::Stdio inherits all methods from MCP::Server::Transport and implements the following new ones.</p> <h3>handle_requests</h3>
<pre>  $stdio-&gt;handle_requests;
</pre>
<p>Reads requests from standard input and prints responses to standard output.</p> <h3>notify</h3>
<pre>  my $bool = $stdio-&gt;notify($session_id, $method);
  my $bool = $stdio-&gt;notify($session_id, $method, {foo =&gt; 'bar'});
</pre>
<p>Send a JSON-RPC notification to standard output. The $session_id is ignored.</p> <h3>notify_all</h3>
<pre>  my $bool = $stdio-&gt;notify_all($method);
  my $bool = $stdio-&gt;notify_all($method, {foo =&gt; 'bar'});
</pre>
<p>Send a JSON-RPC notification to standard output.</p> <h2>SEE ALSO</h2>
<p>MCP, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
