---
title: "MCP::Server::Transport::HTTP(3)"
name: "mcp-server-transport-http"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-server-transport-http/"
description: "MCP::Server::Transport::HTTP – HTTP transport for MCP servers"
---

<p>MCP::Server::Transport::HTTP – HTTP transport for MCP servers</p> <h2>SYNOPSIS</h2>
<pre><code>  use MCP::Server::Transport::HTTP;
  my $http = MCP::Server::Transport::HTTP-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Server::Transport::HTTP is a transport for MCP (Model Context Protocol) server that uses HTTP as the underlying transport mechanism.</p>
<p>By default only &quot;POST&quot; requests are handled. When &quot;streaming&quot; is enabled, the transport additionally supports the server-to-client SSE stream (&quot;GET&quot;) and explicit session termination (&quot;DELETE&quot;) defined by the Streamable HTTP transport. Note that this requires per-process state and is therefore not compatible with pre-forking web servers.</p> <h2>ATTRIBUTES</h2>
<p>MCP::Server::Transport::HTTP inherits all attributes from MCP::Server::Transport and implements the following new ones.</p> <h3>heartbeat</h3>
<pre>  my $seconds = $http-&gt;heartbeat;
  $http       = $http-&gt;heartbeat(30);
</pre>
<p>Interval in seconds at which a keep-alive comment is sent on each open server-to-client stream. Defaults to 30; set to 0 to disable. Useful when running behind reverse proxies that close idle connections. Only used when &quot;streaming&quot; is enabled.</p> <h3>session_timeout</h3>
<pre>  my $seconds = $http-&gt;session_timeout;
  $http       = $http-&gt;session_timeout(3600);
</pre>
<p>Idle timeout in seconds for sessions without an open server-to-client stream. Defaults to 3600; set to 0 to disable. A periodic sweep removes sessions whose last activity is older than this value, so the effective lifetime of an idle session is up to twice the configured timeout. Only used when &quot;streaming&quot; is enabled.</p> <h3>sessions</h3>
<pre>  my $sessions = $http-&gt;sessions;
  $http        = $http-&gt;sessions({});
</pre>
<p>Per-process registry of active MCP::Server::Session objects, keyed by session ID. Only used when &quot;streaming&quot; is enabled.</p> <h3>streaming</h3>
<pre>  my $bool = $http-&gt;streaming;
  $http    = $http-&gt;streaming(1);
</pre>
<p>Enable server-to-client streaming and session lifecycle management. Defaults to false. When enabled, the transport tracks all sessions in &quot;sessions&quot;, accepts &quot;GET&quot; requests to open a long-lived SSE stream the server can push notifications to, and accepts &quot;DELETE&quot; requests to terminate a session. Requests for unknown sessions are rejected with status 404.</p> <h2>METHODS</h2>
<p>MCP::Server::Transport::HTTP inherits all methods from MCP::Server::Transport and implements the following new ones.</p> <h3>handle_request</h3>
<pre>  $http-&gt;handle_request(Mojolicious::Controller-&gt;new);
</pre>
<p>Handles an incoming HTTP request.</p> <h3>notifications</h3>
<pre>  my $bool = $http-&gt;notifications;
</pre>
<p>True when &quot;streaming&quot; is enabled, false otherwise.</p> <h3>notify</h3>
<pre>  my $bool = $http-&gt;notify($session_id, $method);
  my $bool = $http-&gt;notify($session_id, $method, {foo =&gt; 'bar'});
</pre>
<p>Send a JSON-RPC notification to the open SSE stream of a session. Returns true on success, or &quot;undef&quot; if the session does not exist or has no open stream. Only available when &quot;streaming&quot; is enabled.</p> <h3>notify_all</h3>
<pre>  my $bool = $http-&gt;notify_all($method);
  my $bool = $http-&gt;notify_all($method, {foo =&gt; 'bar'});
</pre>
<p>Send a JSON-RPC notification to the open SSE stream of every active session. Returns true on success, or &quot;undef&quot; when &quot;streaming&quot; is disabled.</p> <h2>SEE ALSO</h2>
<p>MCP, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
