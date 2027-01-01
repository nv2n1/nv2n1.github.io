---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitSleepViaSelect(3)"
name: "perl-critic-policy-builtinfunctions-prohibitsleepviaselect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibitsleepviaselect/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitSleepViaSelect – Use Time::HiRes instead of something like \"select(undef, undef, undef, .05)\"."
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitSleepViaSelect – Use Time::HiRes instead of something like &quot;select(undef, undef, undef, .05)&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway discourages the use of select() for performing non-integer sleeps. Although documented in perlfunc, it's something that generally requires the reader to read &quot;perldoc -f select&quot; to figure out what it should be doing. Instead, Conway recommends that you use the &quot;Time::HiRes&quot; module when you want to sleep.</p>

<pre>    select undef, undef, undef, 0.25;         # not ok
    use Time::HiRes;
    sleep( 0.25 );                            # ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Time::HiRes.</p> <h2>AUTHOR</h2>
<p>Graham TerMarsch &lt;graham@howlingfrog.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Graham TerMarsch. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
