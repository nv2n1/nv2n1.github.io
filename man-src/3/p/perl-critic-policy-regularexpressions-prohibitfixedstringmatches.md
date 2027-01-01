---
title: "Perl::Critic::Policy::RegularExpressions::ProhibitFixedStringMatches(3)"
name: "perl-critic-policy-regularexpressions-prohibitfixedstringmatches"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-prohibitfixedstringmatches/"
description: "Perl::Critic::Policy::RegularExpressions::ProhibitFixedStringMatches – Use \"eq\" or hash instead of fixed-pattern regexps."
---

<p>Perl::Critic::Policy::RegularExpressions::ProhibitFixedStringMatches – Use &quot;eq&quot; or hash instead of fixed-pattern regexps.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>A regular expression that matches just a fixed set of constant strings is wasteful of performance and is hard on maintainers. It is much more readable and often faster to use &quot;eq&quot; or a hash to match such strings.</p>

<pre>    # Bad
    my $is_file_function = $token =~ m/\A (?: open | close | read ) \z/xms;
    # Faster and more readable
    my $is_file_function = $token eq 'open' ||
                           $token eq 'close' ||
                           $token eq 'read';
</pre>
<p>For larger numbers of strings, a hash is superior:</p>

<pre>    # Bad
    my $is_perl_keyword =
        $token =~ m/\A (?: chomp | chop | chr | crypt | hex | index
                           lc | lcfirst | length | oct | ord | ... ) \z/xms;
    # Better
    Readonly::Hash my %PERL_KEYWORDS =&gt; map {$_ =&gt; 1} qw(
        chomp chop chr crypt hex index lc lcfirst length oct ord ...
    );
    my $is_perl_keyword = $PERL_KEYWORD{$token};
</pre>
<p>Conway also suggests using lc() instead of a case-insensitive match.</p> <h3>VARIANTS</h3>
<p>This policy detects both grouped and non-grouped strings. The grouping may or may not be capturing. The grouped body may or may not be alternating. &quot;\A&quot; and &quot;\z&quot; are always considered anchoring which &quot;^&quot; and &quot;$&quot; are considered anchoring is the &quot;m&quot; regexp option is not in use. Thus, all of these are violations:</p>

<pre>    m/^foo$/;
    m/\A foo \z/x;
    m/\A foo \z/xm;
    m/\A(foo)\z/;
    m/\A(?:foo)\z/;
    m/\A(foo|bar)\z/;
    m/\A(?:foo|bar)\z/;
</pre>
<p>Furthermore, this policy detects violations in &quot;m//&quot;, &quot;s///&quot; and &quot;qr//&quot; constructs, as you would expect.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
