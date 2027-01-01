---
title: "Perl::Critic::Policy::ValuesAndExpressions::RequireNumberSeparators(3)"
name: "perl-critic-policy-valuesandexpressions-requirenumberseparators"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-requirenumberseparators/"
description: "Perl::Critic::Policy::ValuesAndExpressions::RequireNumberSeparators – Write \" 141_234_397.0145 \" instead of \" 141234397.0145 \"."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::RequireNumberSeparators – Write &quot; 141_234_397.0145 &quot; instead of &quot; 141234397.0145 &quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Long numbers can be difficult to read. To improve legibility, Perl allows numbers to be split into groups of digits separated by underscores. This policy requires number sequences of more than three digits to be separated.</p>

<pre>    $long_int = 123456789;   #not ok
    $long_int = 123_456_789; #ok
    $long_float = 12345678.001;   #not ok
    $long_float = 12_345_678.001; #ok
</pre> <h2>CONFIGURATION</h2>
<p>The minimum absolute value of numbers that must contain separators can be configured via the &quot;min_value&quot; option. The default is 10,000; thus, all numbers &gt;= 10,000 and &lt;= -10,000 must have separators. For example:</p>

<pre>    [ValuesAndExpressions::RequireNumberSeparators]
    min_value = 100000    # That's one-hundred-thousand!
</pre> <h2>NOTES</h2>
<p>As it is currently written, this policy only works properly with decimal (base 10) numbers. And it is obviously biased toward Western notation. I'll try and address those issues in the future.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
