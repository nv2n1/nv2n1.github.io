---
title: "Pod::Perldoc::BaseTo(3)"
name: "pod-perldoc-baseto"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-perldoc-baseto/"
description: "Pod::Perldoc::BaseTo – Base for Pod::Perldoc formatters"
---

<p>Pod::Perldoc::BaseTo – Base for Pod::Perldoc formatters</p> <h2>SYNOPSIS</h2>
<pre><code>    package Pod::Perldoc::ToMyFormat;
    use parent qw( Pod::Perldoc::BaseTo );
    ...</code></pre><h2>DESCRIPTION</h2>
<p>This package is meant as a base of Pod::Perldoc formatters, like Pod::Perldoc::ToText, Pod::Perldoc::ToMan, etc.</p>
<p>It provides default implementations for the methods</p>

<pre>    is_pageable
    write_with_binmode
    output_extension
    _perldoc_elem
</pre>
<p>The concrete formatter must implement</p>

<pre>    new
    parse_from_file
</pre> <h2>SEE ALSO</h2>
<p>perldoc</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002-2007 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Current maintainer: Mark Allen &quot;&lt;mallen@cpan.org&gt;&quot;</p>
<p>Past contributions from: brian d foy &quot;&lt;bdfoy@cpan.org&gt;&quot; Adriano R. Ferreira &quot;&lt;ferreira@cpan.org&gt;&quot;, Sean M. Burke &quot;&lt;sburke@cpan.org&gt;&quot;</p>
