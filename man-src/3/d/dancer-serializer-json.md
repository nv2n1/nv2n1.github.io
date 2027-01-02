---
title: "Dancer::Serializer::JSON(3)"
name: "dancer-serializer-json"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-serializer-json/"
description: "Dancer::Serializer::JSON – serializer for handling JSON data"
---

<p>Dancer::Serializer::JSON – serializer for handling JSON data</p> <h2>VERSION</h2>
<p>version 1.3522</p>  <h2>DESCRIPTION</h2>
<p>This class is an interface between Dancer's serializer engine abstraction layer and the JSON module.</p>
<p>In order to use this engine, use the template setting:</p>

<pre>    serializer: JSON
</pre>
<p>This can be done in your config.yml file or directly in your app code with the <b>set</b> keyword. This serializer will also be used when the serializer is set to <b>mutable</b> and the correct Accept headers are supplied.</p>
<p>The JSON module will pass configuration variables straight through. Some of these can be useful when debugging/developing your app: <b>pretty</b> and <b>canonical</b>, and others useful with ORMs like DBIx::Class: <b>allow_blessed</b> and <b>convert_blessed</b>. Please consult the JSON documentation for more information and a full list of configuration settings. You can add extra settings to the <b>engines</b> configuration to turn these on. For example:</p>

<pre>    engines:
        JSON:
            allow_blessed:   '1'
            canonical:       '1'
            convert_blessed: '1'
</pre> <h2>METHODS</h2> <h3>serialize</h3>
<p>Serialize a data structure to a JSON structure.</p> <h3>deserialize</h3>
<p>Deserialize a JSON structure to a data structure</p> <h3>content_type</h3>
<p>Return 'application/json'</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
