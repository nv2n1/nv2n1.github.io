---
title: "MooseX::Declare::Syntax::Keyword::Clean(3)"
name: "moosex-declare-syntax-keyword-clean"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-keyword-clean/"
description: "MooseX::Declare::Syntax::Keyword::Clean – Explicit namespace cleanups"
---

<p>MooseX::Declare::Syntax::Keyword::Clean – Explicit namespace cleanups</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This keyword will inject a call to namespace::clean into its current position.</p> <h2>METHODS</h2> <h3>parse</h3>
<pre>  Object-&gt;parse(Object $context)
</pre>
<p>This will inject a call to namespace::clean &quot;-except =&gt; 'meta'&quot; into the code at the position of the keyword.</p> <h2>CONSUMES</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Declare::Syntax::KeywordHandling</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::KeywordHandling</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
