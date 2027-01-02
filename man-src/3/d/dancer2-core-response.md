---
title: "Dancer2::Core::Response(3)"
name: "dancer2-core-response"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-response/"
description: "Dancer2::Core::Response – Response object for Dancer2"
---

<p>Dancer2::Core::Response – Response object for Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>ATTRIBUTES</h2> <h3>is_encoded</h3>
<p>Flag to tell if the content has already been encoded.</p> <h3>is_halted</h3>
<p>Flag to tell whether or not the response should continue to be processed.</p> <h3>status</h3>
<p>The HTTP status for the response.</p> <h3>content</h3>
<p>The content for the response, stored as a string. If a reference is passed, the response will try coerce it to a string via double quote interpolation.</p> <h3>default_content_type</h3>
<p>Default mime type to use for the response Content-Type header if nothing was specified</p> <h3>charset</h3>
<p>Charset to use when encoding &quot;text/*&quot; responses. An empty value disables automatic encoding.</p> <h3>headers</h3>
<p>The attribute that store the headers in a HTTP::Headers::Fast object.</p>
<p>That attribute coerces from ArrayRef and defaults to an empty HTTP::Headers::Fast instance.</p> <h2>METHODS</h2> <h3>pass</h3>
<p>Set has_passed to true.</p> <h3><b>serializer()</b></h3>
<p>Returns the optional serializer object used to deserialize request parameters</p> <h3>halt</h3>
<p>Shortcut to halt the current response by setting the is_halted flag.</p> <h3>encode_content</h3>
<p>Encodes the stored content according to the stored content_type. If the content_type is not a text format &quot;^text&quot;, then no encoding will take place.</p>
<p>Internally, it uses the is_encoded flag to make sure that content is not encoded twice.</p>
<p>If it encodes the content, then it will return the encoded content. In all other cases it returns &quot;false&quot;.</p> <h3>new_from_plack</h3>
<p>Creates a new response object from a Plack::Response object.</p> <h3>new_from_array</h3>
<p>Creates a new response object from a PSGI arrayref.</p> <h3>to_psgi</h3>
<p>Converts the response object to a PSGI array.</p> <h3>content_type($type)</h3>
<p>A little sugar for setting or accessing the content_type of the response, via the headers.</p> <h3>redirect ($destination, $status)</h3>
<p>Sets a header in this response to give a redirect to $destination, and sets the status to $status. If $status is omitted, or false, then it defaults to a status of 302.</p> <h3>error( @args )</h3>
<pre>    $response-&gt;error( message =&gt; &quot;oops&quot; );
</pre>
<p>Creates a Dancer2::Core::Error object with the given <i>@args</i><i></i> and <i></i><b><i>throw()</i></b><i></i> it against the response object. Returns the error object.</p> <h3>serialize( $content )</h3>
<pre>    $response-&gt;serialize( $content );
</pre>
<p>Serialize and return $content with the response's serializer. set content-type accordingly.</p> <h3>header($name)</h3>
<p>Return the value of the given header, if present. If the header has multiple values, returns the list of values if called in list context, the first one if in scalar context.</p> <h3>push_header</h3>
<p>Add the header no matter if it already exists or not.</p>

<pre>    $self-&gt;push_header( 'X-Wing' =&gt; '1' );
</pre>
<p>It can also be called with multiple values to add many times the same header with different values:</p>

<pre>    $self-&gt;push_header( 'X-Wing' =&gt; 1, 2, 3 );
</pre> <h3>headers_to_array($headers)</h3>
<p>Convert the $headers to a PSGI ArrayRef.</p>
<p>If no $headers are provided, it will use the current response headers.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
