---
title: "Perl::Critic::Policy::Miscellanea::TextDomainUnused(3)"
name: "perl-critic-policy-miscellanea-textdomainunused"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-miscellanea-textdomainunused/"
description: "Perl::Critic::Policy::Miscellanea::TextDomainUnused – check for Locale::TextDomain imported but unused"
---

<p>Perl::Critic::Policy::Miscellanea::TextDomainUnused – check for Locale::TextDomain imported but unused</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It reports when you have &quot;Locale::TextDomain&quot; like</p>

<pre>    use Locale::TextDomain ('MyMessageDomain');
</pre>
<p>but then don't use any of its functions or variables</p>

<pre>    __ __x __n __nx __xn
    __p __px __np __npx
    N__ N__n N__p N__np
    %__ $__
</pre>
<p>&quot;Locale::TextDomain&quot; is not needed when not used, but it's also not actively harmful so this policy is only low severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>The check is good if you've got &quot;Locale::TextDomain&quot; as boilerplate code in most of your program, but in some modules it's unused. You can remove it entirely from non-interactive modules, or comment it out from modules which might have messages but don't yet. The best thing picked up is when your boilerplate has got into a programmatic module which shouldn't say anything at the user level.</p>
<p>The saving from removing unused &quot;Locale::TextDomain&quot; is modest, just some imports and a hash entry holding the &quot;textdomain&quot; for the package.</p>
<p>It's easy to imagine a general kind of &quot;module imported but unused&quot; policy check, but in practice its hard for perlcritic to know the automatic imports of every module, and quite a few modules have side-effects, so this TextDomainUnused policy just starts with one case of an unused include.</p> <h3>Interpolated Variables</h3>
<p>The variables &quot;%__&quot; and &quot;$__&quot; are recognised in double-quote interpolated strings just by looking for a &quot;$__&quot; somewhere in the string, eg.</p>

<pre>    print &quot;*** $__{'A Message'} ***\n&quot;;  # ok
</pre>
<p>It's not hard to trick the recognition with escapes, or a hash slice style, but in general taking any &quot;$__&quot; to be a TextDomain use is close enough. (Perhaps in the future PPI will do a full parse of interpolated expressions.)</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Locale::TextDomain, Perl::Critic::Policy::Miscellanea::TextDomainPlaceholders</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
