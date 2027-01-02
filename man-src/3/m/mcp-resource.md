---
title: "MCP::Resource(3)"
name: "mcp-resource"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-resource/"
description: "MCP::Resource – Resource container"
---

<p>MCP::Resource – Resource container</p> <h2>SYNOPSIS</h2>
<pre><code>  use MCP::Resource;
  my $resource = MCP::Resource-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Resource is a container for resources.</p> <h2>ATTRIBUTES</h2>
<p>MCP::Resource implements the following attributes.</p> <h3>code</h3>
<pre>  my $code  = $resource-&gt;code;
  $resource = $resource-&gt;code(sub { ... });
</pre>
<p>Resource code.</p> <h3>description</h3>
<pre>  my $description = $resource-&gt;description;
  $resource       = $resource-&gt;description('A brief description of the resource');
</pre>
<p>Description of the resource.</p> <h3>mime_type</h3>
<pre>  my $mime_type = $resource-&gt;mime_type;
  $resource     = $resource-&gt;mime_type('text/plain');
</pre>
<p>MIME type of the resource.</p> <h3>name</h3>
<pre>  my $name  = $resource-&gt;name;
  $resource = $resource-&gt;name('my_resource');
</pre>
<p>Name of the resource.</p> <h3>uri</h3>
<pre>  my $uri  = $resource-&gt;uri;
  $resource = $resource-&gt;uri('file:///path/to/resource.txt');
</pre>
<p>URI of the resource.</p> <h2>METHODS</h2>
<p>MCP::Resource inherits all methods from MCP::Primitive and implements the following new ones.</p> <h3>binary_resource</h3>
<pre>  my $result = $resource-&gt;binary_resource($data);
</pre>
<p>Returns a binary resource in the expected format.</p> <h3>call</h3>
<pre>  my $result = $resource-&gt;call($context);
</pre>
<p>Calls the resource with context, returning a result. The result can be a promise or a direct value.</p> <h3>text_resource</h3>
<pre>  my $result = $resource-&gt;text_resource('Some text');
</pre>
<p>Returns a text resource in the expected format.</p> <h2>SEE ALSO</h2>
<p>MCP, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
