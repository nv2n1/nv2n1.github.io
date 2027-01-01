---
title: "JSON::RPC::Legacy::Client(3)"
name: "json-rpc-legacy-client"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-legacy-client/"
description: "JSON::RPC::Legacy::Client – Perl implementation of JSON-RPC client"
---

<p>JSON::RPC::Legacy::Client – Perl implementation of JSON-RPC client</p> <h2>SYNOPSIS</h2>
<pre><code>   use JSON::RPC::Legacy::Client;
   
   my $client = new JSON::RPC::Legacy::Client;
   my $url    = 'http://www.example.com/jsonrpc/API';
   
   my $callobj = {
      method  =&gt; 'sum',
      params  =&gt; [ 17, 25 ], # ex.) params =&gt; { a =&gt; 20, b =&gt; 10 } for JSON-RPC v1.1
   };
   
   my $res = $client-&gt;call($uri, $callobj);
   
   if($res) {
      if ($res-&gt;is_error) {
          print "Error : ", $res-&gt;error_message;
      }
      else {
          print $res-&gt;result;
      }
   }
   else {
      print $client-&gt;status_line;
   }
   
   
   # Easy access
   
   $client-&gt;prepare($uri, ['sum', 'echo']);
   print $client-&gt;sum(10, 23);</code></pre><h2>DESCRIPTION</h2>
<p>This is JSON-RPC Client. See &lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html&gt;.</p>
<p>Gets a perl object and convert to a JSON request data.</p>
<p>Sends the request to a server.</p>
<p>Gets a response returned by the server.</p>
<p>Converts the JSON response data to the perl object.</p> <h2>JSON::RPC::Legacy::Client</h2> <h3>METHODS</h3>
<dl> 
<dt>$client = JSON::RPC::Legacy::Client-&gt;new</dt> 
<dd>Creates new JSON::RPC::Legacy::Client object.</dd> 
<dt>$response = $client-&gt;call($uri, $procedure_object)</dt> 
<dd>Calls to $uri with $procedure_object. The request method is usually &quot;POST&quot;. If $uri has query string, method is &quot;GET&quot;. <p>About 'GET' method, see to &lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html#GetProcedureCall&gt;.</p> <p>Return value is &quot;JSON::RPC::Legacy::ReturnObject&quot;.</p> </dd> 
<dt>$client-&gt;prepare($uri, $arrayref_of_procedure)</dt> 
<dd>Allow to call methods in contents of $arrayref_of_procedure. Then you can call the prepared methods with an array reference or a list. <p>The return value is a result part of JSON::RPC::Legacy::ReturnObject.</p>  <pre>   $client-&gt;prepare($uri, ['sum', 'echo']);
   
   $res = $client-&gt;echo('foobar');  # $res is 'foobar'.
   
   $res = $client-&gt;sum(10, 20);     # sum up
   $res = $client-&gt;sum( [10, 20] ); # same as above
    </pre> <p>If you call a method which is not prepared, it will &quot;croak&quot;.</p> <p>Currently, <b>can't call any method names as same as built-in methods</b>.</p> </dd> 
<dt>version</dt> 
<dd>Sets the JSON-RPC protocol version. 1.1 by default.</dd> 
<dt>id</dt> 
<dd>Sets a request identifier. In JSON-RPC 1.1, it is optional. <p>If you set &quot;version&quot; 1.0 and don't set id, the module sets 'JSON::RPC::Legacy::Client' to it.</p> </dd> 
<dt>ua</dt> 
<dd>Setter/getter to LWP::UserAgent object.</dd> 
<dt>json</dt> 
<dd>Setter/getter to the JSON coder object. Default is JSON, likes this:  <pre>   $self-&gt;json( JSON-&gt;new-&gt;allow_nonref-&gt;utf8 );
   
   $json = $self-&gt;json;
    </pre> <p>This object serializes/deserializes JSON data. By default, returned JSON data assumes UTF-8 encoded.</p> </dd> 
<dt>status_line</dt> 
<dd>Returns status code; After &quot;call&quot; a remote procedure, the status code is set.</dd> 
<dt>create_json_coder</dt> 
<dd>(Class method) Returns a JSON de/encoder in &quot;new&quot;. You can override it to use your favorite JSON de/encoder.</dd>
</dl> <h2>JSON::RPC::Legacy::ReturnObject</h2>
<p>&quot;call&quot; method or the methods set by &quot;prepared&quot; returns this object. (The returned JSON data is decoded by the JSON coder object which was passed by the client object.)</p> <h3>METHODS</h3>
<dl> 
<dt>is_success</dt> 
<dd>If the call is successful, returns a true, otherwise a false.</dd> 
<dt>is_error</dt> 
<dd>If the call is not successful, returns a true, otherwise a false.</dd> 
<dt>error_message</dt> 
<dd>If the response contains an error message, returns it.</dd> 
<dt>result</dt> 
<dd>Returns the result part of a data structure returned by the called server.</dd> 
<dt>content</dt> 
<dd>Returns the whole data structure returned by the called server.</dd> 
<dt>jsontext</dt> 
<dd>Returns the row JSON data.</dd> 
<dt>version</dt> 
<dd>Returns the version of this response data.</dd>
</dl>  <h2>RESERVED PROCEDURE</h2>
<p>When a client call a procedure (method) name 'system.foobar', JSON::RPC::Legacy::Server look up MyApp::system::foobar.</p>
<p>&lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html#ProcedureCall&gt;</p>
<p>&lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html#ServiceDescription&gt;</p>
<p>There is JSON::RPC::Legacy::Server::system::describe for default response of 'system.describe'.</p> <h2>SEE ALSO</h2>
<p>&lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html&gt;</p>
<p>&lt;http://json-rpc.org/wiki/specification&gt;</p> <h2>AUTHOR</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2008 by Makamaka Hannyaharamitu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
