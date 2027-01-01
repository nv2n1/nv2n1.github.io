---
title: "Perl::Critic::Policy::Variables::ProhibitMatchVars(3)"
name: "perl-critic-policy-variables-prohibitmatchvars"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitmatchvars/"
description: "Perl::Critic::Policy::Variables::ProhibitMatchVars – Avoid \"$`\", \"$&\", \"$'\" and their English equivalents."
---

<p>Perl::Critic::Policy::Variables::ProhibitMatchVars – Avoid &quot;$`&quot;, &quot;$&amp;&quot;, &quot;$'&quot; and their English equivalents.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Using the &quot;match variables&quot; &quot;$`&quot;, $&amp;, and/or &quot;$'&quot; can significantly degrade the performance of a program. This policy forbids using them or their English equivalents. See <b>perldoc</b> <b>English</b> or PBP page 82 for more information.</p>
<p>It used to forbid plain &quot;use English;&quot; because it ends up causing the performance side-effects of the match variables. However, the message emitted for that situation was not at all clear and there is now Perl::Critic::Policy::Modules::RequireNoMatchVarsWithUseEnglish, which addresses this situation directly.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
