---
title: "MCP::Tool(3)"
name: "mcp-tool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcp-tool/"
description: "MCP::Tool – Tool container"
---

<p>MCP::Tool – Tool container</p> <h2>SYNOPSIS</h2>
<pre><code>  use MCP::Tool;
  my $tool = MCP::Tool-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>MCP::Tool is a container for tools to be called.</p> <h2>ATTRIBUTES</h2>
<p>MCP::Tool implements the following attributes.</p> <h3>annotations</h3>
<pre>  my $annotations = $tool-&gt;annotations;
  $tool           = $tool-&gt;annotations({title =&gt; '...'});
</pre>
<p>Optional annotations for the tool which provide additional metadata about the tool behavior.</p> <h3>code</h3>
<pre>  my $code = $tool-&gt;code;
  $tool    = $tool-&gt;code(sub { ... });
</pre>
<p>Tool code.</p> <h3>description</h3>
<pre>  my $description = $tool-&gt;description;
  $tool           = $tool-&gt;description('A brief description of the tool');
</pre>
<p>Description of the tool.</p> <h3>input_schema</h3>
<pre>  my $schema = $tool-&gt;input_schema;
  $tool      = $tool-&gt;input_schema({type =&gt; 'object', properties =&gt; {foo =&gt; {type =&gt; 'string'}}});
</pre>
<p>JSON schema for validating input arguments.</p> <h3>name</h3>
<pre>  my $name = $tool-&gt;name;
  $tool    = $tool-&gt;name('my_tool');
</pre>
<p>Name of the tool.</p> <h3>output_schema</h3>
<pre>  my $schema = $tool-&gt;output_schema;
  $tool      = $tool-&gt;output_schema({type =&gt; 'object', properties =&gt; {foo =&gt; {type =&gt; 'string'}}});
</pre>
<p>JSON schema for validating output results.</p> <h2>METHODS</h2>
<p>MCP::Tool inherits all methods from MCP::Primitive and implements the following new ones.</p> <h3>audio_result</h3>
<pre>  my $result = $tool-&gt;audio_result($bytes, $options, $is_error);
</pre>
<p>Returns an audio result in the expected format, optionally marking it as an error.</p>
<p>These options are currently available:</p>
<dl> 
<dt>mime_type</dt> 
<dd> <pre>  mime_type =&gt; 'audio/wav'
    </pre> <p>Specifies the MIME type of the audio, defaults to &quot;audio/wav&quot;.</p> </dd>
</dl> <h3>call</h3>
<pre>  my $result = $tool-&gt;call($args, $context);
</pre>
<p>Calls the tool with the given arguments and context, returning a result. The result can be a promise or a direct value.</p> <h3>image_result</h3>
<pre>  my $result = $tool-&gt;image_result($bytes, $options, $is_error);
</pre>
<p>Returns an image result in the expected format, optionally marking it as an error.</p>
<p>These options are currently available:</p>
<dl> 
<dt>annotations</dt> 
<dd> <pre>  annotations =&gt; {audience =&gt; ['user']}
    </pre> <p>Annotations for the image.</p> </dd> 
<dt>mime_type</dt> 
<dd> <pre>  mime_type =&gt; 'image/png'
    </pre> <p>Specifies the MIME type of the image, defaults to &quot;image/png&quot;.</p> </dd>
</dl> <h3>resource_link_result</h3>
<pre>  my $result = $tool-&gt;resource_link_result($uri, $options, $is_error);
</pre>
<p>Returns a resource link result in the expected format, optionally marking it as an error.</p>
<p>These options are currently available:</p>
<dl> 
<dt>annotations</dt> 
<dd> <pre>  annotations =&gt; {audience =&gt; ['user']}
    </pre> <p>Annotations for the resource link.</p> </dd> 
<dt>description</dt> 
<dd> <pre>  description =&gt; 'A brief description of the resource'
    </pre> <p>Description of the resource.</p> </dd> 
<dt>mime_type</dt> 
<dd> <pre>  mime_type =&gt; 'text/x-perl'
    </pre> <p>Specifies the MIME type of the resource, defaults to &quot;text/plain&quot;.</p> </dd> 
<dt>name</dt> 
<dd> <pre>  name =&gt; 'Resource Name'
    </pre> <p>Name of the resource.</p> </dd>
</dl> <h3>structured_result</h3>
<pre>  my $result = $tool-&gt;structured_result({foo =&gt; 'bar'}, $is_error);
</pre>
<p>Returns a structured result in the format of &quot;output_schema&quot;, optionally marking it as an error.</p> <h3>text_result</h3>
<pre>  my $result = $tool-&gt;text_result('Some text', $is_error);
</pre>
<p>Returns a text result in the expected format, optionally marking it as an error.</p> <h3>validate_input</h3>
<pre>  my $bool = $tool-&gt;validate_input($args);
</pre>
<p>Validates the input arguments against the tool's input schema. Returns true if validation failed.</p> <h2>SEE ALSO</h2>
<p>MCP, &lt;https://mojolicious.org&gt;, &lt;https://modelcontextprotocol.io&gt;.</p>
