---
title: "Perl::Critic::Policy::Community::Each(3)"
name: "perl-critic-policy-community-each"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-each/"
description: "Perl::Critic::Policy::Community::Each – Don't use each to iterate through a hash"
---

<p>Perl::Critic::Policy::Community::Each – Don't use each to iterate through a hash</p> <h2>DESCRIPTION</h2>
<p>The each() function relies on an iterator internal to a hash (or array), which is the same iterator used by keys() and values(). So deleting or adding hash elements during iteration, or just calling keys() or values() on the hash, will cause undefined behavior and the code will likely break. This could occur even by passing the hash to other functions which operate on the hash. Instead, use a &quot;foreach&quot; loop iterating through the keys or values of the hash.</p>

<pre>  while (my ($key, $value) = each %hash) { ... }                # not ok
  foreach my $key (keys %hash) { my $value = $hash{$key}; ... } # ok
  foreach my $i (0..$#array) { my $elem = $array[$i]; ... }     # ok
</pre> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic, &lt;http://blogs.perl.org/users/rurban/2014/04/do-not-use-each.html&gt;</p>
