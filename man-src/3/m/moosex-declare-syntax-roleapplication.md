---
title: "MooseX::Declare::Syntax::RoleApplication(3)"
name: "moosex-declare-syntax-roleapplication"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-roleapplication/"
description: "MooseX::Declare::Syntax::RoleApplication – Handle user specified roles"
---

<p>MooseX::Declare::Syntax::RoleApplication – Handle user specified roles</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This role extends MooseX::Declare::Syntax::OptionHandling and provides a &quot;with|/add_with_option_customizations&quot; option.</p> <h2>METHODS</h2> <h3>add_with_option_customizations</h3>
<pre>  Object-&gt;add_with_option_customizations (
      Object   $context,
      Str      $package,
      ArrayRef $roles,
      HashRef  $options
  )
</pre>
<p>This will add a call to &quot;with&quot; in the scope code.</p> <h2>CONSUMES</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Declare::Syntax::OptionHandling</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::OptionHandling</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
