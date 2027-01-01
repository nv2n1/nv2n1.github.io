---
title: "Perl::Critic::Policy::Miscellanea::ProhibitUselessNoCritic(3)"
name: "perl-critic-policy-miscellanea-prohibituselessnocritic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-miscellanea-prohibituselessnocritic/"
description: "Perl::Critic::Policy::Miscellanea::ProhibitUselessNoCritic – Remove ineffective \"## no critic\" annotations."
---

<p>Perl::Critic::Policy::Miscellanea::ProhibitUselessNoCritic – Remove ineffective &quot;## no critic&quot; annotations.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Sometimes, you may need to use a &quot;## no critic&quot; annotation to work around a false-positive bug in Perl::Critic. But eventually, that bug might get fixed, leaving your code with extra &quot;## no critic&quot; annotations lying about. Or you may use them to locally disable a Policy, but then later decide to permanently remove that Policy entirely from your profile, making some of those &quot;## no critic&quot; annotations pointless. Or, you may accidentally disable too many Policies at once, creating an opportunity for new violations to slip in unnoticed.</p>
<p>This Policy will emit violations if you have a &quot;## no critic&quot; annotation in your source code that does not actually suppress any violations given your current profile. To resolve this, you should either remove the annotation entirely, or adjust the Policy name patterns in the annotation to match only the Policies that are actually being violated in your code.</p> <h2>EXAMPLE</h2>
<p>For example, let's say I have a regex, but I don't want to use the &quot;/x&quot; flag, which violates the &quot;RegularExpressions::RequireExtendedFormatting&quot; policy. In the following code, the &quot;## no critic&quot; annotation will suppress violations of that Policy and ALL Policies that match &quot;m/RegularExpressions/imx&quot;</p>

<pre>  my $re = qr/foo bar baz/ms;  ## no critic (RegularExpressions)
</pre>
<p>However, this creates a potential loop-hole for someone to introduce additional violations in the future, without explicitly acknowledging them. This Policy is designed to catch these situations by warning you that you've disabled more Policies than the situation really requires. The above code should be remedied like this:</p>

<pre>  my $re = qr/foo bar baz/ms;  ## no critic (RequireExtendedFormatting)
</pre>
<p>Notice how the &quot;RequireExtendedFormatting&quot; pattern more precisely matches the name of the Policy that I'm trying to suppress.</p> <h2>NOTE</h2>
<p>Changing your <i>.perlcriticrc</i> file and disabling policies globally or running at a higher (i.e. less restrictive) severity level may cause this Policy to emit additional violations. So you might want to defer using this Policy until you have a fairly stable profile.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>ACKNOWLEDGMENT</h2>
<p>This Policy was inspired by Adam Kennedy's article at &lt;http://use.perl.org/article.pl?sid=08/09/24/1957256&gt;.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2021 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
