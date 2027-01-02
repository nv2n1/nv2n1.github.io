---
title: "Clang(3)"
name: "clang"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clang/"
description: "Clang – Perl bindings to the Clang compiler's indexing interface"
---

<p>Clang – Perl bindings to the Clang compiler's indexing interface</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>    use Clang;
    my $index = Clang::Index -&gt; new(1);
    my $tunit = $index -&gt; parse('file.c');
    my $nodes = $tunit -&gt; cursor -&gt; children;
    foreach my $node (@$nodes) {
        say $node -&gt; spelling;
        say $node -&gt; kind -&gt; spelling;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Clang is a compiler front end for the C, C++, Objective-C, and Objective-C++ programming languages which uses LLVM as its back end.</p>
<p>This module provides Perl bindings to the Clang indexing interface, used for extracting high-level symbol information from source files without exposing the full Clang C++ API.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
