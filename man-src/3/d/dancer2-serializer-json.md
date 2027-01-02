---
title: "Dancer2::Serializer::JSON(3)"
name: "dancer2-serializer-json"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-serializer-json/"
description: "Dancer2::Serializer::JSON – Serializer for handling JSON data"
---

<p>Dancer2::Serializer::JSON – Serializer for handling JSON data</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This is a serializer engine that allows you to turn Perl data structures into JSON output and vice-versa.</p> <h2>ATTRIBUTES</h2> <h3>content_type</h3>
<p>Returns 'application/json'</p> <h2>METHODS</h2> <h3>serialize($content)</h3>
<p>Serializes a Perl data structure into a JSON string.</p> <h3>deserialize($content)</h3>
<p>Deserializes a JSON string into a Perl data structure.</p> <h2>FUNCTIONS</h2> <h3>from_json($content, \%options)</h3>
<p>This is an helper available to transform a JSON data structure to a Perl data structures.</p> <h3>to_json($content, \%options)</h3>
<p>This is an helper available to transform a Perl data structure to JSON.</p>
<p>Calling this function will <b>not</b> trigger the serialization's hooks.</p> <h3>Configuring the JSON Serializer using &quot;set engines&quot;</h3>
<p>The JSON serializer options can be configured via &quot;set engines&quot;. The most common settings are:</p>
<dl> 
<dt>allow_nonref</dt> 
<dd>Ignore non-ref scalars returned from handlers. With this set the &quot;Hello, World!&quot; handler returning a string will be dealt with properly.</dd> 
<dt>strict_utf8</dt> 
<dd>If true, invalid UTF-8 bytes in data passed to the JSON encoder will cause an error. If false (default), invalid bytes are left as-is and a warning is logged.</dd>
</dl>
<p>Note: the &quot;utf8&quot; option is forced to true internally to ensure JSON output is UTF-8 encoded bytes.</p>
<p>Set engines should be called prior to setting JSON as the serializer:</p>

<pre> set engines =&gt;
 {
     serializer =&gt;
     {
         JSON =&gt;
         {
            allow_nonref =&gt; 1
         },
     }
 };
 set serializer      =&gt; 'JSON';
 set content_type    =&gt; 'application/json';
</pre> <h3>Returning non-JSON data.</h3>
<p>Handlers can return non-JSON via &quot;send_as&quot;, which overrides the default serializer:</p>

<pre> get '/' =&gt;
 sub
 {
     send_as html =&gt;
     q{Welcome to the root of all evil...&lt;br&gt;step into my office.}
 };
</pre>
<p>Any other non-JSON returned format supported by 'send_as' can be used.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
