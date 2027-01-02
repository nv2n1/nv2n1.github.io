---
title: "Dancer::Request(3)"
name: "dancer-request"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-request/"
description: "Dancer::Request – interface for accessing incoming requests"
---

<p>Dancer::Request – interface for accessing incoming requests</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This class implements a common interface for accessing incoming requests in a Dancer application.</p>
<p>In a route handler, the current request object can be accessed by the &quot;request&quot; method, like in the following example:</p>

<pre>    get '/foo' =&gt; sub {
        request-&gt;params; # request, params parsed as a hash ref
        request-&gt;body; # returns the request body, unparsed
        request-&gt;path; # the path requested by the client
        # ...
    };
</pre>
<p>A route handler should not read the environment by itself, but should instead use the current request object.</p> <h2>PUBLIC INTERFACE</h2> <h3><b>new()</b></h3>
<p>The constructor of the class, used internally by Dancer's core to create request objects.</p>
<p>It uses the environment hash table given to build the request object:</p>

<pre>    Dancer::Request-&gt;new(env =&gt; \%ENV);
</pre>
<p>It also accepts the &quot;is_forward&quot; boolean flag, if the new request object is the result of a forward.</p> <h3><b>init()</b></h3>
<p>Used internally to define some default values and parse parameters.</p> <h3>new_for_request($method, $path, $params, $body, $headers)</h3>
<p>An alternate constructor convenient for test scripts which creates a request object with the arguments given.</p> <h3>forward($request, $new_location)</h3>
<p>Create a new request which is a clone of the current one, apart from the path location, which points instead to the new location. This is used internally to chain requests using the forward keyword.</p>
<p>Note that the new location should be a hash reference. Only one key is required, the &quot;to_url&quot;, that should point to the URL that forward will use. Optional values are the key &quot;params&quot; to a hash of parameters to be added to the current request parameters, and the key &quot;options&quot; that points to a hash of options about the redirect (for instance, &quot;method&quot; pointing to a new request method).</p> <h3>is_forward</h3>
<p>Flag that will be set to true if the request has been forwarded.</p> <h3><b>to_string()</b></h3>
<p>Return a string representing the request object (eg: &quot;GET /some/path&quot;)</p> <h3><b>method()</b></h3>
<p>Return the HTTP method used by the client to access the application.</p>
<p>While this method returns the method string as provided by the environment, it's better to use one of the following boolean accessors if you want to inspect the requested method.</p> <h3><b>address()</b></h3>
<p>Return the IP address of the client.</p> <h3><b>remote_host()</b></h3>
<p>Return the remote host of the client. This only works with web servers configured to do a reverse DNS lookup on the client's IP address.</p> <h3><b>protocol()</b></h3>
<p>Return the protocol (HTTP/1.0 or HTTP/1.1) used for the request.</p> <h3><b>port()</b></h3>
<p>Return the port of the server.</p> <h3><b>uri()</b></h3>
<p>An alias to <b>request_uri()</b></p> <h3><b>request_uri()</b></h3>
<p>Return the raw, undecoded request URI path.</p> <h3><b>user()</b></h3>
<p>Return remote user if defined.</p> <h3><b>script_name()</b></h3>
<p>Return script_name from the environment.</p> <h3><b>scheme()</b></h3>
<p>Return the scheme of the request</p> <h3><b>secure()</b></h3>
<p>Return true of false, indicating whether the connection is secure</p> <h3><b>is_get()</b></h3>
<p>Return true if the method requested by the client is 'GET'</p> <h3><b>is_head()</b></h3>
<p>Return true if the method requested by the client is 'HEAD'</p> <h3><b>is_patch()</b></h3>
<p>Return true if the method requested by the client is 'PATCH'</p> <h3><b>is_post()</b></h3>
<p>Return true if the method requested by the client is 'POST'</p> <h3><b>is_put()</b></h3>
<p>Return true if the method requested by the client is 'PUT'</p> <h3><b>is_delete()</b></h3>
<p>Return true if the method requested by the client is 'DELETE'</p> <h3><b>path()</b></h3>
<p>Return the path requested by the client.</p> <h3><b>base()</b></h3>
<p>Returns an absolute URI for the base of the application. Returns a URI object (which stringifies to the URL, as you'd expect).</p> <h3><b>uri_base()</b></h3>
<p>Same thing as &quot;base&quot; above, except it removes the last trailing slash in the path if it is the only path.</p>
<p>This means that if your base is <i>http://myserver/</i>, &quot;uri_base&quot; will return <i>http://myserver</i> (notice no trailing slash). This is considered very useful when using templates to do the following thing:</p>

<pre>    &lt;link rel=&quot;stylesheet&quot; href=&quot;&lt;% request.uri_base %&gt;/css/style.css&quot; /&gt;
</pre> <h3>uri_for(path, params)</h3>
<p>Constructs a URI from the base and the passed path. If params (hashref) is supplied, these are added to the query string of the uri. If the base is &quot;http://localhost:5000/foo&quot;, &quot;request-&gt;uri_for('/bar', { baz =&gt; 'baz' })&quot; would return &quot;http://localhost:5000/foo/bar?baz=baz&quot;. Returns a URI object (which stringifies to the URL, as you'd expect).</p> <h3>params($source)</h3>
<p>Called in scalar context, returns a hashref of params, either from the specified source (see below for more info on that) or merging all sources.</p>
<p>So, you can use, for instance:</p>

<pre>    my $foo = params-&gt;{foo}
</pre>
<p>If called in list context, returns a list of key =&gt; value pairs, so you could use:</p>

<pre>    my %allparams = params;
</pre>
<p>If the incoming form data contains multiple values for the same key, they will be returned as an arrayref.</p>
<p><i>Fetching only params from a given source</i></p>
<p>If a required source isn't specified, a mixed hashref (or list of key value pairs, in list context) will be returned; this will contain params from all sources (route, query, body).</p>
<p>In practical terms, this means that if the param &quot;foo&quot; is passed both on the querystring and in a POST body, you can only access one of them.</p>
<p>If you want to see only params from a given source, you can say so by passing the $source param to params():</p>

<pre>    my %querystring_params = params('query');
    my %route_params       = params('route');
    my %post_params        = params('body');
</pre>
<p>If source equals &quot;route&quot;, then only params parsed from the route pattern are returned.</p>
<p>If source equals &quot;query&quot;, then only params parsed from the query string are returned.</p>
<p>If source equals &quot;body&quot;, then only params sent in the request body will be returned.</p>
<p>If another value is given for $source, then an exception is triggered.</p> <h3>Vars</h3>
<p>Alias to the &quot;params&quot; accessor, for backward-compatibility with &quot;CGI&quot; interface.</p> <h3>request_method</h3>
<p>Alias to the &quot;method&quot; accessor, for backward-compatibility with &quot;CGI&quot; interface.</p> <h3>input_handle</h3>
<p>Alias to the PSGI input handle (&quot;&lt;request-&gt;env-&gt;{psgi.input}&gt;&quot;)</p> <h3><b>content_type()</b></h3>
<p>Return the content type of the request.</p> <h3><b>content_length()</b></h3>
<p>Return the content length of the request.</p> <h3>header($name)</h3>
<p>Return the value of the given header, if present. If the header has multiple values, return a list with its values if called in list context, or the first one if called in scalar context.</p> <h3><b>headers()</b></h3>
<p>Returns the HTTP::Header object used to store all the headers.</p> <h3><b>body()</b></h3>
<p>Return the raw body of the request, unparsed.</p>
<p>NOTE: the behaviour of this keyword has changed. Originally, the entire raw request body was kept in RAM for this accessor, but that's not ideal if you handle large requests (file uploads, etc), so in 1.3143 that was ditched, and the body accessor replaced by a convenience method which would get the temp file handle that HTTP::Body uses, read it for you and return the content, so that if you did want the raw body, it was there. However, HTTP::Body only creates a temp file for certain types of request, leading to unpredictable behaviour and confusion - see issue #1140.</p>
<p>So, handling of the raw request body is now controlled by a configuration setting, raw_request_body_in_ram, which controls whether or not the raw request body will be kept in RAM when it's parsed; if this is set to a false value, then <i>the body accessor will not return anything</i>, giving you lower memory usage, at the cost of not having access to the raw (unparsed) request body.</p> <h3><b>is_ajax()</b></h3>
<p>Return true if the value of the header &quot;X-Requested-With&quot; is XMLHttpRequest.</p> <h3><b>env()</b></h3>
<p>Return the current environment as a hashref.</p>
<p>Note that a request's environment is not always reflected by the global variable %ENV (e.g., when running via Plack::Handler::FCGI). In consequence, it is recommended to always rely on the values returned by env(), and not to access %ENV directly.</p> <h3><b>uploads()</b></h3>
<p>Returns a reference to a hash containing uploads. Values can be either a Dancer::Request::Upload object, or an arrayref of Dancer::Request::Upload objects.</p>
<p>You should probably use the upload($name) accessor instead of manually accessing the &quot;uploads&quot; hash table.</p> <h3>upload($name)</h3>
<p>Context-aware accessor for uploads. It's a wrapper around an access to the hash table provided by uploads(). It looks at the calling context and returns a corresponding value.</p>
<p>If you have many file uploads under the same name, and call upload('name') in an array context, the accessor will unroll the ARRAY ref for you:</p>

<pre>    my @uploads = request-&gt;upload('many_uploads'); # OK
</pre>
<p>Whereas with a manual access to the hash table, you'll end up with one element in @uploads, being the ARRAY ref:</p>

<pre>    my @uploads = request-&gt;uploads-&gt;{'many_uploads'}; # $uploads[0]: ARRAY(0xXXXXX)
</pre>
<p>That is why this accessor should be used instead of a manual access to &quot;uploads&quot;.</p> <h2>Values</h2>
<p>Given a request to http://perldancer.org:5000/request-methods?a=1 these are the values returned by the various request-&gt; method calls:</p>

<pre>  base         http://perldancer.org:5000/
  host         perldancer.org
  uri_base     http://perldancer.org:5000
  uri          /request-methods?a=1
  request_uri  /request-methods?a=1
  path         /request-methods
  path_info    /request-methods
  method       GET
  port         5000
  protocol     HTTP/1.1
  scheme       http
</pre> <h2>HTTP environment variables</h2>
<p>All HTTP environment variables that are in %ENV will be provided in the Dancer::Request object through specific accessors, here are those supported:</p>
<dl> 
<dt>&quot;accept&quot;</dt> 
 
<dt>&quot;accept_charset&quot;</dt> 
 
<dt>&quot;accept_encoding&quot;</dt> 
 
<dt>&quot;accept_language&quot;</dt> 
 
<dt>&quot;accept_type&quot;</dt> 
 
<dt>&quot;agent&quot; (alias for &quot;user_agent&quot;)</dt> 
 
<dt>&quot;connection&quot;</dt> 
 
<dt>&quot;forwarded_for_address&quot;</dt> 
<dd>Looks for HTTP_X_FORWARDED_FOR if X_FORWARDED_FOR is not there.</dd> 
<dt>&quot;forwarded_protocol&quot;</dt> 
 
<dt>&quot;forwarded_host&quot;</dt> 
 
<dt>&quot;host&quot;</dt> 
<dd>If you app is on a non-standard port, you can expect this to return the hostname and port, e.g. &quot;example.com:5000&quot;.</dd> 
<dt>&quot;keep_alive&quot;</dt> 
 
<dt>&quot;path_info&quot;</dt> 
 
<dt>&quot;referer&quot;</dt> 
 
<dt>&quot;remote_address&quot;</dt> 
 
<dt>&quot;request_base&quot;</dt> 
 
<dt>&quot;user_agent&quot;</dt> 

</dl> <h2>AUTHORS</h2>
<p>This module has been written by Alexis Sukrieh and was mostly inspired by Plack::Request, written by Tatsuiko Miyagawa.</p>
<p>Tatsuiko Miyagawa also gave a hand for the PSGI interface.</p> <h2>LICENCE</h2>
<p>This module is released under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Dancer</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
