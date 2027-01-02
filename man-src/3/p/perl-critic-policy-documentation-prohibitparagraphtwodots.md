---
title: "Perl::Critic::Policy::Documentation::ProhibitParagraphTwoDots(3)"
name: "perl-critic-policy-documentation-prohibitparagraphtwodots"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-prohibitparagraphtwodots/"
description: "Perl::Critic::Policy::Documentation::ProhibitParagraphTwoDots – don't end a paragraph with two dots"
---

<p>Perl::Critic::Policy::Documentation::ProhibitParagraphTwoDots – don't end a paragraph with two dots</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to end a POD paragraph with two dots,</p>

<pre>    Some thing..                    # bad
</pre>
<p>This is a surprisingly easy typo, but of course is entirely cosmetic and on that basis this policy is lowest severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>Three or more dots as an ellipsis is fine,</p>

<pre>    And some more of this ...       # ok
</pre>
<p>and anything within a paragraph is fine,</p>

<pre>    Numbers 1 .. 10 are handled.    # ok
</pre>
<p>Only text paragraphs are checked. Verbatim paragraphs can end with anything at all</p>

<pre>    This is an example,
        example_code (1 ..          # ok
</pre>
<p>There might be other dubious paragraph endings this policy could pick up, but things like &quot;;.&quot; or &quot;:.&quot; can arise from code or smiley faces, so at the moment only two dots are bad.</p> <h3>Disabling</h3>
<p>If you don't care about this you can disable &quot;ProhibitParagraphTwoDots&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::ProhibitParagraphTwoDots]
</pre>
<p>A &quot;## no critic&quot; directive works in new enough &quot;Perl::Critic&quot;, but if you have an &quot;__END__&quot; token then any &quot;no critic&quot; generally must be before that.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::Documentation::ProhibitParagraphEndComma</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
