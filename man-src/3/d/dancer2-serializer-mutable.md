---
title: "Dancer2::Serializer::Mutable(3)"
name: "dancer2-serializer-mutable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-serializer-mutable/"
description: "Dancer2::Serializer::Mutable – Serialize and deserialize content based on HTTP header"
---

<p>Dancer2::Serializer::Mutable – Serialize and deserialize content based on HTTP header</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>    # in config.yml
    serializer: Mutable
    engines:
        serializer:
            Mutable:
                mapping:
                    'text/x-yaml'        : YAML
                    'text/html'          : YAML
                    'text/x-data-dumper' : Dumper
                    'text/x-json'        : JSON
                    'application/json'   : JSON
    # in the app
    put '/something' =&gt; sub {
        # deserialized from request
        my $name = param( 'name' );
        ...
        # will be serialized to the most
        # fitting format
        return { message =&gt; "user $name added" };
    };</code></pre><h2>DESCRIPTION</h2>
<p>This serializer will try find the best (de)serializer for a given request. For this, it will pick the first valid content type found from the following list and use its related serializer.</p>
<ul> <li>The <b>content_type</b> from the request headers</li> <li>the <b>accept</b> from the request headers</li> <li>The default is <b>application/json</b></li>
</ul>
<p>The content-type/serializer mapping that &quot;Dancer2::Serializer::Mutable&quot; uses is</p>

<pre>    serializer                  | content types
    ----------------------------------------------------------
    Dancer2::Serializer::YAML   | text/x-yaml, text/html
    Dancer2::Serializer::Dumper | text/x-data-dumper
    Dancer2::Serializer::JSON   | text/x-json, application/json
</pre>
<p>A different mapping can be provided via the config file. For example, the default mapping would be configured as</p>

<pre>    engines:
        serializer:
            Mutable:
                mapping:
                    'text/x-yaml'        : YAML
                    'text/html'          : YAML
                    'text/x-data-dumper' : Dumper
                    'text/x-json'        : JSON
                    'application/json'   : JSON
</pre>
<p>The keys of the mapping are the content-types to serialize, and the values the serializers to use. Serialization for &quot;YAML&quot;, &quot;Dumper&quot; and &quot;JSON&quot; are done using internal Dancer mechanisms. Any other serializer will be taken to be as Dancer2 serialization class (minus the &quot;Dancer2::Serializer::&quot; prefix) and an instance of it will be used to serialize/deserialize data. For example, adding Dancer2::Serializer::XML to the mapping would be:</p>

<pre>    engines:
        serializer:
            Mutable:
                mapping:
                    'text/x-yaml'        : YAML
                    'text/html'          : YAML
                    'text/x-data-dumper' : Dumper
                    'text/x-json'        : JSON
                    'text/xml'           : XML
</pre> <h3>INTERNAL METHODS</h3>
<p>The following methods are used internally by &quot;Dancer2&quot; and are not made accessible via the DSL.</p> <h3>serialize</h3>
<p>Serialize a data structure. The format it is serialized to is determined automatically as described above. It can be one of YAML, Dumper, JSON, defaulting to JSON if there's no clear preference from the request.</p> <h3>deserialize</h3>
<p>Deserialize the provided serialized data to a data structure. The type of serialization format depends on the request's content-type. For now, it can be one of YAML, Dumper, JSON.</p> <h3>content_type</h3>
<p>Returns the content-type that was used during the last &quot;serialize&quot; / &quot;deserialize&quot; call. <b>WARNING</b> : you must call &quot;serialize&quot; / &quot;deserialize&quot; before calling &quot;content_type&quot;. Otherwise the return value will be &quot;undef&quot;.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
