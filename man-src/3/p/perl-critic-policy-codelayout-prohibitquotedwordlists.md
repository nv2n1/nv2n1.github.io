---
title: "Perl::Critic::Policy::CodeLayout::ProhibitQuotedWordLists(3)"
name: "perl-critic-policy-codelayout-prohibitquotedwordlists"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-codelayout-prohibitquotedwordlists/"
description: "Perl::Critic::Policy::CodeLayout::ProhibitQuotedWordLists – Write \"qw(foo bar baz)\" instead of \"('foo', 'bar', 'baz')\"."
---

<p>Perl::Critic::Policy::CodeLayout::ProhibitQuotedWordLists – Write &quot;qw(foo bar baz)&quot; instead of &quot;('foo', 'bar', 'baz')&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway doesn't mention this, but I think qw() is an underused feature of Perl. Whenever you need to declare a list of one-word literals, the qw() operator is wonderfully concise, and makes it easy to add to the list in the future.</p>

<pre>    @list = ('foo', 'bar', 'baz');  #not ok
    @list = qw(foo bar baz);        #ok
    use Foo ('foo', 'bar', 'baz');  #not ok
    use Foo qw(foo bar baz);        #ok
</pre> <h2>CONFIGURATION</h2>
<p>This policy can be configured to only pay attention to word lists with at least a particular number of elements. By default, this value is 2, which means that lists containing zero or one elements are ignored. The minimum list size to be looked at can be specified by giving a value for &quot;min_elements&quot; in <i>.perlcriticrc</i> like this:</p>

<pre>    [CodeLayout::ProhibitQuotedWordLists]
    min_elements = 4
</pre>
<p>This would cause this policy to only complain about lists containing four or more words.</p>
<p>By default, this policy won't complain if any of the values in the list contain non-word characters. If you want it to, set the &quot;strict&quot; option to a true value.</p>

<pre>    [CodeLayout::ProhibitQuotedWordLists]
    strict = 1
</pre> <h2>NOTES</h2>
<p>In the PPI parlance, a &quot;list&quot; is almost anything with parentheses. I've tried to make this Policy smart by targeting only &quot;lists&quot; that could be sensibly expressed with qw(). However, there may be some edge cases that I haven't covered. If you find one, send me a note.</p> <h2>IMPORTANT CHANGES</h2>
<p>This policy was formerly called &quot;RequireQuotedWords&quot; which seemed a little counter-intuitive. If you get lots of &quot;Cannot load policy module&quot; errors, then you probably need to change &quot;RequireQuotedWords&quot; to &quot;ProhibitQuotedWordLists&quot; in your <i>.perlcriticrc</i> file.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
