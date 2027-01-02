---
title: "Perl::Critic::Policy::Community::DollarAB(3)"
name: "perl-critic-policy-community-dollarab"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-dollarab/"
description: "Perl::Critic::Policy::Community::DollarAB – Don't use $a or $b as variable names outside sort"
---

<p>Perl::Critic::Policy::Community::DollarAB – Don't use $a or $b as variable names outside sort</p> <h2>DESCRIPTION</h2>
<p>The special variables $a and $b are reserved for sort() and similar functions which assign to them to iterate over pairs of values. These are global variables, and declaring them as lexical variables with &quot;my&quot; to use them outside this context can break usage of these functions. Use different names for your variables.</p>

<pre>  my $a = 1;                  # not ok
  my $abc = 1;                # ok
  sort { $a &lt;=&gt; $b } (3,2,1); # ok
</pre> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy can be configured to allow $a and $b in additional functions, by putting an entry in a &quot;.perlcriticrc&quot; file like this:</p>

<pre>  [Community::DollarAB]
  extra_pair_functions = pairfoo pairbar
</pre> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
