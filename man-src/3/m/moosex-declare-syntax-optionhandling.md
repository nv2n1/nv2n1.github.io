---
title: "MooseX::Declare::Syntax::OptionHandling(3)"
name: "moosex-declare-syntax-optionhandling"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-optionhandling/"
description: "MooseX::Declare::Syntax::OptionHandling – Option parser dispatching"
---

<p>MooseX::Declare::Syntax::OptionHandling – Option parser dispatching</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This role will call a &quot;add_foo_option_customization&quot; for every &quot;foo&quot; option that is discovered.</p> <h2>METHODS</h2> <h3>ignored_options</h3>
<pre>  List[Str] Object-&gt;ignored_options ()
</pre>
<p>This method returns a list of option names that won't be dispatched. By default this only contains the &quot;is&quot; option.</p> <h2>REQUIRED METHODS</h2> <h3>get_identifier</h3>
<pre>  Str Object-&gt;get_identifier ()
</pre>
<p>This must return the name of the current keyword's identifier.</p> <h2>MODIFIED METHODS</h2> <h3>add_optional_customizations</h3>
<pre>  Object-&gt;add_optional_customizations (Object $context, Str $package, HashRef $options)
</pre>
<p>This will dispatch to the respective &quot;add_*_option_customization&quot; method for option handling unless the option is listed in the &quot;ignored_options&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::NamespaceHandling</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
