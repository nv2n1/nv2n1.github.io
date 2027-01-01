---
title: "Perl::Critic::Policy::ControlStructures::ProhibitUnlessBlocks(3)"
name: "perl-critic-policy-controlstructures-prohibitunlessblocks"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-controlstructures-prohibitunlessblocks/"
description: "Perl::Critic::Policy::ControlStructures::ProhibitUnlessBlocks – Write \"if(! $condition)\" instead of \"unless($condition)\"."
---

<p>Perl::Critic::Policy::ControlStructures::ProhibitUnlessBlocks – Write &quot;if(! $condition)&quot; instead of &quot;unless($condition)&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway discourages using &quot;unless&quot; because it leads to double-negatives that are hard to understand. Instead, reverse the logic and use &quot;if&quot;.</p>

<pre>    unless($condition) { do_something() } #not ok
    unless(! $no_flag) { do_something() } #really bad
    if( ! $condition)  { do_something() } #ok
</pre>
<p>This Policy only covers the block-form of &quot;unless&quot;. For the postfix variety, see &quot;ProhibitPostfixControls&quot;.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::ControlStructures::ProhibitPostfixControls</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
