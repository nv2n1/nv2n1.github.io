---
title: "Net::Async::FastCGI::Request(3)"
name: "net-async-fastcgi-request"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-fastcgi-request/"
description: "\"Net::Async::FastCGI::Request\" – a single active FastCGI request"
---

<p>&quot;Net::Async::FastCGI::Request&quot; – a single active FastCGI request</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Async::FastCGI;
   use IO::Async::Loop;
   my $fcgi = Net::Async::FastCGI-&gt;new(
      on_request =&gt; sub {
         my ( $fcgi, $req ) = @_;
         my $path = $req-&gt;param( "PATH_INFO" );
         $req-&gt;print_stdout( "Status: 200 OK\r\n" .
                             "Content-type: text/plain\r\n" .
                             "\r\n" .
                             "You requested $path" );
         $req-&gt;finish();
      }
   );
   my $loop = IO::Async::Loop-&gt;new();
   $loop-&gt;add( $fcgi );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Instances of this object class represent individual requests received from the webserver that are currently in-progress, and have not yet been completed. When given to the controlling program, each request will already have its parameters (and, on servers without stdin streaming enabled, its STDIN data). The program can then write response data to the STDOUT stream, messages to the STDERR stream, and eventually finish it.</p>
<p>This module would not be used directly by a program using &quot;Net::Async::FastCGI&quot;, but rather, objects in this class are passed into the &quot;on_request&quot; event of the containing &quot;Net::Async::FastCGI&quot; object.</p> <h2>METHODS</h2> <h3>params</h3>
<pre>   $hashref = $req-&gt;params;
</pre>
<p>This method returns a reference to a hash containing a copy of the request parameters that had been sent by the webserver as part of the request.</p> <h3>param</h3>
<pre>   $p = $req-&gt;param( $key );
</pre>
<p>This method returns the value of a single request parameter, or &quot;undef&quot; if no such key exists.</p> <h3>method</h3>
<pre>   $method = $req-&gt;method;
</pre>
<p>Returns the value of the &quot;REQUEST_METHOD&quot; parameter, or &quot;GET&quot; if there is no value set for it.</p> <h3>script_name</h3>
<pre>   $script_name = $req-&gt;script_name;
</pre>
<p>Returns the value of the &quot;SCRIPT_NAME&quot; parameter.</p> <h3>path_info</h3>
<pre>   $path_info = $req-&gt;path_info;
</pre>
<p>Returns the value of the &quot;PATH_INFO&quot; parameter.</p> <h3>path</h3>
<pre>   $path = $req-&gt;path;
</pre>
<p>Returns the full request path by reconstructing it from &quot;script_name&quot; and &quot;path_info&quot;.</p> <h3>query_string</h3>
<pre>   $query_string = $req-&gt;query_string;
</pre>
<p>Returns the value of the &quot;QUERY_STRING&quot; parameter.</p> <h3>protocol</h3>
<pre>   $protocol = $req-&gt;protocol;
</pre>
<p>Returns the value of the &quot;SERVER_PROTOCOL&quot; parameter.</p> <h3>set_encoding</h3>
<pre>   $req-&gt;set_encoding( $encoding );
</pre>
<p>Sets the character encoding used by the request's STDIN, STDOUT and STDERR streams. This method may be called at any time to change the encoding in effect, which will be used the next time &quot;read_stdin_line&quot;, &quot;read_stdin&quot;, &quot;print_stdout&quot; or &quot;print_stderr&quot; are called. This encoding will remain in effect until changed again. The encoding of a new request is determined by the &quot;default_encoding&quot; parameter of the containing &quot;Net::Async::FastCGI&quot; object. If the value &quot;undef&quot; is passed, the encoding will be removed, and the above methods will work directly on bytes instead of encoded strings.</p> <h3>read_stdin_line</h3>
<pre>   $line = $req-&gt;read_stdin_line;
</pre>
<p>This method works similarly to the &quot;&lt;HANDLE&gt;&quot; operator. If at least one line of data is available then it is returned, including the linefeed, and removed from the buffer. If not, then any remaining partial line is returned and removed from the buffer. If no data is available any more, then &quot;undef&quot; is returned instead.</p> <h3>read_stdin</h3>
<pre>   $data = $req-&gt;read_stdin( $size );
</pre>
<p>This method works similarly to the read(HANDLE) function. It returns the next block of up to $size bytes from the STDIN buffer. If no data is available any more, then &quot;undef&quot; is returned instead. If $size is not defined, then it will return all the available data.</p> <h3>set_on_stdin_read</h3>
<pre>   $req-&gt;set_on_stdin_read( $on_stdin_read );
      $again = $on_stdin_read-&gt;( $req, $buffref, $eof );
