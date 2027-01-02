---
title: "Catalyst::Engine(3)"
name: "catalyst-engine"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-engine/"
description: "Catalyst::Engine – The Catalyst Engine"
---

<p>Catalyst::Engine – The Catalyst Engine</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst.</code></pre> <h2>METHODS</h2> <h3>$self-&gt;finalize_body($c)</h3>
<p>Finalize body. Prints the response output as blocking stream if it looks like a filehandle, otherwise write it out all in one go. If there is no body in the response, we assume you are handling it 'manually', such as for nonblocking style or asynchronous streaming responses. You do this by calling &quot;write&quot; several times (which sends HTTP headers if needed) or you close over &quot;$response-&gt;write_fh&quot;.</p>
<p>See &quot;write&quot; in Catalyst::Response and &quot;write_fh&quot; in Catalyst::Response for more.</p> <h3>$self-&gt;finalize_cookies($c)</h3>
<p>Create CGI::Simple::Cookie objects from $c-&gt;res-&gt;cookies, and set them as response headers.</p> <h3>$self-&gt;finalize_error($c)</h3>
<p>Output an appropriate error message. Called if there's an error in $c after the dispatch has finished. Will output debug messages if Catalyst is in debug mode, or a `please come back later` message otherwise.</p> <h3>$self-&gt;finalize_headers($c)</h3>
<p>Allows engines to write headers to response</p> <h3>$self-&gt;finalize_uploads($c)</h3>
<p>Clean up after uploads, deleting temp files.</p> <h3>$self-&gt;prepare_body($c)</h3>
<p>sets up the Catalyst::Request object body using HTTP::Body</p> <h3>$self-&gt;prepare_body_chunk($c)</h3>
<p>Add a chunk to the request body.</p> <h3>$self-&gt;prepare_body_parameters($c)</h3>
<p>Sets up parameters from body.</p> <h3>$self-&gt;prepare_parameters($c)</h3>
<p>Sets up parameters from query and post parameters. If parameters have already been set up will clear existing parameters and set up again.</p> <h3>$self-&gt;prepare_path($c)</h3>
<p>abstract method, implemented by engines.</p> <h3>$self-&gt;prepare_request($c)</h3> <h3>$self-&gt;prepare_query_parameters($c)</h3>
<p>process the query string and extract query parameters.</p> <h3>$self-&gt;prepare_read($c)</h3>
<p>Prepare to read by initializing the Content-Length from headers.</p> <h3>$self-&gt;prepare_request(@arguments)</h3>
<p>Populate the context object from the request object.</p> <h3>$self-&gt;prepare_uploads($c)</h3> <h3>$self-&gt;write($c, $buffer)</h3>
<p>Writes the buffer to the client.</p> <h3>$self-&gt;unencoded_write($c, $buffer)</h3>
<p>Writes the buffer to the client without encoding. Necessary for already encoded buffers. Used when a $c-&gt;write has been done followed by $c-&gt;res-&gt;body.</p> <h3>$self-&gt;read($c, [$maxlength])</h3>
<p>Reads from the input stream by calling &quot;$self-&gt;read_chunk&quot;.</p>
<p>Maintains the read_length and read_position counters as data is read.</p> <h3>$self-&gt;read_chunk($c, \$buffer, $length)</h3>
<p>Each engine implements read_chunk as its preferred way of reading a chunk of data. Returns the number of bytes read. A return of 0 indicates that there is no more data to be read.</p> <h3>$self-&gt;run($app, $server)</h3>
<p>Start the engine. Builds a PSGI application and calls the run method on the server passed in, which then causes the engine to loop, handling requests..</p> <h3>build_psgi_app ($app, @args)</h3>
<p>Builds and returns a PSGI application closure. (Raw, not wrapped in middleware)</p> <h3>$self-&gt;unescape_uri($uri)</h3>
<p>Unescapes a given URI using the most efficient method available. Engines such as Apache may implement this using Apache's C-based modules, for example.</p> <h3>$self-&gt;finalize_output</h3>
<p>&lt;obsolete&gt;, see finalize_body</p> <h3>$self-&gt;env</h3>
<p>Hash containing environment variables including many special variables inserted by WWW server - like SERVER_*, REMOTE_*, HTTP_* ...</p>
<p>Before accessing environment variables consider whether the same information is not directly available via Catalyst objects $c-&gt;request, $c-&gt;engine ...</p>
<p>BEWARE: If you really need to access some environment variable from your Catalyst application you should use $c-&gt;engine-&gt;env-&gt;{VARNAME} instead of $ENV{VARNAME}, as in some environments the %ENV hash does not contain what you would expect.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
