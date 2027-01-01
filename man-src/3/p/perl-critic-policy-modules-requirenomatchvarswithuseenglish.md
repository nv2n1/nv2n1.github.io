---
title: "Perl::Critic::Policy::Modules::RequireNoMatchVarsWithUseEnglish(3)"
name: "perl-critic-policy-modules-requirenomatchvarswithuseenglish"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-requirenomatchvarswithuseenglish/"
description: "Perl::Critic::Policy::Modules::RequireNoMatchVarsWithUseEnglish – \"use English\" must be passed a \"-no_match_vars\" argument."
---

<p>Perl::Critic::Policy::Modules::RequireNoMatchVarsWithUseEnglish – &quot;use English&quot; must be passed a &quot;-no_match_vars&quot; argument.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Due to unfortunate history, if you use the English module but don't pass in a &quot;-no_match_vars&quot; argument, all regular expressions in the entire program, not merely the module in question, suffer a significant performance penalty, even if you only import a subset of the variables.</p>

<pre>    use English;                              # not ok
    use English '-no_match_vars';             # ok
    use English qw&lt; $ERRNO -no_match_vars &gt;;  # ok
    use English qw($OS_ERROR);                # not ok
</pre>
<p>In the last example above, while the match variables aren't loaded into your namespace, they are still created in the &quot;English&quot; namespace and you still pay the cost.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
