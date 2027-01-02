---
title: "MooseX::Declare::Syntax::MethodDeclaration(3)"
name: "moosex-declare-syntax-methoddeclaration"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-methoddeclaration/"
description: "MooseX::Declare::Syntax::MethodDeclaration – Handles method declarations"
---

<p>MooseX::Declare::Syntax::MethodDeclaration – Handles method declarations</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>A role for keyword handlers that gives a framework to add or modify methods or things that look like methods.</p> <h2>ATTRIBUTES</h2> <h3>prototype_injections</h3>
<p>An optional structure describing additional things to be added to a methods signature. A popular example is found in the &quot;around&quot; method modifier handler:</p> <h2>METHODS</h2> <h3>parse</h3>
<pre>  Object-&gt;parse (Object $ctx);
</pre>
<p>Reads a name and a prototype and builds the method meta object then registers it into the current class using MooseX::Method::Signatures and a &quot;custom_method_application&quot;, that calls &quot;register_method_declaration&quot;.</p> <h2>CONSUMES</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Declare::Syntax::KeywordHandling</dd>
</dl> <h2>REQUIRED METHODS</h2> <h3>register_method_declaration</h3>
<pre>  Object-&gt;register_method_declaration (Object $metaclass, Str $name, Object $method)
</pre>
<p>This method will be called with the target metaclass and the final built method meta object and its name. The value it returns will be the value returned where the method was declared.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::NamespaceHandling</li> <li>MooseX::Declare::Syntax::MooseSetup</li> <li>MooseX::Method::Signatures</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
