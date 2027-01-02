---
title: "Perl::Critic::Policy::ValuesAndExpressions::NotWithCompare(3)"
name: "perl-critic-policy-valuesandexpressions-notwithcompare"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-notwithcompare/"
description: "Perl::Critic::Policy::ValuesAndExpressions::NotWithCompare – logical not used with compare"
---

<p>Perl::Critic::Policy::ValuesAndExpressions::NotWithCompare – logical not used with compare</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It picks up some cases of logical not &quot;!&quot; used with a comparison, like</p>

<pre>    ! $x =~ /^[123]/  # bad
    ! $x + $y &gt;= $z   # bad
</pre>
<p>In each case precedence means Perl parses this as &quot;(!$x)&quot;, like</p>

<pre>    (! $x) =~ /^[123]/
    (! $x) + $y &gt;= $z
</pre>
<p>rather than a negated comparison. Usually this is a mistake, so this policy is under the &quot;bugs&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>As a special case, &quot;!&quot; on both sides of &quot;==&quot; or &quot;!=&quot; is allowed, since it's quite a good way to compare booleans.</p>

<pre>    !$x == !$y   # ok
    !$x != !$y   # ok
</pre> <h2>LIMITATIONS</h2>
<p>User functions called without parentheses are assumed to be usual varargs style. But a prototype may mean that's not the case, letting a bad &quot;!&quot;-with-compare expression to go undetected.</p>

<pre>    ! userfunc $x == 123   # indeterminate
    # without prototype would be ok:   ! (userfunc ($x==123))
    # with ($) prototype would be bad: (! userfunc($x)) == 123
</pre>
<p>Perl builtins with no args, and constant subs created with &quot;use constant&quot; or &quot;sub FOO () {...}&quot; in the file under test are recognised. Hopefully anything else too weird is rare.</p>

<pre>    ! time == 1   # bad
    use constant FIVE =&gt; 5;
    ! FIVE &lt; 1    # bad
    sub name () { &quot;foo&quot; }
    ! name =~ /bar/    # bad
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
