---
title: "Perl::Critic::Policy::Documentation::ProhibitBadAproposMarkup(3)"
name: "perl-critic-policy-documentation-prohibitbadaproposmarkup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-prohibitbadaproposmarkup/"
description: "Perl::Critic::Policy::Documentation::ProhibitBadAproposMarkup – don't use C<> markup in a NAME section"
---

<p>Perl::Critic::Policy::Documentation::ProhibitBadAproposMarkup – don't use C&lt;&gt; markup in a NAME section</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to write C&lt;&gt; markup in the NAME section of the POD because it comes out badly in the man-db &quot;apropos&quot; database. For example,</p>

<pre>    =head1 NAME
    foo - like the C&lt;bar&gt; program     # bad
</pre>
<p>&quot;pod2man&quot; formats &quot;C&lt;&gt;&quot; using nroff macros which &quot;man-db&quot;'s &quot;lexgrog&quot; program doesn't expand, resulting in unattractive description lines from &quot;apropos&quot; like</p>

<pre>    foo - like the *(C`bar*(C' program
</pre>
<p>Man's actual formatted output is fine, and the desired text is in there, just surrounded by &quot;*(C&quot; bits. On that basis this policy is low severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>The NAME section is everything from &quot;=head1 NAME&quot; to the next &quot;=head1&quot;. Other markup like &quot;B&lt;&gt;&quot;, &quot;I&lt;&gt;&quot; and &quot;F&lt;&gt;&quot; is allowed because &quot;pod2man&quot; uses builtin &quot;\fB&quot; etc directives for them, which &quot;lexgrog&quot; recognises.</p>
<p>&quot;=begin :man&quot; and &quot;=begin :roff&quot; blocks are checked since &quot;Pod::Man&quot; processes those. Other &quot;=begin&quot; blocks are ignored as they won't appear in the roff output.</p> <h3>Disabling</h3>
<p>If want markup in the NAME line, perhaps if printed output is more important than &quot;apropos&quot;, then you can always disable from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::ProhibitBadAproposMarkup]
</pre>
<p>Or in an individual file with the usual &quot;## no critic&quot;</p>

<pre>    ## no critic (ProhibitBadAproposMarkup)
</pre>
<p>though if the NAME part is after an &quot;__END__&quot; token then &quot;Perl::Critic&quot; 1.112 or higher is required (and the annotation must be before the &quot;__END__&quot;).</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::Documentation::RequirePackageMatchesPodName, Perl::Critic::Policy::Documentation::RequirePodSections, Perl::Critic::Policy::Documentation::ProhibitVerbatimMarkup</p>
<p><b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/1-apropos/">apropos</a></b>(1), <b><a href="/docs/linux/man/1-lexgrog/">lexgrog</a></b>(1)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
