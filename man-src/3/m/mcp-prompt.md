---
title: "MCP::Prompt(3)"
name: "mcp-prompt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-prompt/"
description: "MCP::Prompt – Prompt container"
---

<p>MCP::Prompt – Prompt container</p> <h2>SYNOPSIS</h2>
<pre><code>  use MCP::Prompt;
  my $prompt = MCP::Prompt-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Prompt is a container for prompts.</p> <h2>ATTRIBUTES</h2>
<p>MCP::Prompt implements the following attributes.</p> <h3>arguments</h3>
<pre>  my $args = $prompt-&gt;arguments;
  $prompt   = $prompt-&gt;arguments([{name =&gt; 'foo', description =&gt; 'Whatever', required =&gt; 1}]);
</pre>
<p>Arguments for the prompt.</p> <h3>code</h3>
<pre>  my $code = $prompt-&gt;code;
  $prompt  = $prompt-&gt;code(sub { ... });
</pre>
<p>Prompt code.</p> <h3>description</h3>
<pre>  my $description = $prompt-&gt;description;
  $prompt         = $prompt-&gt;description('A brief description of the prompt');
</pre>
<p>Description of the prompt.</p> <h3>name</h3>
<pre>  my $name = $prompt-&gt;name;
  $prompt  = $prompt-&gt;name('my_prompt');
</pre>
<p>Name of the Prompt.</p> <h2>METHODS</h2>
<p>MCP::Prompt inherits all methods from MCP::Primitive and implements the following new ones.</p> <h3>call</h3>
<pre>  my $result = $prompt-&gt;call($args, $context);
</pre>
<p>Calls the prompt with the given arguments and context, returning a result. The result can be a promise or a direct value.</p> <h3>text_prompt</h3>
<pre>  my $result = $prompt-&gt;text_prompt('Some text');
  my $result = $prompt-&gt;text_prompt('Some text', $role);
  my $result = $prompt-&gt;text_prompt('Some text', $role, $description);
</pre>
<p>Returns a text prompt in the expected format.</p> <h3>validate_input</h3>
<pre>  my $bool = $prompt-&gt;validate_input($args);
</pre>
<p>Validates the input arguments. Returns true if validation failed.</p> <h2>SEE ALSO</h2>
<p>MCP, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
