---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitNoisyQuotes(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitnoisyquotes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitnoisyquotes/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitNoisyQuotes – Use \"q{}\" or \"qq{}\" instead of quotes for awkward-looking strings."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitNoisyQuotes – Use &quot;q{}&quot; or &quot;qq{}&quot; instead of quotes for awkward-looking strings.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Don't use quotes for one or two-character strings of non-alphanumeric characters (i.e. noise). These tend to be hard to read. For legibility, use &quot;q{}&quot; or a named value. However, braces, parentheses and brackets tend to look better in quotes, so those are allowed.</p>

<pre>    $str = join ',', @list;     #not ok
    $str = join &quot;,&quot;, @list;     #not ok
    $str = join q{,}, @list;    #better
    $COMMA = q{,};
    $str = join $COMMA, @list;  #best
    $lbrace = '(';          #ok
    $rbrace = ')';          #ok
    print '(', @list, ')';  #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitEmptyQuotes</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
