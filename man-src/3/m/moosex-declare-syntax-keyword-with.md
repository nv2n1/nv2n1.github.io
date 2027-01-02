---
title: "MooseX::Declare::Syntax::Keyword::With(3)"
name: "moosex-declare-syntax-keyword-with"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-keyword-with/"
description: "MooseX::Declare::Syntax::Keyword::With – Apply roles within a class- or role-body"
---

<p>MooseX::Declare::Syntax::Keyword::With – Apply roles within a class- or role-body</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>SYNOPSIS</h2>
<pre><code>  use MooseX::Declare;
  class ::Baz {
      with 'Qux';
      ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;with&quot; keyword allows you to apply roles to the local class or role. It differs from the &quot;with&quot;-option of the &quot;class&quot; and &quot;role&quot; keywords in that it applies the roles immediately instead of deferring application until the end of the class- or role-definition.</p>
<p>It also differs slightly from the &quot;with&quot; provided by Moose in that it expands relative role names (&quot;::Foo&quot;) according to the current &quot;namespace&quot;.</p> <h2>METHODS</h2> <h3>parse</h3>
<pre>  Object-&gt;parse(Object $context)
</pre>
<p>Will skip the declarator and make with &quot;with&quot; invocation apply the set of specified roles after possible &quot;namespace&quot;-expanding has been done.</p> <h2>CONSUMES</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Declare::Syntax::KeywordHandling</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::Keyword::Namespace</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
