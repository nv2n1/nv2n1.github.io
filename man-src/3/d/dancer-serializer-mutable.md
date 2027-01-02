---
title: "Dancer::Serializer::Mutable(3)"
name: "dancer-serializer-mutable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-serializer-mutable/"
description: "Dancer::Serializer::Mutable – Serialize and deserialize content using the appropriate HTTP header"
---

<p>Dancer::Serializer::Mutable – Serialize and deserialize content using the appropriate HTTP header</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    # in config.yml
    serializer: Mutable
    # in the app
    put '/something' =&gt; sub {
        # deserialized from request
        my $name = param( 'name' );
        
        ...
        # will be serialized to the most 
        # fitting format
        return { message =&gt; "user $name added" };
    };</code></pre><h2>DESCRIPTION</h2>
<p>This serializer will try find the best (de)serializer for a given request. For this, it will pick the first content type found from the following list and use its related serializer.</p>
<ul> <li>The <b>content_type</b> from the request headers</li> <li>the <b>content_type</b> parameter from the URL</li> <li>the <b>accept</b> from the request headers</li> <li>The default is <b>application/json</b></li>
</ul>
<p>The content-type/serializer mapping that &quot;Dancer::Serializer::Mutable&quot; uses is</p>

<pre>    serializer               | content types
    ----------------------------------------------------------
    Dancer::Serializer::YAML | text/x-yaml, text/html
    Dancer::Serializer::XML  | text/xml
    Dancer::Serializer::JSON | text/x-json, application/json
</pre> <h2>EXPORTABLE FUNCTIONS</h2> <h3>template_or_serialize( $template, $data, $options )</h3>
<p>For instances where you want to render a template for normal browser requests, and return serialized content for AJAX calls.</p>
<p>If the requested content-type is <i>text/html</i>, &quot;template_or_serialize&quot; returns the rendered template, else it returns <i>$data</i><i></i> unmodified (which will then be serialized as usual).</p>
<p>&quot;template_or_serialize&quot; is not exported by default.</p>

<pre>    use Dancer::Serializer::Mutable qw/ template_or_serialize /;
    get '/greetings' =&gt; sub {
        ...;
        return template_or_serialize 'greetings' =&gt; {
            title =&gt; $title,
            name  =&gt; $name,
        };
    };
</pre> <h3>INTERNAL METHODS</h3>
<p>The following methods are used internally by &quot;Dancer&quot; and are not made accessible via the DSL.</p> <h3>serialize</h3>
<p>Serialize a data structure. The format it is serialized to is determined automatically as described above. It can be one of YAML, XML, JSON, defaulting to JSON if there's no clear preference from the request.</p> <h3>deserialize</h3>
<p>Deserialize the provided serialized data to a data structure. The type of serialization format depends on the request's content-type. For now, it can be one of YAML, XML, JSON.</p> <h3>content_type</h3>
<p>Returns the content-type that was used during the last &quot;serialize&quot; / &quot;deserialize&quot; call. <b>WARNING</b> : you must call &quot;serialize&quot; / &quot;deserialize&quot; before calling &quot;content_type&quot;. Otherwise the return value will be &quot;undef&quot;.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
