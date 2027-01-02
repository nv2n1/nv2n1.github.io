---
title: "MooseX::Declare::Syntax::Keyword::Method(3)"
name: "moosex-declare-syntax-keyword-method"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-keyword-method/"
description: "MooseX::Declare::Syntax::Keyword::Method – Handle method declarations"
---

<p>MooseX::Declare::Syntax::Keyword::Method – Handle method declarations</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This role is an extension of MooseX::Declare::Syntax::MethodDeclaration that allows you to install keywords that declare methods.</p> <h2>METHODS</h2> <h3>register_method_declaration</h3>
<pre>  Object-&gt;register_method_declaration (Object $metaclass, Str $name, Object $method)
</pre>
<p>This method required by the method declaration role will register the finished method object via the &quot;$metaclass-&gt;add_method&quot; method.</p>

<pre>  MethodModifier-&gt;new(
      identifier           =&gt; 'around',
      modifier_type        =&gt; 'around',
      prototype_injections =&gt; {
          declarator =&gt; 'around',
          injections =&gt; [ 'CodeRef $orig' ],
      },
  );
</pre>
<p>This will mean that the signature &quot;(Str $foo)&quot; will become &quot;CodeRef $orig: Object $self, Str $foo&quot; and &quot;()&quot; will become &quot;CodeRef $orig: Object $self&quot;.</p> <h2>CONSUMES</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Declare::Syntax::MethodDeclaration</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::MooseSetup</li> <li>MooseX::Declare::Syntax::MethodDeclaration</li> <li>MooseX::Method::Signatures</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
