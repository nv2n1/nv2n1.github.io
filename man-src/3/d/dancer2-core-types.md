---
title: "Dancer2::Core::Types(3)"
name: "dancer2-core-types"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-types/"
description: "Dancer2::Core::Types – Type::Tiny types for Dancer2 core."
---

<p>Dancer2::Core::Types – Type::Tiny types for Dancer2 core.</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>Type::Tiny definitions for Moo attributes. These are defined as subroutines.</p> <h2>MOO TYPES</h2> <h3>ReadableFilePath($value)</h3>
<p>A readable file path.</p> <h3>WritableFilePath($value)</h3>
<p>A writable file path.</p> <h3>Dancer2Prefix($value)</h3>
<p>A proper Dancer2 prefix, which is basically a prefix that starts with a <i>/</i> character.</p> <h3>Dancer2AppName($value)</h3>
<p>A proper Dancer2 application name.</p>
<p>Currently this only checks for <i>\w+</i>.</p> <h3>Dancer2Method($value)</h3>
<p>An acceptable method supported by Dancer2.</p>
<p>Currently this includes: <i>get</i>, <i>head</i>, <i>post</i>, <i>put</i>, <i>delete</i> and <i>options</i>.</p> <h3>Dancer2HTTPMethod($value)</h3>
<p>An acceptable HTTP method supported by Dancer2.</p>
<p>Current this includes: <i>GET</i>, <i>HEAD</i>, <i>POST</i>, <i>PUT</i>, <i>DELETE</i> and <i>OPTIONS</i>.</p> <h2>SEE ALSO</h2>
<p>Types::Standard for more available types</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
