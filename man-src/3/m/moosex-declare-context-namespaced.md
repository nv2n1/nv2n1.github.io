---
title: "MooseX::Declare::Context::Namespaced(3)"
name: "moosex-declare-context-namespaced"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-context-namespaced/"
description: "MooseX::Declare::Context::Namespaced – Namespaced context"
---

<p>MooseX::Declare::Context::Namespaced – Namespaced context</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This context trait will add namespace functionality to the context.</p> <h2>ATTRIBUTES</h2> <h3>namespace</h3>
<p>This will be set when the &quot;strip_namespace&quot; method is called and the namespace wasn't anonymous. It will contain the specified namespace, not the fully qualified one.</p> <h2>METHODS</h2> <h3>strip_namespace</h3>
<pre>  Maybe[Str] Object-&gt;strip_namespace()
</pre>
<p>This method is intended to parse the main namespace of a namespaced keyword. It will use Devel::Declare::Context::Simples &quot;strip_word&quot; method and store the result in the &quot;namespace&quot; attribute if true.</p> <h3>qualify_namespace</h3>
<pre>  Str Object-&gt;qualify_namespace(Str $namespace)
</pre>
<p>If the $namespace passed it begins with a &quot;::&quot;, it will be prefixed with the outer namespace in the file. If there is no outer namespace, an error will be thrown.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Context</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
