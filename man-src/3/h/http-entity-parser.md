---
title: "HTTP::Entity::Parser(3)"
name: "http-entity-parser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-entity-parser/"
description: "HTTP::Entity::Parser – PSGI compliant HTTP Entity Parser"
---

<p>HTTP::Entity::Parser – PSGI compliant HTTP Entity Parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Entity::Parser;
    my $parser = HTTP::Entity::Parser-&gt;new;
    $parser-&gt;register('application/x-www-form-urlencoded','HTTP::Entity::Parser::UrlEncoded');
    $parser-&gt;register('multipart/form-data','HTTP::Entity::Parser::MultiPart');
    $parser-&gt;register('application/json','HTTP::Entity::Parser::JSON');
    sub app {
        my $env = shift;
        my ( $params, $uploads) = $parser-&gt;parse($env);
    }</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Entity::Parser is a PSGI-compliant HTTP Entity parser. This module also is compatible with HTTP::Body. Unlike HTTP::Body, HTTP::Entity::Parser reads HTTP entities from PSGI's environment &quot;$env-&gt;{'psgi.input'}&quot; and parses it. This module supports application/x-www-form-urlencoded, multipart/form-data and application/json.</p> <h2>METHODS</h2>
<dl> 
<dt>new( buffer_length =&gt; $length:Intger)</dt> 
<dd>Create the instance.</dd>
</dl> <dl> 
<dt>buffer_length</dt> 
<dd>The buffer length that HTTP::Entity::Parser reads from psgi.input. 16384 by default.</dd>
</dl> 
<dl> 
<dt>register($content_type:String, $class:String, $opts:HashRef)</dt> 
<dd>Register parser class.  <pre>  $parser-&gt;register('application/x-www-form-urlencoded','HTTP::Entity::Parser::UrlEncoded');
  $parser-&gt;register('multipart/form-data','HTTP::Entity::Parser::MultiPart');
  $parser-&gt;register('application/json','HTTP::Entity::Parser::JSON');
    </pre> <p>If the request content_type matches the registered type, HTTP::Entity::Parser uses the registered parser class. If content_type does not match any registered type, HTTP::Entity::Parser::OctetStream is used.</p> </dd> 
<dt>parse($env:HashRef)</dt> 
<dd>parse HTTP entities from PSGI's env.  <pre>  my ( $params:ArrayRef, $uploads:ArrayRef) = $parser-&gt;parse($env);
    </pre> <p>$param is a key-value pair list.</p>  <pre>   my ( $params, $uploads) = $parser-&gt;parse($env);
   my $body_parameters = Hash::MultiValue-&gt;new(@$params);
    </pre> <p>$uploads is an ArrayRef of HashRef.</p>  <pre>   my ( $params, $uploads) = $parser-&gt;parse($env);
   warn Dumper($uploads-&gt;[0]);
   {
       &quot;name&quot; =&gt; &quot;upload&quot;, #field name
       &quot;headers&quot; =&gt; [
           &quot;Content-Type&quot; =&gt; &quot;application/octet-stream&quot;,
           &quot;Content-Disposition&quot; =&gt; &quot;form-data; name=\&quot;upload\&quot;; filename=\&quot;hello.pl\&quot;&quot;
       ],
       &quot;size&quot; =&gt; 78, #size of upload content
       &quot;filename&quot; =&gt; &quot;hello.png&quot;, #original filename in the client
       &quot;tempname&quot; =&gt; &quot;/tmp/XXXXX&quot;, # path to the temporary file where uploaded file is saved
   }
    </pre> <p>When used with Plack::Request::Upload:</p>  <pre>   my ( $params, $uploads) = $parser-&gt;parse($env);
    my $upload_hmv = Hash::MultiValue-&gt;new();
    while ( my ($k,$v) = splice @$uploads, 0, 2 ) {
        my %copy = %$v;
        $copy{headers} = HTTP::Headers::Fast-&gt;new(@{$v-&gt;{headers}});
        $upload_hmv-&gt;add($k, Plack::Request::Upload-&gt;new(%copy));
    }
    </pre> </dd>
</dl> <h2>PARSERS</h2>
<dl> 
<dt>OctetStream</dt> 
<dd>Default parser, This parser does not parse entity, always return empty list.</dd> 
<dt>UrlEncoded</dt> 
<dd>For &quot;application/x-www-form-urlencoded&quot;. It is used for HTTP POST without file upload</dd> 
<dt>MultiPart</dt> 
<dd>For &quot;multipart/form-data&quot;. It is used for HTTP POST contains file upload. <p>MultiPart parser use HTTP::MultiPartParser.</p> </dd> 
<dt>JSON</dt> 
<dd>For &quot;application/json&quot;. This parser decodes JSON body automatically. <p>It is convenient to use with Ajax forms.</p> </dd>
</dl> <h2>WHAT'S DIFFERENT FROM HTTP::Body</h2>
<p>HTTP::Entity::Parser accept PSGI's env and read body from it.</p>
<p>HTTP::Entity::Parser is able to choose parsers by the instance, HTTP::Body requires to modify global variables.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>HTTP::Body</dt> 
 
<dt>HTTP::MultiPartParser</dt> 
 
<dt>Plack::Request</dt> 
 
<dt>WWW::Form::UrlEncoded</dt> 
<dd>HTTP::Entity::Parser uses this for parse application/x-www-form-urlencoded</dd>
</dl> <h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo@gmail.com&gt;</p>
<p>Tokuhiro Matsuno &lt;tokuhirom@gmail.com&gt;</p>
<p>This module is based on tokuhirom's code, see &lt;https://github.com/plack/Plack/pull/434&gt;</p>
