---
title: "Perl::Critic::Policy::Community::WhileDiamondDefaultAssignment(3)"
name: "perl-critic-policy-community-whilediamonddefaultassignment"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-whilediamonddefaultassignment/"
description: "Perl::Critic::Policy::Community::WhileDiamondDefaultAssignment – Don't use while with implicit assignment to $_"
---

<p>Perl::Critic::Policy::Community::WhileDiamondDefaultAssignment – Don't use while with implicit assignment to $_</p> <h2>DESCRIPTION</h2>
<p>The diamond operator &quot;&lt;&gt;&quot; (or &quot;&lt;&lt;&gt;&gt;&quot;), and functions readline(), readdir(), and each() are extra magical in a while condition: if it is the only thing in the condition, it will assign its result to $_, but it does not localize $_ to the while loop. (Note, this also applies to a &quot;for (;&lt;&gt;;)&quot; construct.) This can unintentionally confuse outer loops that are already using $_ to iterate. In addition, using $_ at all means that your loop can get confused by other code which does not politely localize its usage of the global variable. To avoid these possibilities, assign the result of the diamond operator or these functions to an explicit lexical variable.</p>

<pre>  while (&lt;$fh&gt;) { ... }                   # not ok
  while (&lt;&lt;&gt;&gt;) { ... }                    # not ok
  ... while &lt;STDIN&gt;;                      # not ok
  for (;&lt;&gt;;) { ... }                      # not ok
  while (readline $fh) { ... }            # not ok
  while (readdir $dh) { ... }             # not ok
  while (my $line = &lt;$fh&gt;) { ... }        # ok
  while (my $line = &lt;&lt;&gt;&gt;) { ... }         # ok
  ... while $line = &lt;STDIN&gt;;              # ok
  for (;my $line = &lt;&gt;;) { ... }           # ok
  while (my $line = readline $fh) { ... } # ok
  while (my $dir = readdir $dh) { ... }   # ok
</pre> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
