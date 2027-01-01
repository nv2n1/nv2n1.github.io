---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitInterpolationOfLiterals(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitinterpolationofliterals"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitinterpolationofliterals/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitInterpolationOfLiterals – Always use single quotes for literal strings."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitInterpolationOfLiterals – Always use single quotes for literal strings.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Don't use double-quotes or &quot;qq//&quot; if your string doesn't require interpolation. This saves the interpreter a bit of work and it lets the reader know that you really did intend the string to be literal.</p>

<pre>    print &quot;foobar&quot;;     #not ok
    print 'foobar';     #ok
    print qq/foobar/;   #not ok
    print q/foobar/;    #ok
    print &quot;$foobar&quot;;    #ok
    print &quot;foobar\n&quot;;   #ok
    print qq/$foobar/;  #ok
    print qq/foobar\n/; #ok
    print qq{$foobar};  #preferred
    print qq{foobar\n}; #preferred
</pre>
<p>Use of double-quotes might be reasonable if the string contains single quote (') characters:</p>

<pre>    print &quot;it's me&quot;;    # ok, if configuration flag set
</pre> <h2>CONFIGURATION</h2>
<p>The types of quoting styles to exempt from this policy can be configured via the &quot;allow&quot; option. This must be a whitespace-delimited combination of some or all of the following styles: &quot;qq{}&quot;, qq(), &quot;qq[]&quot;, and &quot;qq//&quot;.</p>
<p>This is useful because some folks have configured their editor to apply special syntax highlighting within certain styles of quotes. For example, you can tweak &quot;vim&quot; to use SQL highlighting for everything that appears within &quot;qq{}&quot; or &quot;qq[]&quot; quotes. But if those strings are literal, Perl::Critic will complain. To prevent this, put the following in your <i>.perlcriticrc</i> file:</p>

<pre>    [ValuesAndExpressions::ProhibitInterpolationOfLiterals]
    allow = qq{} qq[]
</pre>
<p>The flag &quot;allow_if_string_contains_single_quote&quot; permits double-quoted strings if the string contains a single quote (') character. It defaults to off; to turn it on put the following in your <i>.perlcriticrc</i> file:</p>

<pre>    [ValuesAndExpressions::ProhibitInterpolationOfLiterals]
    allow_if_string_contains_single_quote = 1
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::ValuesAndExpressions::RequireInterpolationOfMetachars</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2021 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
