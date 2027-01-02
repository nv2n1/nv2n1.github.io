---
title: "Perl::Tidy::Sweetened::Pluggable(3)"
name: "perl-tidy-sweetened-pluggable"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-tidy-sweetened-pluggable/"
description: "Perl::Tidy::Sweetened::Pluggable – Simple object to facilitate a pluggable filter architecture"
---

<p>Perl::Tidy::Sweetened::Pluggable – Simple object to facilitate a pluggable filter architecture</p> <h2>VERSION</h2>
<p>version 1.20</p> <h2>SYNOPSIS</h2>
<pre><code>    our $plugins = Perl::Tidy::Sweetened::Pluggable-&gt;new();
    $plugins-&gt;add_filter(
        Perl::Tidy::Sweetened::Keyword::SubSignature-&gt;new(
            keyword =&gt; 'method',
            marker  =&gt; 'METHOD',
        ) );
    $plugins-&gt;prefilter( $code );
    $plugins-&gt;postfilter( $code );</code></pre><h2>DESCRIPTION</h2>
<p>Builds a pluggable, chainable list of filters.</p> <h2>AUTHOR</h2>
<p>Mark Grimes &lt;mgrimes@cpan.org&gt;</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/mvgrimes/Perl-Tidy-Sweetened&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mvgrimes/Perl-Tidy-Sweetened/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mark Grimes &lt;mgrimes@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
