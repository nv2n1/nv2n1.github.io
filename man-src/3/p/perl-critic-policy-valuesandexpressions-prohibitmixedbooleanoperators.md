---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitMixedBooleanOperators(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitmixedbooleanoperators"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitmixedbooleanoperators/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitMixedBooleanOperators – Write \" !$foo && $bar || $baz \" instead of \" not $foo && $bar or $baz\"."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitMixedBooleanOperators – Write &quot; !$foo &amp;&amp; $bar || $baz &quot; instead of &quot; not $foo &amp;&amp; $bar or $baz&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway advises against combining the low-precedence booleans ( &quot;and or not&quot; ) with the high-precedence boolean operators ( &quot;&amp;&amp; || !&quot; ) in the same expression. Unless you fully understand the differences between the high and low-precedence operators, it is easy to misinterpret expressions that use both. And even if you do understand them, it is not always clear if the author actually intended it.</p>

<pre>    next if not $foo || $bar;  #not ok
    next if !$foo || $bar;     #ok
    next if !( $foo || $bar ); #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
