---
title: "Perl::Critic::Policy::Documentation::ProhibitLinkToSelf(3)"
name: "perl-critic-policy-documentation-prohibitlinktoself"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-prohibitlinktoself/"
description: "Perl::Critic::Policy::Documentation::ProhibitLinkToSelf – don't L<> link to own POD"
---

<p>Perl::Critic::Policy::Documentation::ProhibitLinkToSelf – don't L&lt;&gt; link to own POD</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to use &quot;L&lt;&gt;&quot; markup to refer to a POD document itself.</p>

<pre>    =head1 NAME
    My::Package - something
    =head1 DESCRIPTION
    L&lt;My::Package&gt; does blah blah ...     # bad
    =head1 SEE ALSO
    L&lt;My::Package&gt;                        # bad
</pre>
<p>The idea is that it doesn't make sense to link to a document from within itself. If rendered as a clickable link then it may suggest there's somewhere else to go to read about the module when in fact you're already looking at it.</p>
<p>This is only a minor thing though, so this policy is low severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>In ordinary text the suggestion is plain &quot;C&lt;&gt;&quot; or similar for one's own module name,</p>

<pre>    C&lt;My::Package&gt; does something something ...   # ok
</pre>
<p>In a &quot;SEE ALSO&quot; a link to self in very likely a typo, or too much cut and paste, or at least pretty unnecessary since there's no need to &quot;see also&quot; what you've just read.</p>
<p>If linking to a particular section within one's own document then use &quot;L&lt;&gt;&quot; with just the section part. This will probably give better looking output from the formatters too,</p>

<pre>    L&lt;My::Package/SECTION&gt;      # bad
    L&lt;/SECTION&gt;                 # ok
</pre>
<p>For this policy the name of the POD is picked out of the &quot;=head1 NAME&quot; section, so doesn't depend on the filename or directory where &quot;perlcritic&quot; is run. In the current code multiple names can be given in man-page style. Not sure if that's a good idea.</p>

<pre>    =head1 NAME
    My::Package -- blah
    My::Package::Parser -- and its parser
    =head1 DESCRIPTION
</pre>
<p>It's always possible an &quot;L&lt;&gt;&quot; is right and in fact the &quot;NAME&quot; appearing is wrong. A violation on the &quot;L&lt;&gt;&quot; will at least show there's something fishy in the one or the other.</p> <h3>Disabling</h3>
<p>If you don't care about this then you can always disable &quot;ProhibitLinkToSelf&quot; from your <i>.perlcriticrc</i> file in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::ProhibitLinkToSelf]
</pre>
<p>If you like to almost always put &quot;L&lt;&gt;&quot; on module names, including in the module's own POD, then disable this policy. Maybe an option in the future could allow links to self in ordinary text but prohibit in &quot;SEE ALSO&quot;.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::Documentation::RequirePackageMatchesPodName, Perl::Critic::Policy::Documentation::ProhibitAdjacentLinks</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
