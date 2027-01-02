---
title: "MooseX::Declare::Syntax::InnerSyntaxHandling(3)"
name: "moosex-declare-syntax-innersyntaxhandling"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-innersyntaxhandling/"
description: "MooseX::Declare::Syntax::InnerSyntaxHandling – Keywords inside blocks"
---

<p>MooseX::Declare::Syntax::InnerSyntaxHandling – Keywords inside blocks</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This role allows you to setup keyword handlers that are only available inside blocks or other scoping environments.</p> <h2>METHODS</h2> <h3>default_inner</h3>
<pre>  ArrayRef[Object] Object-&gt;default_inner ()
</pre>
<p>Returns an empty &quot;ArrayRef&quot; by default. If you want to setup additional keywords you will have to &quot;around&quot; this method.</p> <h3>setup_inner_for</h3>
<pre>  Object-&gt;setup_inner_for(ClassName $class, %args)
</pre>
<p>Sets up all handlers in the inner class.</p> <h2>REQUIRED METHODS</h2> <h3>get_identifier</h3>
<pre>  Str get_identifier ()
</pre>
<p>Required to return the name of the identifier of the current handler.</p> <h2>MODIFIED METHODS</h2> <h3>setup_for</h3>
<pre>  Object-&gt;setup_for(ClassName $class, %args)
</pre>
<p>After the keyword is setup inside itself, this will call &quot;setup_inner_for&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::NamespaceHandling</li> <li>MooseX::Declare::Syntax::MooseSetup</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
