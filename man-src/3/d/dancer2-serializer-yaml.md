---
title: "Dancer2::Serializer::YAML(3)"
name: "dancer2-serializer-yaml"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-serializer-yaml/"
description: "Dancer2::Serializer::YAML – Serializer for handling YAML data"
---

<p>Dancer2::Serializer::YAML – Serializer for handling YAML data</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This is a serializer engine that allows you to turn Perl data structures into YAML output and vice-versa.</p> <h2>ATTRIBUTES</h2> <h3>content_type</h3>
<p>Returns 'text/x-yaml'</p> <h2>METHODS</h2> <h3>serialize($content)</h3>
<p>Serializes a data structure to a YAML structure.</p> <h3>deserialize($content)</h3>
<p>Deserializes a YAML structure to a data structure.</p> <h2>FUNCTIONS</h2> <h3>fom_yaml($content)</h3>
<p>This is an helper available to transform a YAML data structure to a Perl data structures.</p> <h3>to_yaml($content)</h3>
<p>This is an helper available to transform a Perl data structure to YAML.</p>
<p>Calling this function will <b>not</b> trigger the serialization's hooks.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
