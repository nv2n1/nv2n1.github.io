---
title: "Perl::Critic::Policy::BuiltinFunctions::RequireSimpleSortBlock(3)"
name: "perl-critic-policy-builtinfunctions-requiresimplesortblock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-requiresimplesortblock/"
description: "Perl::Critic::Policy::BuiltinFunctions::RequireSimpleSortBlock – Sort blocks should have a single statement."
---

<p>Perl::Critic::Policy::BuiltinFunctions::RequireSimpleSortBlock – Sort blocks should have a single statement.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway advises that sort functions should be simple. Any complicated operations on list elements should be computed and cached (perhaps via a Schwartzian Transform) before the sort, rather than computed inside the sort block, because the sort block is called &quot;N log N&quot; times instead of just &quot;N&quot; times.</p>
<p>This policy prohibits the most blatant case of complicated sort blocks: multiple statements. Future policies may wish to examine the sort block in more detail -- looking for subroutine calls or large numbers of operations.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
