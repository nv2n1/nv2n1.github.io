---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitEscapedCharacters(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitescapedcharacters"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitescapedcharacters/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitEscapedCharacters – Write \"\"\\N{DELETE}\"\" instead of \"\"\\x7F\"\", etc."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitEscapedCharacters – Write &quot;&quot;\N{DELETE}&quot;&quot; instead of &quot;&quot;\x7F&quot;&quot;, etc.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Escaped numeric values are hard to read and debug. Instead, use named values. The syntax is less compact, but dramatically more readable.</p>

<pre>    $str = &quot;\x7F\x06\x22Z&quot;;                         # not ok
    use charnames ':full';
    $str = &quot;\N{DELETE}\N{ACKNOWLEDGE}\N{CANCEL}Z&quot;;  # ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
