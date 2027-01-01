---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitComplexMappings(3)"
name: "perl-critic-policy-builtinfunctions-prohibitcomplexmappings"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibitcomplexmappings/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitComplexMappings – Map blocks should have a single statement."
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitComplexMappings – Map blocks should have a single statement.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The map function can be confusing to novices in the best of circumstances. Mappings with multiple statements are even worse. They're also a maintainer's nightmare because any added complexity decreases readability precipitously. Why? Because map is traditionally a one-liner converting one array to another. Trying to cram lots of functionality into a one-liner is a bad idea in general.</p>
<p>The best solutions to a complex mapping are: 1) write a subroutine that performs the manipulation and call that from map; 2) rewrite the map as a for loop.</p> <h2>CAVEATS</h2>
<p>This policy currently misses some compound statements inside of the map. For example, the following code incorrectly does not trigger a violation:</p>

<pre>    map { do { foo(); bar() } } @list
</pre> <h2>CONFIGURATION</h2>
<p>By default this policy flags any mappings with more than one statement. While we do not recommend it, you can increase this limit as follows in a <i>.perlcriticrc</i> file:</p>

<pre>    [BuiltinFunctions::ProhibitComplexMappings]
    max_statements = 2
</pre> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
