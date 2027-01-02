---
title: "Mango::BSON::Code(3)"
name: "mango-bson-code"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-bson-code/"
description: "Mango::BSON::Code – Code type"
---

<p>Mango::BSON::Code – Code type</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::BSON::Code;
  my $code = Mango::BSON::Code-&gt;new(code =&gt; 'function () {}');</code></pre><h2>DESCRIPTION</h2>
<p>Mango::BSON::Code is a container for the BSON code type used by Mango::BSON.</p> <h2>ATTRIBUTES</h2>
<p>Mango::BSON::Code implements the following attributes.</p> <h3>code</h3>
<pre>  my $js = $code-&gt;code;
  $code  = $code-&gt;code('function () {}');
</pre>
<p>JavaScript code.</p> <h3>scope</h3>
<pre>  my $scode = $code-&gt;scope;
  $code     = $code-&gt;scope({foo =&gt; 'bar'});
</pre>
<p>Scope.</p> <h2>METHODS</h2>
<p>Mango::BSON::Code inherits all methods from Mojo::Base.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
