---
title: "Perl::Critic::Policy::Community::Prototypes(3)"
name: "perl-critic-policy-community-prototypes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-prototypes/"
description: "Perl::Critic::Policy::Community::Prototypes – Don't use function prototypes"
---

<p>Perl::Critic::Policy::Community::Prototypes – Don't use function prototypes</p> <h2>DESCRIPTION</h2>
<p>Function prototypes are primarily a hint to the Perl parser for parsing the function's argument list. They are not a way to validate or count the arguments passed to the function, and will cause confusion if used this way. Often, the prototype can simply be left out, but see &quot;Signatures&quot; in perlsub for a more modern method of declaring arguments.</p>

<pre>  sub foo ($$) { ... } # not ok
  sub foo { ... }      # ok
  use feature 'signatures'; sub foo ($bar, $baz) { ... }      # ok
  use experimental 'signatures'; sub foo ($bar, $baz) { ... } # ok
</pre>
<p>This policy is similar to the core policy Perl::Critic::Policy::Subroutines::ProhibitSubroutinePrototypes, but additionally ignores files using the &quot;signatures&quot; feature (which is also enabled by a &quot;use&quot; declaration of perl version 5.36 or higher), and allows empty prototypes and prototypes containing &quot;&amp;&quot;, as these are often useful for structural behavior.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy can be configured to recognize additional modules as enabling the &quot;signatures&quot; feature, by putting an entry in a &quot;.perlcriticrc&quot; file like this:</p>

<pre>  [Community::Prototypes]
  signature_enablers = MyApp::Base
</pre> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
