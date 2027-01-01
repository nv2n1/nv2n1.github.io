---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitQuotesAsQuotelikeOperatorDelimiters(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitquotesasquotelikeoperatordelimiters"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitquotesasquotelikeoperatordelimiters/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitQuotesAsQuotelikeOperatorDelimiters – Don't use quotes (\"'\", \"\"\", \"`\") as delimiters for the quote-like operators."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitQuotesAsQuotelikeOperatorDelimiters – Don't use quotes (&quot;'&quot;, &quot;&quot;&quot;, &quot;`&quot;) as delimiters for the quote-like operators.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>With the obvious exception of using single-quotes to prevent interpolation, using quotes with the quote-like operators kind of defeats the purpose of them and produces obfuscated code, causing problems for future maintainers and their editors/IDEs.</p>

<pre>    $x = q&quot;q&quot;;                #not ok
    $x = q'q';                #not ok
    $x = q`q`;                #not ok
    $x = qq&quot;q&quot;;               #not ok
    $x = qr&quot;r&quot;;               #not ok
    $x = qw&quot;w&quot;;               #not ok
    $x = qx`date`;            #not ok
    $x =~ m&quot;m&quot;;               #not ok
    $x =~ s&quot;s&quot;x&quot;;             #not ok
    $x =~ tr&quot;t&quot;r&quot;;            #not ok
    $x =~ y&quot;x&quot;y&quot;;             #not ok
    $x =~ m'$x';              #ok
    $x =~ s'$x'y';            #ok
    $x = qr'$x'm;             #ok
    $x = qx'finger foo@bar';  #ok
</pre> <h2>CONFIGURATION</h2>
<p>This policy has three options: &quot;single_quote_allowed_operators&quot;, &quot;double_quote_allowed_operators&quot;, and &quot;back_quote_allowed_operators&quot;, which control which operators are allowed to use each of &quot;'&quot;, &quot;&quot;&quot;, &quot;`&quot; as delimiters, respectively.</p>
<p>The values allowed for these options are a whitespace delimited selection of the &quot;m&quot;, &quot;q&quot;, &quot;qq&quot;, &quot;qr&quot;, &quot;qw&quot;, &quot;qx&quot;, &quot;s&quot;, &quot;tr&quot;, and &quot;y&quot; operators.</p>
<p>By default, double quotes and back quotes (backticks) are not allowed as delimiters for any operators and single quotes are allowed as delimiters for the &quot;m&quot;, &quot;qr&quot;, &quot;qx&quot;, and &quot;s&quot; operators. These defaults are equivalent to having the following in your <i>.perlcriticrc</i>:</p>

<pre>    [ValuesAndExpressions::ProhibitQuotesAsQuotelikeOperatorDelimiters]
    single_quote_allowed_operators = m s qr qx
    double_quote_allowed_operators =
    back_quote_allowed_operators =
</pre> <h2>SUGGESTED BY</h2>
<p>Michael Schwern</p> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
