---
title: "Perl::Critic::Policy::Documentation::ProhibitAdjacentLinks(3)"
name: "perl-critic-policy-documentation-prohibitadjacentlinks"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-prohibitadjacentlinks/"
description: "Perl::Critic::Policy::Documentation::ProhibitAdjacentLinks – consecutive L<> links"
---

<p>Perl::Critic::Policy::Documentation::ProhibitAdjacentLinks – consecutive L&lt;&gt; links</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to have two adjacent L&lt;&gt; sequences in a paragraph. For example,</p>

<pre>    =head1 SEE ALSO
    L&lt;Foo&gt;               # bad
    L&lt;Bar&gt;
</pre>
<p>The idea is adjacent L&lt;&gt; like this is probably a missing comma or missing text. It's easy to make this mistake in a &quot;SEE ALSO&quot; list.</p>
<p>This is normally only very minor and on that basis this policy is lowest severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p> <h3>Exceptions</h3>
<p>An exception is made for two links to the same page where one (or both) have display text,</p>

<pre>    See L&lt;My::Package&gt; L&lt;new()|My::Package/Contructors&gt; for more.
</pre>
<p>This hyperlinks both the package name and a function etc within it. Perhaps exactly when to allow or disallow this might be loosened or tightened in the future. Adjacent linking is fairly unusual though, and too much linking is often not a good thing since the meaning ought to be made clear in plain text too.</p> <h3>Disabling</h3>
<p>If you don't care about this sort of thing at all you can disable &quot;ProhibitAdjacentLinks&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::ProhibitAdjacentLinks]
</pre> <h2>BUGS</h2>
<p>The column position of the offending adjacency is not included in the violation reported. You may need to look carefully at the line to see the problem, and at the following line if the adjacent link is on the next line.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic::Policy::Documentation::ProhibitDuplicateSeeAlso, Perl::Critic::Policy::Documentation::ProhibitLinkToSelf, Perl::Critic::Policy::Documentation::RequirePodLinksIncludeText, Perl::Critic::Policy::Documentation::RequireLinkedURLs</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
