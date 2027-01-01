---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitEmptyQuotes(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitemptyquotes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitemptyquotes/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitEmptyQuotes – Write \"q{}\" instead of \"''\"."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitEmptyQuotes – Write &quot;q{}&quot; instead of &quot;''&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Don't use quotes for an empty string or any string that is pure whitespace. Instead, use &quot;q{}&quot; to improve legibility. Better still, created named values like this. Use the &quot;x&quot; operator to repeat characters.</p>

<pre>    $message = '';      #not ok
    $message = &quot;&quot;;      #not ok
    $message = &quot;     &quot;; #not ok
    $message = q{};     #better
    $message = q{     } #better
    $EMPTY = q{};
    $message = $EMPTY;      #best
    $SPACE = q{ };
    $message = $SPACE x 5;  #best
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitNoisyStrings</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
