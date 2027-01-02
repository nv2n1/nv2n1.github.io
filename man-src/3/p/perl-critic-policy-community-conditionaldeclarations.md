---
title: "Perl::Critic::Policy::Community::ConditionalDeclarations(3)"
name: "perl-critic-policy-community-conditionaldeclarations"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-conditionaldeclarations/"
description: "Perl::Critic::Policy::Community::ConditionalDeclarations – Don't declare variables conditionally"
---

<p>Perl::Critic::Policy::Community::ConditionalDeclarations – Don't declare variables conditionally</p> <h2>DESCRIPTION</h2>
<p>It is possible to add a postfix condition to a variable declaration, like &quot;my $foo = $bar if $baz&quot;. However, it is unclear (and undefined) if the variable will be declared when the condition is not met. Instead, declare the variable and then assign to it conditionally, or use the ternary operator to assign a value conditionally.</p>

<pre>  my $foo = $bar if $baz;           # not ok
  my ($foo, $bar) = @_ unless $baz; # not ok
  our $bar = $_ for 0..10;          # not ok
  my $foo; $foo = $bar if $baz;     # ok
  my $foo = $baz ? $bar : undef;    # ok
</pre>
<p>This policy is a subclass of the core policy Perl::Critic::Policy::Variables::ProhibitConditionalDeclarations, and performs the same function but in the &quot;community&quot; theme.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
