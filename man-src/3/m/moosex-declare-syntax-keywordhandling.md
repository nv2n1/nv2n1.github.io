---
title: "MooseX::Declare::Syntax::KeywordHandling(3)"
name: "moosex-declare-syntax-keywordhandling"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-keywordhandling/"
description: "MooseX::Declare::Syntax::KeywordHandling – Basic keyword functionality"
---

<p>MooseX::Declare::Syntax::KeywordHandling – Basic keyword functionality</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This role provides the functionality common for all keyword handlers in MooseX::Declare.</p> <h2>ATTRIBUTES</h2> <h3>identifier</h3>
<p>This is the name of the actual keyword. It is a required string that is in the same format as a usual Perl identifier.</p> <h2>METHODS</h2> <h3>get_identifier</h3>
<pre>  Str Object-&gt;get_identifier ()
</pre>
<p>Returns the name the handler will be setup under.</p> <h3>setup_for</h3>
<pre>  Object-&gt;setup_for (ClassName $class, %args)
</pre>
<p>This will setup the handler in the specified $class. The handler will dispatch to the &quot;parse_declaration&quot; method when the keyword is used.</p>
<p>A normal code reference will also be exported into the calling namespace. It will either be empty or, if a &quot;generate_export&quot; method is provided, the return value of that method.</p> <h3>parse_declaration</h3>
<pre>  Object-&gt;parse_declaration (Str $filename, HashRef $setup_args, @call_args)
</pre>
<p>This simply creates a new context and passes it to the &quot;parse&quot; method.</p> <h2>REQUIRED METHODS</h2> <h3>parse</h3>
<pre>  Object-&gt;parse (Object $context)
</pre>
<p>This method must implement the actual parsing of the keyword syntax.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Context</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
