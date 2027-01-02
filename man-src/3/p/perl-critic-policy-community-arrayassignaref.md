---
title: "Perl::Critic::Policy::Community::ArrayAssignAref(3)"
name: "perl-critic-policy-community-arrayassignaref"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-arrayassignaref/"
description: "Perl::Critic::Policy::Community::ArrayAssignAref – Don't assign an anonymous arrayref to an array"
---

<p>Perl::Critic::Policy::Community::ArrayAssignAref – Don't assign an anonymous arrayref to an array</p> <h2>DESCRIPTION</h2>
<p>A common mistake is to assign values to an array but use arrayref brackets &quot;[]&quot; rather than parentheses &quot;()&quot;. This results in the array containing one element, an arrayref, which is usually unintended. If intended, the arrayref brackets can be wrapped in parentheses for clarity.</p>

<pre> @array = [];          # not ok
 @array = [1, 2, 3];   # not ok
 @array = ([1, 2, 3]); # ok
</pre>
<p>This policy is a subclass of Perl::Critic::Policy::Plicease::ProhibitArrayAssignAref, which is a fork of the Perl::Critic::Pulp policy Perl::Critic::Policy::ValuesAndExpressions::ProhibitArrayAssignAref, and performs the same function but in the &quot;community&quot; theme.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic, Perl::Critic::Pulp</p>
