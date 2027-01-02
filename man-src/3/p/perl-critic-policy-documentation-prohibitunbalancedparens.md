---
title: "Perl::Critic::Policy::Documentation::ProhibitUnbalancedParens(3)"
name: "perl-critic-policy-documentation-prohibitunbalancedparens"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-prohibitunbalancedparens/"
description: "Perl::Critic::Policy::Documentation::ProhibitUnbalancedParens – don't leave an open bracket or paren"
---

<p>Perl::Critic::Policy::Documentation::ProhibitUnbalancedParens – don't leave an open bracket or paren</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It reports unbalanced or mismatched parentheses, brackets and braces in POD text paragraphs,</p>

<pre>    Blah blah (and something.    # bad
    Blah blah ( [ ).             # bad
    Blah blah brace }.           # bad
</pre>
<p>This is only cosmetic and normally only a minor irritant to readability so this policy is low severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>Text and command paragraphs are checked, but verbatim paragraphs can have anything. There are some exceptions to paren balancing. The intention is to be forgiving of common or reasonable constructs. Currently this means,</p>
<ul> <li>Anything in &quot;C&lt;&gt;&quot; code markup is ignored  <pre>    In code C&lt;anything [ is allowed&gt;.  # ok
    </pre> <p>Perhaps this will change, though there'd have to be extra exceptions in &quot;C&lt;&gt;&quot;, such as various backslashing.</p> <p>Sometimes a prematurely ending &quot;C&lt;&gt;&quot; may look like an unbalanced paren, for example</p>  <pre>    Call C&lt;foo(key=&gt;value)&gt; ...    # bad
    </pre> <p>This is bad because the &quot;C&lt;&gt;&quot; ends at the &quot;=&gt;&quot;, leaving &quot;value)&quot; unbalanced plain text. This is an easy mistake to make. (The author's &quot;perl-pod-gt.el&quot; can show warning face on this in Emacs.)</p> </li> <li>Quoted &quot;(&quot; is taken to be describing the char and is not an open or close.  <pre>    Any of &quot;(&quot; or '[' or &quot;[{]&quot;.   # ok
    </pre> <p>This only applies to quoted parens alone (one or more), not larger quoted text.</p> </li> <li>Item parens  <pre>    a) the first thing, or b) the second thing   # ok
    1) one, 2) two     # ok
    </pre> <p>Exactly how much is recognised as an &quot;a)&quot; etc is not quite settled. In the current code a &quot;1.5)&quot; is recognised at the start of a paragraph, but in the middle only &quot;1)&quot; style.</p> </li> <li>Smiley faces are an &quot;optional&quot; close,  <pre>    (Some thing :-).                # ok
    Bare smiley :).                 # ok
    (Or smile :-) and also close.)  # ok
    </pre> </li> <li>Sad smiley faces are not an opening paren,  <pre>    :( :-(.     # ok
    </pre> </li> <li>Perl variables $( and $[ are not opening parens,  <pre>    Default is group $( blah blah.  # ok
    </pre> <p>${ brace is still an open and expected to have a matching close, because it's likely to be a deref or delimiter,</p>  <pre>    Deref with ${foo()} etc etc.
    </pre> <p>Variables or expressions like this will often be in &quot;C&lt;&gt;&quot; markup and skipped for that reason instead, as described above.</p> </li> <li>$) and $] are optional closes, since they might be Perl variables to skip, or might be &quot;$&quot; at the end of a parens,  <pre>   blah blah (which in TeX is $1\cdot2$).
    </pre> <p>Perhaps the conditions for these will be restricted a bit, though again &quot;C&lt;&gt;&quot; markup around sample code like this will be usual.</p> </li> <li>&quot;L&lt;display|link&gt;&quot; links are processed as the &quot;display&quot; text part. The link target (POD document name and section) can have anything.</li>
</ul>
<p>&quot;=begin :foo&quot; ... &quot;=end :foo&quot; sections with a format name &quot;:foo&quot; starting with a &quot;:&quot; are POD markup and are processed accordingly. Other &quot;=begin&quot; sections are skipped.</p> <h3>Unrecognised Forms</h3>
<p>A mathematical half-open range like the following is not recognised.</p>

<pre>    [1,2)             # bad, currently
</pre>
<p>Perhaps just numbers like this would be unambiguous, but if it's an expression then it's hard to distinguish a parens typo from some mathematics. The suggestion for now is an &quot;=for&quot; per below to flag it as an exception. Another way would be to write 1 &lt;= X &lt; 2, which might be clearer to mathematically unsophisticated readers.</p>
<p>Parens spanning multiple paragraphs are not recognised,</p>

<pre>    (This is some     # bad
    thing.)           # bad
</pre>
<p>Hopefully this is uncommon, and probably better style not to be parenthetical about something so big that it runs to multiple paragraphs or has a verbatim block in the middle etc.</p> <h3>Disabling</h3>
<p>If an unbalanced paren is intended you can add an &quot;=for&quot; to tell &quot;ProhibitUnbalancedParens&quot; to allow it.</p>

<pre>    =for ProhibitUnbalancedParens allow next
    Something ( deliberately unclosed.
</pre>
<p>Or with a count of paragraphs to ignore,</p>

<pre>    =for ProhibitUnbalancedParens allow next 2
    First deliberate [ unclosed.
    Second (.
</pre>
<p>The usual no critic</p>

<pre>    ## no critic (ProhibitUnbalancedParens)
</pre>
<p>works too as a whole-file disable, but the annotation must be before any &quot;__END__&quot; token, and if the POD is after the &quot;__END__&quot; then &quot;Perl::Critic&quot; 1.112 up is required. Individual &quot;=for&quot; has the advantage of being with an exception.</p>
<p>As always if you don't care about this at all you can disable &quot;ProhibitUnbalancedParens&quot; completely from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Documentation::ProhibitUnbalancedParens]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>&lt;http://user42.tuxfamily.org/perl-pod-gt/index.html&gt;</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
