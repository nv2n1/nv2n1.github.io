---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitImplicitNewlines(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitimplicitnewlines"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitimplicitnewlines/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitImplicitNewlines – Use concatenation or HEREDOCs instead of literal line breaks in strings."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitImplicitNewlines – Use concatenation or HEREDOCs instead of literal line breaks in strings.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Strings with embedded line breaks are hard to read. Use concatenation or HEREDOCs instead.</p>

<pre>    my $foo = &quot;Line one is quite long
    Line two&quot;;                                    # Bad
    my $foo = &quot;Line one is quite long\nLine two&quot;; # Better, but still hard to read
    my $foo = &quot;Line one is quite long\n&quot;
        . &quot;Line two&quot;;                               # Better still
    my $foo = &lt;&lt;'EOF';                            # Use heredoc for longer passages
    Line one is quite long
    Line two
    Line three breaks the camel's back
    EOF
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Chris Dolan. Many rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
