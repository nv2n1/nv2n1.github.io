---
title: "Mango::BSON::Binary(3)"
name: "mango-bson-binary"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-bson-binary/"
description: "Mango::BSON::Binary – Binary type"
---

<p>Mango::BSON::Binary – Binary type</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::BSON::Binary;
  my $bin = Mango::BSON::Binary-&gt;new(data =&gt; $bytes, type =&gt; 'generic');
  say $bin-&gt;data;</code></pre><h2>DESCRIPTION</h2>
<p>Mango::BSON::Binary is a container for the BSON binary type used by Mango::BSON. For &quot;JSON&quot; implementations like Mojo::JSON, that support the &quot;TO_JSON&quot; method, it will automatically &quot;Base64&quot; encode the binary data.</p> <h2>ATTRIBUTES</h2>
<p>Mango::BSON::Binary implements the following attributes.</p> <h3>data</h3>
<pre>  my $bytes = $bin-&gt;data;
  $bin      = $bin-&gt;data($bytes);
</pre>
<p>Binary data.</p> <h3>type</h3>
<pre>  my $type = $bin-&gt;type;
  $bin     = $bin-&gt;type('generic');
</pre>
<p>Binary subtype.</p> <h2>METHODS</h2>
<p>Mango::BSON::Binary inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>TO_JSON</h3>
<pre>  my $b64 = $bin-&gt;TO_JSON;
</pre>
<p>Base64 encode &quot;data&quot;.</p> <h2>OPERATORS</h2>
<p>Mango::BSON::Binary overloads the following operators.</p> <h3>bool</h3>
<pre>  my $bool = !!$bin;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$bin&quot;;
</pre>
<p>Alias for &quot;data&quot;.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
