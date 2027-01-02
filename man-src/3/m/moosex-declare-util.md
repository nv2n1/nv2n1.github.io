---
title: "MooseX::Declare::Util(3)"
name: "moosex-declare-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-util/"
description: "MooseX::Declare::Util – Common declarative utility functions"
---

<p>MooseX::Declare::Util – Common declarative utility functions</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This exporter collection contains the commonly used functions in MooseX::Declare.</p>
<p>All functions in this package will be exported upon request.</p> <h2>FUNCTIONS</h2> <h3>outer_stack_push</h3>
<pre>  outer_stack_push (Str $file, Str $value)
</pre>
<p>Pushes the $value on the internal stack for the file $file.</p> <h3>outer_stack_pop</h3>
<pre>  outer_stack_pop (Str $file)
</pre>
<p>Removes one item from the internal stack of the file $file.</p> <h3>outer_stack_peek</h3>
<pre>  outer_stack_peek (Str $file)
</pre>
<p>Returns the topmost item in the internal stack for $file without removing it from the stack.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Declare</dd>
</dl> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
