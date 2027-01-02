---
title: "MooseX::Declare::Syntax::Extending(3)"
name: "moosex-declare-syntax-extending"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-extending/"
description: "MooseX::Declare::Syntax::Extending – Extending with superclasses"
---

<p>MooseX::Declare::Syntax::Extending – Extending with superclasses</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>Extends a class by a specified &quot;extends&quot; option.</p> <h2>METHODS</h2> <h3>add_extends_option_customizations</h3>
<pre>  Object-&gt;add_extends_option_customizations (
      Object   $ctx,
      Str      $package,
      ArrayRef $superclasses,
      HashRef  $options
  )
</pre>
<p>This will add a code part that will call &quot;extends&quot; with the $superclasses as arguments.</p> <h2>CONSUMES</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Declare::Syntax::OptionHandling</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::Keyword::Class</li> <li>MooseX::Declare::Syntax::OptionHandling</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
