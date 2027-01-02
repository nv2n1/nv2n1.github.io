---
title: "MooseX::Declare::Syntax::EmptyBlockIfMissing(3)"
name: "moosex-declare-syntax-emptyblockifmissing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-emptyblockifmissing/"
description: "MooseX::Declare::Syntax::EmptyBlockIfMissing – Handle missing blocks after keywords"
---

<p>MooseX::Declare::Syntax::EmptyBlockIfMissing – Handle missing blocks after keywords</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>The MooseX::Declare::Syntax::NamespaceHandling role will require that the consumer handles the case of non-existent blocks. This role will inject an empty block with only the generated code parts in it.</p> <h2>METHODS</h2> <h3>handle_missing_block</h3>
<pre>  Object-&gt;handle_missing_block (Object $context, Str $body, %args)
</pre>
<p>This will inject the generated code surrounded by &quot;{ ... }&quot; into the code where the keyword was called.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::NamespaceHandling</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
