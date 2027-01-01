---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitReverseSortBlock(3)"
name: "perl-critic-policy-builtinfunctions-prohibitreversesortblock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibitreversesortblock/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitReverseSortBlock – Forbid $b before $a in sort blocks."
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitReverseSortBlock – Forbid $b before $a in sort blocks.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway says that it is much clearer to use &quot;reverse&quot; than to flip $a and $b around in a &quot;sort&quot; block. He also suggests that, in newer perls, &quot;reverse&quot; is specifically looked for and optimized, and in the case of a simple reversed string &quot;sort&quot;, using &quot;reverse&quot; with a &quot;sort&quot; with no block is faster even in old perls.</p>

<pre>    my @foo = sort { $b cmp $a } @bar;         #not ok
    my @foo = reverse sort @bar;               #ok
    my @foo = sort { $b &lt;=&gt; $a } @bar;         #not ok
    my @foo = reverse sort { $a &lt;=&gt; $b } @bar; #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
