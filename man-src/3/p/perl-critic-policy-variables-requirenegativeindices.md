---
title: "Perl::Critic::Policy::Variables::RequireNegativeIndices(3)"
name: "perl-critic-policy-variables-requirenegativeindices"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-requirenegativeindices/"
description: "Perl::Critic::Policy::Variables::RequireNegativeIndices – Negative array index should be used."
---

<p>Perl::Critic::Policy::Variables::RequireNegativeIndices – Negative array index should be used.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Perl treats a negative array subscript as an offset from the end. Given this, the preferred way to get the last element is $x[-1], not $x[$#x] or $x[@x-1], and the preferred way to get the next-to-last is $x[-2], not &quot;$x[$#x-1&quot; or $x[@x-2].</p>
<p>The biggest argument against the non-preferred forms is that <b>their</b> <b>semantics change</b> when the computed index becomes negative. If @x contains at least two elements, $x[$#x-1] and $x[@x-2] are equivalent to $x[-2]. But if it contains a single element, $x[$#x-1] and $x[@x-2] are both equivalent to $x[-1]. Simply put, the preferred form is more likely to do what you actually want.</p>
<p>As Conway points out, the preferred forms also perform better, are more readable, and are easier to maintain.</p>
<p>This policy notices all of the simple forms of the above problem, but does not recognize any of these more complex examples:</p>

<pre>    $some-&gt;[$data_structure]-&gt;[$#{$some-&gt;[$data_structure]} -1];
    my $ref = \@arr; $ref-&gt;[$#arr];
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
