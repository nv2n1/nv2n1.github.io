---
title: "Pod::Strip(3)"
name: "pod-strip"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-strip/"
description: "Pod::Strip – Remove POD from Perl code"
---

<p>Pod::Strip – Remove POD from Perl code</p> <h2>VERSION</h2>
<p>version 1.100</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Strip;
    my $p=Pod::Strip-&gt;new;              # create parser
    my $podless;                        # set output string
    $p-&gt;output_string(\$podless);       # see Pod::Simple
    $p-&gt;parse_string_document($code);   # or some other parsing method
                                        #    from Pod::Simple
    # $podless will now contain code without any POD</code></pre><h2>DESCRIPTION</h2>
<p>Pod::Strip is a subclass of Pod::Simple that strips all POD from Perl Code.</p> <h2>METHODS</h2>
<p>All methods besides those listed here are inherited from Pod::Simple</p> <h3>new</h3>
<p>Generate a new parser object.</p> <h3>replace_with_comments</h3>
<p>Call this method with a true argument to replace POD with comments (looking like &quot;# stripped POD&quot;) instead of stripping it.</p>
<p>This has the effect that line numbers get reported correctly in error messages etc.</p> <h2>AUTHOR</h2>
<p>Thomas Klausner &lt;domm@plix.at&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 - 2021 by Thomas Klausner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
