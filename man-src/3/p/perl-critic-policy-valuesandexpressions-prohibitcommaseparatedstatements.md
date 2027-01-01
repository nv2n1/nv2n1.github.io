---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitCommaSeparatedStatements(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitcommaseparatedstatements"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitcommaseparatedstatements/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitCommaSeparatedStatements – Don't use the comma operator as a statement separator."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitCommaSeparatedStatements – Don't use the comma operator as a statement separator.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Perl's comma statement separator has really low precedence, which leads to code that looks like it's using the comma list element separator not actually doing so. Conway suggests that the statement separator not be used in order to prevent this situation.</p>
<p>The confusion that the statement separator causes is primarily due to the assignment operators having higher precedence.</p>
<p>For example, trying to combine two arrays into another like this won't work:</p>

<pre>    @x = @y, @z;
</pre>
<p>because it is equivalent to</p>

<pre>    @x = @y;
    @z;
</pre>
<p>Conversely, there are the built-in functions, like &quot;print&quot;, that normally force the rest of the statement into list context, but don't when called like a subroutine.</p>
<p>This is not likely to produce what is intended:</p>

<pre>    print join q{, }, 2, 3, 5, 7, &quot;: the single-digit primes.\n&quot;;
</pre>
<p>The obvious fix is to add parentheses. Placing them like</p>

<pre>    print join( q{, }, 2, 3, 5, 7 ), &quot;: the single-digit primes.\n&quot;;
</pre>
<p>will work, but</p>

<pre>    print ( join q{, }, 2, 3, 5, 7 ), &quot;: the single-digit primes.\n&quot;;
</pre>
<p>will not, because it is equivalent to</p>

<pre>    print( join q{, }, 2, 3, 5, 7 );
    &quot;: the single-digit primes.\n&quot;;
</pre> <h2>CONFIGURATION</h2>
<p>This policy can be configured to allow the last statement in a &quot;map&quot; or &quot;grep&quot; block to be comma separated. This is done via the &quot;allow_last_statement_to_be_comma_separated_in_map_and_grep&quot; option like so:</p>

<pre>    [ValuesAndExpressions::ProhibitCommaSeparatedStatements]
    allow_last_statement_to_be_comma_separated_in_map_and_grep = 1
</pre>
<p>With this option off (the default), the following code violates this policy.</p>

<pre>    %hash = map {$_, 1} @list;
</pre>
<p>With this option on, this statement is allowed. Even if this option is off, using a fat comma &quot;=&gt;&quot; works, but that forces stringification on the first value, which may not be what you want.</p> <h2>BUGS</h2>
<p>Needs to check for &quot;scalar( something, something )&quot;.</p> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
