---
title: "Perl::Critic::Policy::Documentation::ProhibitDuplicateSeeAlso(3)"
name: "perl-critic-policy-documentation-prohibitduplicateseealso"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-prohibitduplicateseealso/"
description: "Perl::Critic::Policy::Documentation::ProhibitDuplicateSeeAlso – don't duplicate L<> links in SEE ALSO"
---

<p>Perl::Critic::Policy::Documentation::ProhibitDuplicateSeeAlso – don't duplicate L&lt;&gt; links in SEE ALSO</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to duplicate &quot;L&lt;Foo&gt;&quot; links in a SEE ALSO section.</p>

<pre>    =head1 SEE ALSO
    L&lt;Foo::Bar&gt;
    L&lt;Foo::Bar&gt;    # bad
</pre>
<p>The idea is that for readability a given cross-reference should be linked just once and a duplicate is likely a leftover from too much cut-and-paste etc. This is minor matter so this policy is low severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>A module can appear more than once in a SEE ALSO, but only &quot;L&lt;&gt;&quot; linked once. Anything else should be &quot;C&lt;&gt;&quot; markup or plain text.</p>

<pre>    L&lt;Foo::One&gt;, L&lt;Foo::Two&gt;
    (C&lt;Foo::Two&gt; runs faster)     # ok
</pre>
<p>Links to different parts of a target POD are allowed,</p>

<pre>    L&lt;perlfunc/alarm&gt;,
    L&lt;perlfunc/kill&gt;     # ok
</pre> <h3>Disabling</h3>
<p>If you don't care about this then you can always disable &quot;ProhibitDuplicateSeeAlso&quot; from your <i>.perlcriticrc</i> file in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::ProhibitDuplicateSeeAlso]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::Documentation::ProhibitAdjacentLinks, Perl::Critic::Policy::Documentation::ProhibitLinkToSelf</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
