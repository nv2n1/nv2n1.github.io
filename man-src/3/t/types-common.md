---
title: "Types::Common(3)"
name: "types-common"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-common/"
description: "Types::Common – the one stop shop"
---

<p>Types::Common – the one stop shop</p> <h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>PLANNED FUTURE CHANGES</h2>
<p>In the future, this module may also export &quot;signature_for_func&quot; and &quot;signature_for_method&quot;.</p> <h2>DESCRIPTION</h2>
<p>Types::Common doesn't provide any types or functions of its own. Instead it's a single module that re-exports:</p>
<ul> <li>All the types from Types::Standard.</li> <li>All the types from Types::Common::Numeric and Types::Common::String.</li> <li>All the types from Types::TypeTiny.</li> <li>The &quot;-sigs&quot; tag from Type::Params.</li> <li>The t() function from Type::Registry.</li>
</ul>
<p>If you import t(), it will also be preloaded with all the type constraints offered by Types::Common.</p> <h2>EXPORT</h2>
<p>&quot;use Types::Common qw( -types -sigs t )&quot; might be a sensible place to start.</p>
<p>&quot;use Types::Common -all&quot; gives you everything.</p>
<p>If you have Perl 5.37.2+, then &quot;use Types::Common qw( -lexical -all )&quot; won't pollute your namespace.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Types::Standard, Types::Common::Numeric, Types::Common::String; Type::Params; Type::Registry.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
