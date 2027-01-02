---
title: "MCP::Primitive(3)"
name: "mcp-primitive"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-primitive/"
description: "MCP::Primitive – Primitive base class"
---

<p>MCP::Primitive – Primitive base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyMCPPrimitive;
  use Mojo::Base 'MCP::Primitive';
  1;</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Primitive is a base class for MCP (Model Context Protocol) primitives such as MCP::Tool, MCP::Prompt, and MCP::Resource.</p> <h2>METHODS</h2>
<p>MCP::Primitive inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>context</h3>
<pre>  my $context = $primitive-&gt;context;
</pre>
<p>Returns the MCP::Server::Context for the current request. Capture this before an async boundary to keep using its notification methods from later callbacks.</p>

<pre>  # Get controller for requests using the HTTP transport
  my $c = $primitive-&gt;context-&gt;controller;
</pre> <h2>SEE ALSO</h2>
<p>MCP, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