</pre>
<p><i>Since version 0.26.</i></p>
<p>Only valid on requests on servers with stdin streaming enabled.</p>
<p>This method should be called as part of the &quot;on_request&quot; event on the server, to set the callback function to invoke when new data is provided to the stdin stream for this request.</p>
<p>The callback function is invoked in a similar style to the &quot;on_read&quot; event handler of an IO::Async::Stream. It is passed the request itself, along with a SCALAR reference to the buffer containing the stdin data, and a boolean indicating if the end of stdin data has been reached.</p>
<p>It should inspect this buffer and remove some prefix of it that it wishes to consume. Any remaining content will be present on the next call. If it returns a true value, the callback will be invoked again immediately, to consume more data. This continues until there is no more data left, or it returns false.</p> <h3>print_stdout</h3>
<pre>   $req-&gt;print_stdout( $data );
</pre>
<p>This method appends the given data to the STDOUT stream of the FastCGI request, sending it to the webserver to be sent to the client.</p> <h3>print_stderr</h3>
<pre>   $req-&gt;print_stderr( $data );
</pre>
<p>This method appends the given data to the STDERR stream of the FastCGI request, sending it to the webserver.</p> <h3>stream_stdout_then_finish</h3>
<pre>   $req-&gt;stream_stdout_then_finish( $readfn, $exitcode );
</pre>
<p>This method installs a callback for streaming data to the STDOUT stream. Whenever the output stream is otherwise-idle, the function will be called to generate some more data to output. When this function returns &quot;undef&quot; it indicates the end of the stream, and the request will be finished with the given exit code.</p>
<p>If this method is used, then care should be taken to ensure that the number of bytes written to the server matches the number that was claimed in the &quot;Content-Length&quot;, if such was provided. This logic should be performed by the containing application; &quot;Net::Async::FastCGI&quot; will not track it.</p> <h3>stdin</h3>
<pre>   $stdin = $req-&gt;stdin;
</pre>
<p>Returns an IO handle representing the request's STDIN buffer. This may be read from using the &quot;read&quot; or &quot;readline&quot; functions or the &quot;&lt;$stdin&gt;&quot; operator.</p>
<p>Note that this will be a tied IO handle, it will not be useable directly as an OS-level filehandle.</p> <h3>stdout</h3> <h3>stderr</h3>
<pre>   $stdout = $req-&gt;stdout;
   $stderr = $req-&gt;stderr;
</pre>
<p>Returns an IO handle representing the request's STDOUT or STDERR streams respectively. These may written to using &quot;print&quot;, &quot;printf&quot;, &quot;say&quot;, etc..</p>
<p>Note that these will be tied IO handles, they will not be useable directly as an OS-level filehandle.</p> <h3>finish</h3>
<pre>   $req-&gt;finish( $exitcode );
</pre>
<p>When the request has been dealt with, this method should be called to indicate to the webserver that it is finished. After calling this method, no more data may be appended to the STDOUT stream. At some point after calling this method, the request object will be removed from the containing &quot;Net::Async::FastCGI&quot; object, once all the buffered outbound data has been sent.</p>
<p>If present, $exitcode should indicate the numeric status code to send to the webserver. If absent, a value of 0 is presumed.</p> <h3>stdout_with_close</h3>
<pre>   $stdout = $req-&gt;stdout_with_close;
</pre>
<p>Similar to the &quot;stdout&quot; method, except that when the &quot;close&quot; method is called on the returned filehandle, the request will be finished by calling &quot;finish&quot;.</p> <h3>is_aborted</h3>
<pre>   $req-&gt;is_aborted;
</pre>
<p>Returns true if the webserver has already closed the control connection. No further work on this request is necessary, as it will be discarded.</p>
<p>It is not required to call this method; if the request is aborted then any output will be discarded. It may however be useful to call just before expensive operations, in case effort can be avoided if it would otherwise be wasted.</p> <h2>HTTP::Request/Response Interface</h2>
<p>The following pair of methods form an interface that allows the request to be used as a source of HTTP::Request objects, responding to them by sending HTTP::Response objects. This may be useful to fit it in to existing code that already uses these.</p> <h3>as_http_request</h3>
<pre>   $http_req = $req-&gt;as_http_request;
</pre>
<p>Returns a new &quot;HTTP::Request&quot; object that gives a reasonable approximation to the request. Because the webserver has translated the original HTTP request into FastCGI parameters, this may not be a perfect recreation of the request as received by the webserver.</p> <h3>send_http_response</h3>
<pre>   $req-&gt;send_http_response( $resp );
</pre>
<p>Sends the given &quot;HTTP::Response&quot; object as the response to this request. The status, headers and content are all written out to the request's STDOUT stream and then the request is finished with 0 as the exit code.</p> <h2>EXAMPLES</h2> <h3>Streaming A File</h3>
<p>To serve contents of files on disk, it may be more efficient to use &quot;stream_stdout_then_finish&quot;:</p>

<pre>   use Net::Async::FastCGI;
   use IO::Async::Loop;
   my $fcgi = Net::Async::FastCGI-&gt;new(
      on_request =&gt; sub {
         my ( $fcgi, $req ) = @_;
         open( my $file, &quot;&lt;&quot;, &quot;/path/to/file&quot; );
         $req-&gt;print_stdout( &quot;Status: 200 OK\r\n&quot; .
                             &quot;Content-type: application/octet-stream\r\n&quot; .
                             &quot;\r\n&quot; );
         $req-&gt;stream_stdout_then_finish(
            sub { read( $file, my $buffer, 8192 ) or return undef; return $buffer },
            0
         );
      }
   my $loop = IO::Async::Loop-&gt;new();
   $loop-&gt;add( $fcgi );
   $loop-&gt;run;
</pre>
<p>It may be more efficient again to instead use the &quot;X-Sendfile&quot; feature of certain webservers, which allows the webserver itself to serve the file efficiently. See your webserver's documentation for more detail.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
