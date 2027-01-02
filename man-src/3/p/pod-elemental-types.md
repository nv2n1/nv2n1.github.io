---
title: "Pod::Elemental::Types(3)"
name: "pod-elemental-types"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-types/"
description: "Pod::Elemental::Types – data types for Pod::Elemental"
---

<p>Pod::Elemental::Types – data types for Pod::Elemental</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>This is a library of MooseX::Types types used by Pod::Elemental.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>TYPES</h2> <h3>FormatName</h3>
<p>This is a valid name for a format (a Pod5::Region). It does not expect the leading colon for pod-like regions.</p> <h3>ChompedString</h3>
<p>This is a string that does not end with newlines. It can be coerced from a Str ending in a single newline -- the newline is dropped.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
