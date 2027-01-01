---
title: "Perl::Critic::Policy::Miscellanea::ProhibitUnrestrictedNoCritic(3)"
name: "perl-critic-policy-miscellanea-prohibitunrestrictednocritic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-miscellanea-prohibitunrestrictednocritic/"
description: "Perl::Critic::Policy::Miscellanea::ProhibitUnrestrictedNoCritic – Forbid a bare \"## no critic\""
---

<p>Perl::Critic::Policy::Miscellanea::ProhibitUnrestrictedNoCritic – Forbid a bare &quot;## no critic&quot;</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>A bare &quot;## no critic&quot; annotation will disable <b>all</b> the active Policies. This creates holes for other, unintended violations to appear in your code. It is better to disable <b>only</b> the particular Policies that you need to get around. By putting Policy names in a comma-separated list after the &quot;## no critic&quot; annotation, then it will only disable the named Policies. Policy names are matched as regular expressions, so you can use shortened Policy names, or patterns that match several Policies. This Policy generates a violation any time that an unrestricted &quot;## no critic&quot; annotation appears.</p>

<pre>    ## no critic                     # not ok
    ## no critic ''                  # not ok
    ## no critic ()                  # not ok
    ## no critic qw()                # not ok
    ## no critic   (Policy1, Policy2)  # ok
    ## no critic   (Policy1 Policy2)   # ok (can use spaces to separate)
    ## no critic qw(Policy1 Policy2)   # ok (the preferred style)
</pre> <h2>NOTE</h2>
<p>Unfortunately, Perl::Critic is very sloppy about parsing the Policy names that appear after a &quot;##no critic&quot; annotation. For example, you might be using one of these broken syntaxes...</p>

<pre>    ## no critic Policy1 Policy2
    ## no critic 'Policy1, Policy2'
    ## no critic &quot;Policy1, Policy2&quot;
    ## no critic &quot;Policy1&quot;, &quot;Policy2&quot;
</pre>
<p>In all of these cases, Perl::Critic will silently disable <b>all</b> Policies, rather than just the ones you requested. But if you use the &quot;ProhibitUnrestrictedNoCritic&quot; Policy, all of these will generate violations. That way, you can track them down and correct them to use the correct syntax, as shown above in the &quot;DESCRIPTION&quot;. If you've been using the syntax that is shown throughout the Perl::Critic documentation for the last few years, then you should be fine.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
