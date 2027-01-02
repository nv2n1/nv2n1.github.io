---
title: "Perl::Critic::Policy::Community::LoopOnHash(3)"
name: "perl-critic-policy-community-looponhash"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-looponhash/"
description: "Perl::Critic::Policy::Community::LoopOnHash – Don't loop over hashes"
---

<p>Perl::Critic::Policy::Community::LoopOnHash – Don't loop over hashes</p> <h2>DESCRIPTION</h2>
<p>It's possible to loop over a hash as if it was a list, which results in alternating between the keys and values of the hash. Often, the intent was instead to loop over either the keys or the values of the hash.</p>

<pre> foreach my $foo (%hash) { ... }      # not ok
 action() for %hash;                  # not ok
 foreach my $foo (keys %hash) { ... } # ok
 action() for values %hash;           # ok
</pre>
<p>If you intended to loop over alternating keys and values, you can make this intent clear by first copying them to an array:</p>

<pre> foreach my $key_or_value (@{[%hash]}) { ... }
 foreach my $key_or_value (my @dummy = %hash) { ... }
</pre>
<p>This policy is a subclass of the policy Perl::Critic::Policy::Variables::ProhibitLoopOnHash, and performs the same function but in the &quot;community&quot; theme.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
