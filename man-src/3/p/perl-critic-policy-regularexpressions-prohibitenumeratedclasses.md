---
title: "Perl::Critic::Policy::RegularExpressions::ProhibitEnumeratedClasses(3)"
name: "perl-critic-policy-regularexpressions-prohibitenumeratedclasses"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-prohibitenumeratedclasses/"
description: "Perl::Critic::Policy::RegularExpressions::ProhibitEnumeratedClasses – Use named character classes instead of explicit character lists."
---

<p>Perl::Critic::Policy::RegularExpressions::ProhibitEnumeratedClasses – Use named character classes instead of explicit character lists.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>This policy is not for everyone! If you are working in pure ASCII, then disable it now or you may see some false violations.</p>
<p>On the other hand many of us are working in a multilingual world with an extended character set, probably Unicode. In that world, patterns like &quot;m/[A-Z]/&quot; can be a source of bugs when you really meant &quot;m/\p{IsUpper}/&quot;. This policy catches a selection of possible incorrect character class usage.</p>
<p>Specifically, the patterns are:</p>
<p><b>&quot;[\t\r\n\f\ ]&quot;</b><b></b> vs. <b></b><b>&quot;\s&quot;</b><b></b></p>
<p><b>&quot;[\t\r\n\ ]&quot;</b><b></b> vs. <b></b><b>&quot;\s&quot;</b><b></b> (because many people forget &quot;\f&quot;)</p>
<p><b>&quot;[A-Za-z0-9_]&quot;</b><b></b> vs. <b></b><b>&quot;\w&quot;</b><b></b></p>
<p><b>&quot;[A-Za-z]&quot;</b><b></b> vs. <b></b><b>&quot;\p{IsAlphabetic}&quot;</b><b></b></p>
<p><b>&quot;[A-Z]&quot;</b><b></b> vs. <b></b><b>&quot;\p{IsUpper}&quot;</b><b></b></p>
<p><b>&quot;[a-z]&quot;</b><b></b> vs. <b></b><b>&quot;\p{IsLower}&quot;</b><b></b></p>
<p><b>&quot;[0-9]&quot;</b><b></b> vs. <b></b><b>&quot;\d&quot;</b><b></b></p>
<p><b>&quot;[^\w]&quot;</b><b></b> vs. <b></b><b>&quot;\W&quot;</b><b></b></p>
<p><b>&quot;[^\s]&quot;</b><b></b> vs. <b></b><b>&quot;\S&quot;</b><b></b></p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
