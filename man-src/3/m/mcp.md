---
title: "MCP(3)"
name: "mcp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp/"
description: "MCP – Model Context Protocol Perl SDK"
---

<p>MCP – Model Context Protocol Perl SDK</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Lite -signatures;
  use MCP::Server;
  my $server = MCP::Server-&gt;new;
  $server-&gt;tool(
    name         =&gt; 'time',
    description  =&gt; 'Get the current local time',
    code         =&gt; sub ($tool, $args) {
      return localtime(time);
    }
  );
  any '/mcp' =&gt; $server-&gt;to_action;
  app-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>Connect Perl with AI using the Model Context Protocol (MCP). Currently this module is focused on tool calling and prompts, but it will be extended to support other MCP features in the future. At its core, MCP is all about text processing, making it a great fit for Perl.</p>
<p><i>Streamable HTTP Transport</i></p>
<p>Use the &quot;to_action&quot; in MCP::Server method to add an MCP endpoint to any Mojolicious application. The tool name and description are used for discovery, and the JSON schema &lt;https://json-schema.org&gt; is used to validate the input.</p>

<pre>  use Mojolicious::Lite -signatures;
  use MCP::Server;
  my $server = MCP::Server-&gt;new;
  $server-&gt;tool(
    name         =&gt; 'echo',
    description  =&gt; 'Echo the input text',
    input_schema =&gt; {type =&gt; 'object', properties =&gt; {msg =&gt; {type =&gt; 'string'}}, required =&gt; ['msg']},
    code         =&gt; sub ($tool, $args) {
      return &quot;Echo: $args-&gt;{msg}&quot;;
    }
  );
  any '/mcp' =&gt; $server-&gt;to_action;
  app-&gt;start;
</pre>
<p>Authentication can be added by the web application, just like for any other route. To allow for MCP applications to scale with prefork web servers, server to client streaming is currentlly avoided when possible.</p>
<p><i>Stdio Transport</i></p>
<p>Build local command line applications and use the stdio transport for testing with the &quot;to_stdio&quot; in MCP::Server method.</p>

<pre>  use Mojo::Base -strict, -signatures;
  use MCP::Server;
  my $server = MCP::Server-&gt;new;
  $server-&gt;tool(
    name         =&gt; 'echo',
    description  =&gt; 'Echo the input text',
    input_schema =&gt; {type =&gt; 'object', properties =&gt; {msg =&gt; {type =&gt; 'string'}}, required =&gt; ['msg']},
    code         =&gt; sub ($tool, $args) {
      return &quot;Echo: $args-&gt;{msg}&quot;;
    }
  );
  $server-&gt;to_stdio;
</pre>
<p>Just run the script and type requests on the command line.</p>

<pre>  $ perl examples/echo_stdio.pl
  {&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;id&quot;:&quot;1&quot;,&quot;method&quot;:&quot;tools/list&quot;}
  {&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;id&quot;:&quot;2&quot;,&quot;method&quot;:&quot;tools/call&quot;,&quot;params&quot;:{&quot;name&quot;:&quot;echo&quot;,&quot;arguments&quot;:{&quot;msg&quot;:&quot;hello perl&quot;}}}
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2025-2026, Sebastian Riedel.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the MIT license.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
