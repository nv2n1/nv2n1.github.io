---
title: "MooseX::Declare::Context::Parameterized(3)"
name: "moosex-declare-context-parameterized"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-context-parameterized/"
description: "MooseX::Declare::Context::Parameterized – context for parsing optionally parameterized statements"
---

<p>MooseX::Declare::Context::Parameterized – context for parsing optionally parameterized statements</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This context trait will add optional parameterization functionality to the context.</p> <h2>ATTRIBUTES</h2> <h3>parameter_signature</h3>
<p>This will be set when the &quot;strip_parameter_signature&quot; method is called and it was able to extract a list of parameterisations.</p> <h2>METHODS</h2> <h3>has_parameter_signature</h3>
<p>Predicate method for the &quot;parameter_signature&quot; attribute.</p> <h3>add_parameter</h3>
<p>Allows storing parameters extracted from &quot;parameter_signature&quot; to be used later on.</p> <h3>get_parameters</h3>
<p>Returns all previously added parameters.</p> <h3>strip_parameter_signature</h3>
<pre>  Maybe[Str] Object-&gt;strip_parameter_signature()
</pre>
<p>This method is intended to parse the main namespace of a namespaced keyword. It will use Devel::Declare::Context::Simples &quot;strip_word&quot; method and store the result in the &quot;namespace&quot; attribute if true.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Context</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
