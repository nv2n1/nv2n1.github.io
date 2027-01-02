---
title: "Perl::Critic::Policy::Documentation::ProhibitParagraphEndComma(3)"
name: "perl-critic-policy-documentation-prohibitparagraphendcomma"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-prohibitparagraphendcomma/"
description: "Perl::Critic::Policy::Documentation::ProhibitParagraphEndComma – avoid comma at end of section"
---

<p>Perl::Critic::Policy::Documentation::ProhibitParagraphEndComma – avoid comma at end of section</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to end a POD paragraph with a comma.</p>

<pre>    Some text,       # bad, meant to be a full-stop?
    Some more text.
</pre>
<p>Usually such a comma is meant to be a full-stop, or perhaps omitted at the end of a &quot;SEE ALSO&quot; list</p>

<pre>    =head1 SEE ALSO
    L&lt;Foo&gt;,
    L&lt;Bar&gt;,          # bad, meant to be omitted?
</pre>
<p>A paragraph is allowed to end with a comma when before an &quot;=over&quot; or a verbatim block, that being taken as introducing a quotation or example,</p>

<pre>    For example,     # ok, introduce an example
        foo(1+2+3)
    Or one of,       # ok, introduce an itemized list
    =over
    =item Foo
</pre> <h3>Disabling</h3>
<p>If you don't care about this you can disable &quot;ProhibitParagraphEndComma&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::ProhibitParagraphEndComma]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::Documentation::ProhibitParagraphTwoDots</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2020, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
