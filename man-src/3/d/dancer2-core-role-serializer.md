---
title: "Dancer2::Core::Role::Serializer(3)"
name: "dancer2-core-role-serializer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-role-serializer/"
description: "Dancer2::Core::Role::Serializer – Role for Serializer engines"
---

<p>Dancer2::Core::Role::Serializer – Role for Serializer engines</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>Any class that consumes this role will be able to be used as a serializer under Dancer2.</p>
<p>In order to implement this role, the consumer <b>must</b> implement the methods &quot;serialize&quot; and &quot;deserialize&quot;, and should define the &quot;content_type&quot; attribute value.</p> <h2>ATTRIBUTES</h2> <h3>content_type</h3>
<p>The <i>content type</i> of the object after being serialized. For example, a JSON serializer would have a <i>application/json</i> content type defined.</p> <h2>METHODS</h2> <h3>serialize($content, [\%options])</h3>
<p>The serialize method need to be implemented by the consumer. It receives the serializer class object and a reference to the object to be serialized. Should return the object after being serialized, in the content type defined by the &quot;content_type&quot; attribute.</p>
<p>A third optional argument is a hash reference of options to the serializer.</p>
<p>The serialize method must return bytes and therefore has to handle any encoding.</p> <h3>deserialize($content, [\%options])</h3>
<p>The inverse method of &quot;serialize&quot;. Receives the serializer class object and a string that should be deserialized. The method should return a reference to the deserialized Perl data structure.</p>
<p>A third optional argument is a hash reference of options to the serializer.</p>
<p>The deserialize method receives encoded bytes and must therefore handle any decoding required.</p> <h2>CONFIGURATION</h2>
<p>The <b>serializer</b> configuration variable tells Dancer2 which engine to use.</p>
<p>You can change it either in your config.yml file:</p>

<pre>    #Set JSON engine
    serializer: &quot;JSON&quot;
    # Prettify JSON output
    engines:
      serializer:
        JSON:
          pretty: 1
</pre>
<p>To know which engines are availables please see &quot;Serializers&quot; in Dancer2::Manual</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
