---
title: "Dancer2::Serializer::Dumper(3)"
name: "dancer2-serializer-dumper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-serializer-dumper/"
description: "Dancer2::Serializer::Dumper – Serializer for handling Dumper data"
---

<p>Dancer2::Serializer::Dumper – Serializer for handling Dumper data</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This is a serializer engine that allows you to turn Perl data structures into Data::Dumper output and vice-versa.</p> <h2>ATTRIBUTES</h2> <h3>content_type</h3>
<p>Returns 'text/x-data-dumper'</p> <h2>METHODS</h2> <h3>serialize($content)</h3>
<p>Serializes a Perl data structure into a Dumper string.</p> <h3>deserialize($content)</h3>
<p>Deserialize a Dumper string into a Perl data structure.</p> <h2>FUNCTIONS</h2> <h3>from_dumper($content)</h3>
<p>This is an helper available to transform a Data::Dumper output to a Perl data structures.</p> <h3>to_dumper($content)</h3>
<p>This is an helper available to transform a Perl data structures to a Data::Dumper output.</p>
<p>Calling this function will <b>not</b> trigger the serialization's hooks.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
