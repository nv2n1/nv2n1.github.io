---
title: "Perl::Critic::Policy::Documentation::ProhibitVerbatimMarkup(3)"
name: "perl-critic-policy-documentation-prohibitverbatimmarkup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-prohibitverbatimmarkup/"
description: "Perl::Critic::Policy::Documentation::ProhibitVerbatimMarkup – unexpanded C<> etc markup in POD verbatim paras"
---

<p>Perl::Critic::Policy::Documentation::ProhibitVerbatimMarkup – unexpanded C&lt;&gt; etc markup in POD verbatim paras</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It reports POD verbatim paragraphs which contain markup like B&lt;&gt; or C&lt;&gt;. That markup will appear literally in the formatted output where you may have meant fontification.</p>

<pre>    =head1 SOME THING
    Paragraph of text introducing an example,
        # call the C&lt;foo&gt; function      # bad
        &amp;foo();
</pre>
<p>This is purely cosmetic so this policy is low severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic). Normally it means one of two things,</p>
<ul> <li>You want markup -- it should be a plain paragraph not a verbatim indented one. An &quot;=over&quot; can be used for indentation if desired.</li> <li>You want verbatim -- replace the markup with an ascii approximation like func() or perhaps &quot;*bold*&quot; or &quot;_underline_&quot;.</li>
</ul>
<p>Don't forget that a verbatim paragraph extends to the next blank line and includes unindented lines until then too (see &quot;Pod Definitions&quot; in perlpodspec). If you forget the blank line then the verbatimness continues</p>

<pre>    =pod
        $some-&gt;sample;
        code();
    And this was I&lt;meant&gt; to be plain text.    # bad
</pre> <h3>Markup Forms</h3>
<p>The check for markup is unsophisticated. Any of the POD specified &quot;I&lt;&quot; &quot;C&lt;&quot; etc is taken to be markup, plus &quot;J&lt;&quot; of &quot;Pod::MultiLang&quot;.</p>

<pre>    I&lt;       # bad
    B&lt;       # bad
    C&lt;       # bad
    L&lt;       # bad
    E&lt;       # bad
    F&lt;       # bad
    S&lt;       # bad
    X&lt;       # bad
    Z&lt;       # bad
    J&lt;       # bad, for Pod::MultiLang
</pre>
<p>It's possible a &quot;&lt;&quot; might be something mathematical like &quot;X&lt;Y&quot;, but in practice spaces &quot;X &lt; Y&quot; or lower case letters are more common (and are ok).</p>
<p>&quot;DB&lt;1&gt;&quot; style sample Perl debugger output is exempted (see perldebug). It's uncommon, but not likely to have intended &quot;B&lt;&gt;&quot; bold.</p>

<pre>    DB&lt;123&gt; dump b        # ok
</pre> <h3>Disabling</h3>
<p>If a verbatim paragraph is showing how to write POD markup then you can add an &quot;=for&quot; to tell &quot;ProhibitVerbatimMarkup&quot; to allow it. This happens most often in documentation for modules which themselves operate on POD markup.</p>

<pre>    =for ProhibitVerbatimMarkup allow next
        blah blah E&lt;gt&gt; etc
    =for ProhibitVerbatimMarkup allow next 2
        Two verbatims of C&lt;code&gt;
        or B&lt;bold&gt; etc
</pre>
<p>The usual no critic works too,</p>

<pre>    ## no critic (ProhibitVerbatimMarkup)
</pre>
<p>But the annotation must be before any &quot;__END__&quot; token, and if the POD is after an &quot;__END__&quot; token then &quot;Perl::Critic&quot; 1.112 up is required. An &quot;=for&quot; has the advantage of being together with the exception.</p>
<p>As always if you don't care at all about this at all then disable &quot;ProhibitVerbatimMarkup&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::ProhibitVerbatimMarkup]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::Documentation::ProhibitBadAproposMarkup, Perl::Critic::Policy::Documentation::RequireEndBeforeLastPod</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
