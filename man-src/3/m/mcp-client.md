---
title: "MCP::Client(3)"
name: "mcp-client"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-client/"
description: "MCP::Server::Transport::HTTP – HTTP transport for MCP servers"
---

<p>MCP::Server::Transport::HTTP – HTTP transport for MCP servers</p> <h2>SYNOPSIS</h2>
<pre><code>  use MCP::Client;
  my $client = MCP::Client-&gt;new(url =&gt; 'http://localhost:3000/mcp');
  $client-&gt;initialize_session;
  my $tools = $client-&gt;list_tools;</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Client is a client for MCP (Model Context Protocol) that communicates with MCP servers over HTTP.</p> <h2>ATTRIBUTES</h2>
<p>MCP::Client inherits all attributes from Mojo::Base and implements the following new ones.</p> <h3>name</h3>
<pre>  my $name = $client-&gt;name;
  $client  = $client-&gt;name('PerlClient');
</pre>
<p>The name of the client, defaults to &quot;PerlClient&quot;.</p> <h3>session_id</h3>
<pre>  my $session_id = $client-&gt;session_id;
  $client        = $client-&gt;session_id('12345');
</pre>
<p>The session ID for the client, used to maintain state across requests.</p> <h3>ua</h3>
<pre>  my $ua  = $client-&gt;ua;
  $client = $client-&gt;ua(Mojo::UserAgent-&gt;new);
</pre>
<p>The user agent used for making HTTP requests, defaults to a new instance of Mojo::UserAgent.</p> <h3>url</h3>
<pre>  my $url  = $client-&gt;url;
  $client  = $client-&gt;url('http://localhost:3000/mcp');
</pre>
<p>The URL of the MCP server, defaults to &quot;http://localhost:3000/mcp&quot;.</p> <h3>version</h3>
<pre>  my $version = $client-&gt;version;
  $client     = $client-&gt;version('1.0.0');
</pre>
<p>The version of the client, defaults to 1.0.0.</p> <h2>METHODS</h2>
<p>MCP::Client inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>build_request</h3>
<pre>  my $request = $client-&gt;build_request('method_name', {param1 =&gt; 'value1'});
</pre>
<p>Builds a JSON-RPC request with the given method name and parameters.</p> <h3>build_notification</h3>
<pre>  my $notification = $client-&gt;build_notification('method_name', {param1 =&gt; 'value1'});
</pre>
<p>Builds a JSON-RPC notification with the given method name and parameters.</p> <h3>call_tool</h3>
<pre>  my $result = $client-&gt;call_tool('tool_name');
  my $result = $client-&gt;call_tool('tool_name', {arg1 =&gt; 'value1'});
</pre>
<p>Calls a tool on the MCP server with the specified name and arguments, returning the result.</p> <h3>delete_session</h3>
<pre>  my $bool = $client-&gt;delete_session;
</pre>
<p>Send a &quot;DELETE&quot; request to terminate the current session on the MCP server, and clear the local &quot;session_id&quot;. Returns true on success, or &quot;undef&quot; if no session is active. The server only honors this when it was configured with &quot;streaming =&gt; 1&quot;.</p> <h3>get_prompt</h3>
<pre>  my $result = $client-&gt;get_prompt('prompt_name');
  my $result = $client-&gt;get_prompt('prompt_name', {arg1 =&gt; 'value1'});
</pre>
<p>Get a prompt from the MCP server with the specified name and arguments, returning the result.</p> <h3>initialize_session</h3>
<pre>  my $result = $client-&gt;initialize_session;
</pre>
<p>Initializes a session with the MCP server, setting up the protocol version and client information.</p> <h3>list_prompts</h3>
<pre>  my $prompts = $client-&gt;list_prompts;
</pre>
<p>Lists all available prompts on the MCP server.</p> <h3>list_resources</h3>
<pre>  my $resources = $client-&gt;list_resources;
</pre>
<p>Lists all available resources on the MCP server.</p> <h3>list_tools</h3>
<pre>  my $tools = $client-&gt;list_tools;
</pre>
<p>Lists all available tools on the MCP server.</p> <h3>ping</h3>
<pre>  my $result = $client-&gt;ping;
</pre>
<p>Sends a ping request to the MCP server to check connectivity.</p> <h3>read_resource</h3>
<pre>  my $result = $client-&gt;read_resource('file:///path/to/resource.txt');
</pre>
<p>Reads a resource from the MCP server with the specified URI, returning the result.</p> <h3>send_request</h3>
<pre>  my $response = $client-&gt;send_request($request);
</pre>
<p>Sends a JSON-RPC request to the MCP server and returns the response.</p> <h2>SEE ALSO</h2>
<p>MCP, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
