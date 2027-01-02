---
title: "Dancer::Serializer::YAML(3)"
name: "dancer-serializer-yaml"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-serializer-yaml/"
description: "Dancer::Serializer::YAML – serializer for handling YAML data"
---

<p>Dancer::Serializer::YAML – serializer for handling YAML data</p> <h2>VERSION</h2>
<p>version 1.3522</p>  <h2>DESCRIPTION</h2>
<p>This class is an interface between Dancer's serializer engine abstraction layer and the YAML (or YAML::XS) module.</p>
<p>In order to use this engine, use the template setting:</p>

<pre>    serializer: YAML
</pre>
<p>This can be done in your config.yml file or directly in your app code with the <b>set</b> keyword. This serializer will also be used when the serializer is set to <b>mutable</b> and the correct Accept headers are supplied.</p>
<p>By default, the module YAML will be used to serialize/deserialize data and the application configuration files. This can be changed via the configuration:</p>

<pre>    engines:
        YAML:
            module: YAML::XS
</pre>
<p>Note that if you want all configuration files to be read using &quot;YAML::XS&quot;, that configuration has to be set via application code:</p>

<pre>   config-&gt;{engines}{YAML}{module} = 'YAML::XS';
</pre> <h2>METHODS</h2> <h3>serialize</h3>
<p>Serialize a data structure to a YAML structure.</p> <h3>deserialize</h3>
<p>Deserialize a YAML structure to a data structure</p> <h3>content_type</h3>
<p>Return 'text/x-yaml'</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
