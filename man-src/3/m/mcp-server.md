---
title: "MCP::Server(3)"
name: "mcp-server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-server/"
description: "MCP::Server – MCP server implementation"
---

<p>MCP::Server – MCP server implementation</p> <h2>SYNOPSIS</h2>
<pre><code>  use MCP::Server;
  my $server = MCP::Server-&gt;new(name =&gt; 'MyServer');
  $server-&gt;tool(
    name         =&gt; 'echo',
    description  =&gt; 'Echo the input text',
    input_schema =&gt; {type =&gt; 'object', properties =&gt; {msg =&gt; {type =&gt; 'string'}}, required =&gt; ['msg']},
    code         =&gt; sub ($tool, $args) {
      return "Echo: $args-&gt;{msg}";
    }
  );
  $server-&gt;prompt(
    name        =&gt; 'echo',
    description =&gt; 'A prompt to demonstrate the echo tool',
    code        =&gt; sub ($prompt, $args) {
      return 'Use the echo tool with the message "Hello, World!"';
    }
  );
  $server-&gt;resource(
    uri         =&gt; 'file:///example.txt',
    name        =&gt; 'example',
    description =&gt; 'A simple text resource',
    mime_type   =&gt; 'text/plain',
    code        =&gt; sub ($resource) {
      return 'This is an example resource content.';
    }
  );
  $server-&gt;to_stdio;</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Server is an MCP (Model Context Protocol) server.</p> <h2>EVENTS</h2>
<p>MCP::Server inherits all events from Mojo::EventEmitter and emits the following new ones.</p> <h3>prompts</h3>
<pre>  $server-&gt;on(prompts =&gt; sub ($server, $prompts, $context) { ... });
</pre>
<p>Emitted whenever the list of prompts is accessed.</p> <h3>resources</h3>
<pre>  $server-&gt;on(resources =&gt; sub ($server, $resources, $context) { ... });
</pre>
<p>Emitted whenever the list of resources is accessed.</p> <h3>tools</h3>
<pre>  $server-&gt;on(tools =&gt; sub ($server, $tools, $context) { ... });
</pre>
<p>Emitted whenever the list of tools is accessed.</p> <h2>ATTRIBUTES</h2>
<p>MCP::Server implements the following attributes.</p> <h3>name</h3>
<pre>  my $name = $server-&gt;name;
  $server  = $server-&gt;name('MyServer');
</pre>
<p>The name of the server, used for identification.</p> <h3>prompts</h3>
<pre>  my $prompts = $server-&gt;prompts;
  $server    = $server-&gt;prompts([MCP::Prompt-&gt;new]);
</pre>
<p>An array reference containing registered prompts.</p> <h3>resources</h3>
<pre>  my $resources = $server-&gt;resources;
  $server      = $server-&gt;resources([MCP::Resource-&gt;new]);
</pre>
<p>An array reference containing registered resources.</p> <h3>tools</h3>
<pre>  my $tools = $server-&gt;tools;
  $server   = $server-&gt;tools([MCP::Tool-&gt;new]);
</pre>
<p>An array reference containing registered tools.</p> <h3>transport</h3>
<pre>  my $transport = $server-&gt;transport;
  $server       = $server-&gt;transport(MCP::Server::Transport::HTTP-&gt;new);
</pre>
<p>The transport layer used by the server, such as MCP::Server::Transport::HTTP or MCP::Server::Transport::Stdio.</p> <h3>version</h3>
<pre>  my $version = $server-&gt;version;
  $server     = $server-&gt;version('1.0.0');
</pre>
<p>The version of the server.</p> <h2>METHODS</h2>
<p>MCP::Tool inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>handle</h3>
<pre>  my $response = $server-&gt;handle($request, $context);
</pre>
<p>Handle a JSON-RPC request and return a response.</p> <h3>notify_list_changed</h3>
<pre>  my $bool = $server-&gt;notify_list_changed('tools');
</pre>
<p>Broadcast a &quot;notifications/$kind/list_changed&quot; JSON-RPC notification to all connected clients. Returns true on success, or &quot;undef&quot; if no notification could be delivered.</p> <h3>prompt</h3>
<pre>  my $prompt = $server-&gt;prompt(
    name        =&gt; 'my_prompt',
    description =&gt; 'A sample prompt',
    arguments   =&gt; [{name =&gt; 'foo', description =&gt; 'Whatever', required =&gt; 1}],
    code        =&gt; sub ($prompt, $args) { ... }
  );
</pre>
<p>Register a new prompt with the server.</p> <h3>resource</h3>
<pre>  my $resource = $server-&gt;resource(
    uri         =&gt; 'file://my_resource',
    name        =&gt; 'sample_resource',
    description =&gt; 'A sample resource',
    mime_type   =&gt; 'text/plain',
    code        =&gt; sub ($resource) { ... }
  );
</pre>
<p>Register a new resource with the server.</p> <h3>to_action</h3>
<pre>  my $action = $server-&gt;to_action;
  my $action = $server-&gt;to_action({streaming =&gt; 1});
</pre>
<p>Convert the server to a Mojolicious action. Any options are passed through to the constructor of MCP::Server::Transport::HTTP; in particular, &quot;streaming =&gt; 1&quot; opts in to the server-to-client SSE stream and explicit session termination.</p> <h3>to_stdio</h3>
<pre>  $server-&gt;to_stdio;
</pre>
<p>Handles JSON-RPC requests over standard input/output.</p> <h3>tool</h3>
<pre>  my $tool = $server-&gt;tool(
    name         =&gt; 'my_tool',
    description  =&gt; 'A sample tool',
    input_schema =&gt; {type =&gt; 'object', properties =&gt; {foo =&gt; {type =&gt; 'string'}}},
    code         =&gt; sub ($tool, $args) { ... }
  );
</pre>
<p>Register a new tool with the server.</p> <h2>SEE ALSO</h2>
<p>MCP, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
