---
title: "MooseX::Declare::Syntax::Keyword::Namespace(3)"
name: "moosex-declare-syntax-keyword-namespace"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-keyword-namespace/"
description: "MooseX::Declare::Syntax::Keyword::Namespace – Declare outer namespace"
---

<p>MooseX::Declare::Syntax::Keyword::Namespace – Declare outer namespace</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>SYNOPSIS</h2>
<pre><code>  use MooseX::Declare;
  namespace Foo::Bar;
  class ::Baz extends ::Qux with ::Fnording {
      ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;namespace&quot; keyword allows you to declare an outer namespace under which other namespaced constructs can be nested. The &quot;SYNOPSIS&quot; is effectively the same as</p>

<pre>  use MooseX::Declare;
  class Foo::Bar::Baz extends Foo::Bar::Qux with Foo::Bar::Fnording {
      ...
  }
</pre> <h2>METHODS</h2> <h3>parse</h3>
<pre>  Object-&gt;parse(Object $context)
</pre>
<p>Will skip the declarator, parse the namespace and push the namespace in the file package stack.</p> <h2>CONSUMES</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Declare::Syntax::KeywordHandling</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Declare</dd>
</dl> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
