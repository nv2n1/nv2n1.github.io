---
title: "MooseX::Declare::Syntax::MooseSetup(3)"
name: "moosex-declare-syntax-moosesetup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-moosesetup/"
description: "MooseX::Declare::Syntax::MooseSetup – Common Moose namespaces declarations"
---

<p>MooseX::Declare::Syntax::MooseSetup – Common Moose namespaces declarations</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This role is basically an extension to NamespaceHandling. It adds all the common parts for Moose namespace definitions. Examples of this role can be found in the class and role keywords.</p> <h2>METHODS</h2> <h3>auto_make_immutable</h3>
<pre>  Bool Object-&gt;auto_make_immutable ()
</pre>
<p>Since Moose::Roles can't be made immutable (this is not a bug or a missing feature, it would make no sense), this always returns false.</p> <h3>imported_moose_symbols</h3>
<pre>  List Object-&gt;imported_moose_symbols ()
</pre>
<p>This will return &quot;confess&quot; and &quot;blessed&quot; by default to provide as additional imports to the namespace.</p> <h3>import_symbols_from</h3>
<pre>  Str Object-&gt;import_symbols_from ()
</pre>
<p>The namespace from which the additional imports will be imported. This will return &quot;Moose&quot; by default.</p> <h2>CONSUMES</h2>
<ul> <li>MooseX::Declare::Syntax::NamespaceHandling</li> <li>MooseX::Declare::Syntax::EmptyBlockIfMissing</li>
</ul> <h2>MODIFIED METHODS</h2> <h3>default_inner</h3>
<pre>  ArrayRef default_inner ()
</pre>
<p>This will provide the following default inner-handlers to the namespace:</p>
<ul> <li>method <p>A simple Method handler.</p> </li> <li>around <p>This is a MethodModifier handler that will start the signature of the generated method with &quot;$orig: $self&quot; to provide the original method in $orig.</p> </li> <li>after</li> <li>before</li> <li>override</li> <li>augment <p>These four handlers are MethodModifier instances.</p> </li> <li>clean <p>This is an instance of the Clean keyword handler.</p> </li>
</ul>
<p>The original method will never be called and all arguments are ignored at the moment.</p> <h3>setup_inner_for</h3>
<pre>  Object-&gt;setup_inner_for (ClassName $class)
</pre>
<p>This will install a &quot;with&quot; function that will push its arguments onto a global storage array holding the roles of the current namespace.</p> <h3>add_namespace_customizations</h3>
<pre>  Object-&gt;add_namespace_customizations (Object $context, Str $package, HashRef $options)
</pre>
<p>After all other customizations, this will first add code to import the &quot;imported_moose_symbols&quot; from the package returned in &quot;import_symbols_from&quot; to the preamble.</p>
<p>Then it will add a code part that will immutabilize the class to the cleanup code if the &quot;auto_make_immutable&quot; method returned a true value and &quot;$options-&gt;{is}{mutable}&quot; does not exist.</p> <h3>handle_post_parsing</h3>
<pre>  CodeRef Object-&gt;handle_post_parsing (Object $context, Str $package, Str|Object $name)
</pre>
<p>Generates a callback that sets up the roles in the global role storage for the current namespace. The $name parameter will be the specified name (in contrast to $package which will always be the fully qualified name) or the anonymous metaclass instance if none was specified.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>Moose</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
