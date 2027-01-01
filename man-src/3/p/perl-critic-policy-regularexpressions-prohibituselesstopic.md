---
title: "Perl::Critic::Policy::RegularExpressions::ProhibitUselessTopic(3)"
name: "perl-critic-policy-regularexpressions-prohibituselesstopic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-prohibituselesstopic/"
description: "Perl::Critic::Policy::RegularExpressions::ProhibitUselessTopic – Don't use $_ to match against regexes."
---

<p>Perl::Critic::Policy::RegularExpressions::ProhibitUselessTopic – Don't use $_ to match against regexes.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>It is not necessary to specify the topic variable $_ when matching against a regular expression.</p>
<p>Match or substitution operations are performed against variables, such as:</p>

<pre>    $x =~ /foo/;
    $x =~ s/foo/bar/;
    $x =~ tr/a-mn-z/n-za-m/;
</pre>
<p>If a variable is not specified, the match is against $_.</p>

<pre>    # These are identical.
    /foo/;
    $_ =~ /foo/;
    # These are identical.
    s/foo/bar/;
    $_ =~ s/foo/bar/;
    # These are identical.
    tr/a-mn-z/n-za-m/;
    $_ =~ tr/a-mn-z/n-za-m/;
</pre>
<p>This applies to negative matching as well.</p>

<pre>    # These are identical
    if ( $_ !~ /DEBUG/ ) { ...
    if ( !/DEBUG ) { ...
</pre>
<p>Including the &quot;$_ =~&quot; or &quot;$_ !~&quot; is unnecessary, adds complexity, and is not idiomatic Perl.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Andy Lester &lt;andy@petdance.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013-2023 Andy Lester &lt;andy@petdance.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
