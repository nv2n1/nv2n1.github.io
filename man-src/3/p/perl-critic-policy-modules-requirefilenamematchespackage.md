---
title: "Perl::Critic::Policy::Modules::RequireFilenameMatchesPackage(3)"
name: "perl-critic-policy-modules-requirefilenamematchespackage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-requirefilenamematchespackage/"
description: "Perl::Critic::Policy::Modules::RequireFilenameMatchesPackage – Package declaration must match filename."
---

<p>Perl::Critic::Policy::Modules::RequireFilenameMatchesPackage – Package declaration must match filename.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The package declaration should always match the name of the file that contains it. For example, &quot;package Foo::Bar;&quot; should be in a file called &quot;Bar.pm&quot;. This makes it easier for developers to figure out which file a symbol comes from when they see it in your code. For instance, when you see &quot;Foo::Bar-&gt;new()&quot;, you should be able to find the class definition for a &quot;Foo::Bar&quot; in a file called <i>Bar.pm</i></p>
<p>Therefore, this Policy requires the last component of the first package name declared in the file to match the physical filename. Or if &quot;#line&quot; directives are used, then it must match the logical filename defined by the prevailing &quot;#line&quot; directive at the point of the package declaration. Here are some examples:</p>

<pre>  # Any of the following in file &quot;Foo/Bar/Baz.pm&quot;:
  package Foo::Bar::Baz;     # ok
  package Baz;               # ok
  package Nuts;              # not ok (doesn't match physical filename)
  # using #line directives in file &quot;Foo/Bar/Baz.pm&quot;:
  #line 1 Nuts.pm
  package Nuts;             # ok
  package Baz;              # not ok (contradicts #line directive)
</pre>
<p>If the file is not deemed to be a module, then this Policy does not apply. Also, if the first package namespace found in the file is &quot;main&quot; then this Policy does not apply.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
