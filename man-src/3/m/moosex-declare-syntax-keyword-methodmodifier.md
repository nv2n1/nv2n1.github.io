---
title: "MooseX::Declare::Syntax::Keyword::MethodModifier(3)"
name: "moosex-declare-syntax-keyword-methodmodifier"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-keyword-methodmodifier/"
description: "MooseX::Declare::Syntax::Keyword::MethodModifier – Handle method modifier declarations"
---

<p>MooseX::Declare::Syntax::Keyword::MethodModifier – Handle method modifier declarations</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>Allows the implementation of method modification handlers like &quot;around&quot; and &quot;before&quot;.</p> <h2>ATTRIBUTES</h2> <h3>modifier_type</h3>
<p>A required string that is one of:</p>
<ul> <li>around</li> <li>after</li> <li>before</li> <li>override</li> <li>augment</li>
</ul> <h2>METHODS</h2> <h3>register_method_declaration</h3>
<pre>  Object-&gt;register_method_declaration (Object $metaclass, Str $name, Object $method)
</pre>
<p>This will add the method modifier to the $metaclass via Moose::Utils &quot;add_method_modifier&quot;, whose return value will also be returned from this method.</p> <h2>CONSUMES</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Declare::Syntax::MethodDeclaration</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::MooseSetup</li> <li>MooseX::Declare::Syntax::MethodDeclaration</li> <li>MooseX::Method::Signatures</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
