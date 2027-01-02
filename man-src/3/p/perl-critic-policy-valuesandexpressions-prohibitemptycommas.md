---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitEmptyCommas(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitemptycommas"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitemptycommas/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitEmptyCommas – disallow empty consecutive commas"
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitEmptyCommas – disallow empty consecutive commas</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It prohibits empty comma operators &quot;,&quot; or &quot;=&gt;&quot; meaning either consecutive commas or a comma at the start of a list or expression.</p>

<pre>    print 'foo',,'bar';      # bad
    @a = (,1,2);             # bad
    foo (x, =&gt; 123);         # bad
    a =&gt;=&gt; 456;              # bad
    for (; $i++&lt;10; $i++,,)  # bad
    func (,)                 # bad
</pre>
<p>Extra commas like this are harmless and simply collapse out when the program runs (see &quot;List value constructors&quot; in perldata), so this policy is only under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic). Usually this sort of thing is just a stray, or leftover from cut and paste, or perhaps some over-enthusiastic column layout. Occasionally it can be something more dubious,</p>

<pre>    # did you mean 1..6 range operator?
    @a = (1,,6);        # bad
    # this is two args, did you want three?
    foo (1, , 2);       # bad
    # this is three args, probably you forgot a value
    bar (abc =&gt; ,       # bad
         def =&gt; 20);
</pre>
<p>A comma at the end of a list or call is allowed. That's quite usual and can be a good thing when cutting and pasting lines (see &quot;RequireTrailingCommas&quot; to mandate them!).</p>

<pre>    @b = (&quot;foo&quot;,
          &quot;bar&quot;,  # ok
         );
</pre>
<p>If you use multiple commas in some systematic way for code layout you can always disable &quot;ProhibitEmptyCommas&quot; from your <i>.perlcriticrc</i> file in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-ValuesAndExpressions::ProhibitEmptyCommas]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::CodeLayout::RequireTrailingCommas, Perl::Critic::Policy::ValuesAndExpressions::ProhibitCommaSeparatedStatements, Perl::Critic::Policy::Tics::ProhibitManyArrows</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
