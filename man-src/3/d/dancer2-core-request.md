---
title: "Dancer2::Core::Request(3)"
name: "dancer2-core-request"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-request/"
description: "Dancer2::Core::Request – Interface for accessing incoming requests"
---

<p>Dancer2::Core::Request – Interface for accessing incoming requests</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<p>In a route handler, the current request object can be accessed by the "request" keyword:</p><pre><code>    get '/foo' =&gt; sub {
        request-&gt;params; # request, params parsed as a hash ref
        request-&gt;body;   # returns the request body, unparsed
        request-&gt;path;   # the path requested by the client
        # ...
    };</code></pre><h2>DESCRIPTION</h2>
<p>An object representing a Dancer2 request. It aims to provide a proper interface to anything you might need from a web request.</p> <h2>METHODS</h2> <h3>address</h3>
<p>Return the IP address of the client.</p> <h3>base</h3>
<p>Returns an absolute URI for the base of the application. Returns a URI object (which stringifies to the URL, as you'd expect).</p> <h3>body_parameters</h3>
<p>Returns a Hash::MultiValue object representing the POST parameters.</p> <h3>body</h3>
<p>Return the raw body of the request, unparsed.</p>
<p>If you need to access the body of the request, you have to use this accessor and should not try to read &quot;psgi.input&quot; by hand. &quot;Dancer2::Core::Request&quot; already did it for you and kept the raw body untouched in there.</p> <h3>body_data</h3>
<p>Returns the body of the request in data form, making it possible to distinguish between &quot;body_parameters&quot;, a representation of the request parameters (Hash::MultiValue) and other forms of content.</p>
<p>If a serializer is set, this is the deserialized request body. Otherwise this is the decoded body parameters (if any), or the body content itself.</p> <h3>content</h3>
<p>Returns the undecoded byte string POST body.</p> <h3>cookies</h3>
<p>Returns a reference to a hash containing cookies, where the keys are the names of the cookies and values are Dancer2::Core::Cookie objects.</p> <h3>data</h3>
<p>If the application has a serializer and if the request has serialized content, returns the deserialized structure as a hashref.</p> <h3>dispatch_path</h3>
<p>Alias for path. Deprecated.</p> <h3>env</h3>
<p>Return the current PSGI environment hash reference.</p> <h3>header($name)</h3>
<p>Return the value of the given header, if present. If the header has multiple values, returns an the list of values if called in list context, the first one in scalar.</p> <h3>headers</h3>
<p>Returns either an HTTP::Headers or an HTTP::Headers::Fast object representing the headers.</p> <h3>id</h3>
<p>The ID of the request. This allows you to trace a specific request in loggers, per the string created using &quot;to_string&quot;.</p>
<p>The ID of the request is essentially the number of requests run in the current class.</p> <h3>input</h3>
<p>Alias to &quot;input_handle&quot; method below.</p> <h3>input_handle</h3>
<p>Alias to the PSGI input handle (&quot;request-&gt;env-&gt;{'psgi.input'}&quot;)</p> <h3>is_ajax</h3>
<p>Return true if the value of the header &quot;X-Requested-With&quot; is &quot;XMLHttpRequest&quot;.</p> <h3>is_delete</h3>
<p>Return true if the method requested by the client is 'DELETE'</p> <h3>is_get</h3>
<p>Return true if the method requested by the client is 'GET'</p> <h3>is_head</h3>
<p>Return true if the method requested by the client is 'HEAD'</p> <h3>is_post</h3>
<p>Return true if the method requested by the client is 'POST'</p> <h3>is_put</h3>
<p>Return true if the method requested by the client is 'PUT'</p> <h3>is_options</h3>
<p>Return true if the method requested by the client is 'OPTIONS'</p> <h3>logger</h3>
<p>Returns the &quot;psgix.logger&quot; code reference, if exists.</p> <h3>method</h3>
<p>Return the HTTP method used by the client to access the application.</p>
<p>While this method returns the method string as provided by the environment, it's better to use one of the following boolean accessors if you want to inspect the requested method.</p> <h3>new</h3>
<p>The constructor of the class, used internally by Dancer2's core to create request objects.</p>
<p>It uses the environment hash table given to build the request object:</p>

<pre>    Dancer2::Core::Request-&gt;new( env =&gt; $env );
</pre>
<p>There are two additional parameters for instantiation:</p>
<ul> <li>serializer <p>A serializer object to work with when reading the request body.</p> </li> <li>body_params <p>Provide body parameters.</p> <p>Used internally when we need to avoid parsing the body again.</p> </li>
</ul> <h3>param($key)</h3>
<p>Calls the &quot;params&quot; method below and fetches the key provided.</p> <h3>params($source)</h3>
<p>Called in scalar context, returns a hashref of params, either from the specified source (see below for more info on that) or merging all sources.</p>
<p>So, you can use, for instance:</p>

<pre>    my $foo = params-&gt;{foo}
</pre>
<p>If called in list context, returns a list of key and value pairs, so you could use:</p>

<pre>    my %allparams = params;
</pre>
<p>Parameters are merged in the following order: query, body, route - i.e. route parameters have the highest priority:</p>

<pre>    POST /hello/Ruth?name=Quentin
    name=Bobbie
    post '/hello/:name' =&gt; sub {
        return &quot;Hello, &quot; . route_parameters-&gt;get('name') . &quot;!&quot;; # returns Ruth
        return &quot;Hello, &quot; . query_parameters-&gt;get('name') . &quot;!&quot;; # returns Quentin
        return &quot;Hello, &quot; . body_parameters-&gt;get('name') . &quot;!&quot;;  # returns Bobbie
        return &quot;Hello, &quot; . param('name') . &quot;!&quot;;                 # returns Ruth
    };
</pre>
<p>The &quot;query_parameters&quot;, &quot;route_parameters&quot;, and &quot;body_parameters&quot; keywords provide a Hash::MultiValue result from the three different parameters. We recommend using these rather than &quot;params&quot;, because of the potential for unintentional behaviour - consider the following request and route handler:</p>

<pre>    POST /artist/104/new-song
    name=Careless Dancing
    post '/artist/:id/new-song' =&gt; sub {
      find_artist(param('id'))-&gt;create_song(params);
      # oops! we just passed id into create_song,
      # but we probably only intended to pass name
      find_artist(param('id'))-&gt;create_song(body_parameters);
    };
    POST /artist/104/join-band
    id=4
    name=Dancing Misfits
    post '/artist/:id/new-song' =&gt; sub {
      find_artist(param('id'))-&gt;join_band(params);
      # oops! we just passed an id of 104 into join_band,
      # but we probably should have passed an id of 4
    };
</pre> <h3>parameters</h3>
<p>Returns a Hash::MultiValue object with merged GET and POST parameters.</p>
<p>Parameters are merged in the following order: query, body, route - i.e. route parameters have the highest priority - see &quot;params&quot; for how this works, and associated risks and alternatives.</p> <h3>path</h3>
<p>The decoded path requested by the client, normalized. This is effectively &quot;path_info&quot; or a single forward &quot;/&quot;. Invalid UTF-8 is left as bytes in lenient mode (with a warning), or throws an error in strict UTF-8 mode.</p> <h3>path_info</h3>
<p>The raw requested path. This could be empty. Use &quot;path&quot; instead.</p> <h3>port</h3>
<p>Return the port of the server.</p> <h3>protocol</h3>
<p>Return the protocol (<i>HTTP/1.0</i> or <i>HTTP/1.1</i>) used for the request.</p> <h3>query_parameters</h3>
<p>Returns a Hash::MultiValue parameters object.</p> <h3>query_string</h3>
<p>Returns the portion of the request defining the query itself - this is what comes after the &quot;?&quot; in a URI.</p> <h3>raw_body</h3>
<p>Alias to &quot;content&quot; method.</p> <h3>remote_address</h3>
<p>Alias for &quot;address&quot; method.</p> <h3>remote_host</h3>
<p>Return the remote host of the client. This only works with web servers configured to do a reverse DNS lookup on the client's IP address.</p> <h3>request_method</h3>
<p>Alias to the &quot;method&quot; accessor, for backward-compatibility with &quot;CGI&quot; interface.</p> <h3>request_uri</h3>
<p>Return the raw, undecoded request URI path.</p> <h3>route</h3>
<p>Return the route which this request matched.</p> <h3>scheme</h3>
<p>Return the scheme of the request</p> <h3>script_name</h3>
<p>Return script_name from the environment.</p> <h3>secure</h3>
<p>Return true or false, indicating whether the connection is secure - this is effectively checking if the scheme is <i>HTTPS</i> or not.</p> <h3>serializer</h3>
<p>Returns the optional serializer object used to deserialize request parameters.</p> <h3>session</h3>
<p>Returns the &quot;psgix.session&quot; hash, if exists.</p> <h3>session_options</h3>
<p>Returns the &quot;psgix.session.options&quot; hash, if exists.</p> <h3>to_string</h3>
<p>Return a string representing the request object (e.g., &quot;GET /some/path&quot;).</p> <h3>upload($name)</h3>
<p>Context-aware accessor for uploads. It's a wrapper around an access to the hash table provided by uploads(). It looks at the calling context and returns a corresponding value.</p>
<p>If you have many file uploads under the same name, and call upload('name') in an array context, the accessor will unroll the ARRAY ref for you:</p>

<pre>    my @uploads = request-&gt;upload('many_uploads'); # OK
</pre>
<p>Whereas with a manual access to the hash table, you'll end up with one element in @uploads, being the arrayref:</p>

<pre>    my @uploads = request-&gt;uploads-&gt;{'many_uploads'};
    # $uploads[0]: ARRAY(0xXXXXX)
</pre>
<p>That is why this accessor should be used instead of a manual access to &quot;uploads&quot;.</p> <h3>uploads</h3>
<p>Returns a reference to a hash containing uploads. Values can be either a Dancer2::Core::Request::Upload object, or an arrayref of Dancer2::Core::Request::Upload objects.</p>
<p>You should probably use the upload($name) accessor instead of manually accessing the &quot;uploads&quot; hash table.</p> <h3>uri</h3>
<p>An alias to &quot;request_uri&quot;.</p> <h3>uri_base</h3>
<p>Same thing as &quot;base&quot; above, except it removes the last trailing slash in the path if it is the only path.</p>
<p>This means that if your base is <i>http://myserver/</i>, &quot;uri_base&quot; will return <i>http://myserver</i> (notice no trailing slash). This is considered very useful when using templates to do the following thing:</p>

<pre>    &lt;link rel=&quot;stylesheet&quot; href=&quot;[% request.uri_base %]/css/style.css&quot; /&gt;
</pre> <h3>uri_for(path, params)</h3>
<p>Constructs a URI from the base and the passed path. If params (hashref) is supplied, these are added to the query string of the URI.</p>
<p>Thus, with the following base:</p>

<pre>    http://localhost:5000/foo
</pre>
<p>You get the following behavior:</p>

<pre>    my $uri = request-&gt;uri_for('/bar', { baz =&gt; 'baz' });
    print $uri; # http://localhost:5000/foo/bar?baz=baz
</pre>
<p>&quot;uri_for&quot; returns a URI object (which can stringify to the value).</p> <h3>uri_for_route(route_name, route_params, query_params, escape)</h3>
<p>Constructs a URI from the base and the path of the specified route name.</p>
<p>Read more about it in the &quot;Dancer2::Manual::Keywords&quot; document under &quot;uri_for_route&quot;.</p> <h3>user</h3>
<p>Return remote user if defined.</p> <h3>var</h3>
<p>By-name interface to variables stored in this request object.</p>

<pre>  my $stored = $request-&gt;var('some_variable');
</pre>
<p>returns the value of 'some_variable', while</p>

<pre>  $request-&gt;var('some_variable' =&gt; 'value');
</pre>
<p>will set it.</p> <h3>vars</h3>
<p>Access to the internal hash of variables:</p>

<pre>    my $value = $request-&gt;vars-&gt;{'my_key'};
</pre>
<p>You want to use &quot;var&quot; above.</p> <h2>Common HTTP request headers</h2>
<p>Commonly used client-supplied HTTP request headers are available through specific accessors:</p>
<dl> 
<dt>&quot;accept&quot;</dt> 
<dd>HTTP header: &quot;HTTP_ACCEPT&quot;.</dd> 
<dt>&quot;accept_charset&quot;</dt> 
<dd>HTTP header: &quot;HTTP_ACCEPT_CHARSET&quot;.</dd> 
<dt>&quot;accept_encoding&quot;</dt> 
<dd>HTTP header: &quot;HTTP_ACCEPT_ENCODING&quot;.</dd> 
<dt>&quot;accept_language&quot;</dt> 
<dd>HTTP header: &quot;HTTP_ACCEPT_LANGUAGE&quot;.</dd> 
<dt>&quot;agent&quot;</dt> 
<dd>Alias for &quot;user_agent&quot;) below.</dd> 
<dt>&quot;connection&quot;</dt> 
<dd>HTTP header: &quot;HTTP_CONNECTION&quot;.</dd> 
<dt>&quot;content_encoding&quot;</dt> 
<dd>HTTP header: &quot;HTTP_CONTENT_ENCODING&quot;.</dd> 
<dt>&quot;content_length&quot;</dt> 
<dd>HTTP header: &quot;HTTP_CONTENT_LENGTH&quot;.</dd> 
<dt>&quot;content_type&quot;</dt> 
<dd>HTTP header: &quot;HTTP_CONTENT_TYPE&quot;.</dd> 
<dt>&quot;forwarded_for_address&quot;</dt> 
<dd>HTTP header: &quot;HTTP_X_FORWARDED_FOR&quot;.</dd> 
<dt>&quot;forwarded_host&quot;</dt> 
<dd>HTTP header: &quot;HTTP_X_FORWARDED_HOST&quot;.</dd> 
<dt>&quot;forwarded_protocol&quot;</dt> 
<dd>One of either &quot;HTTP_X_FORWARDED_PROTOCOL&quot;, &quot;HTTP_X_FORWARDED_PROTO&quot;, or &quot;HTTP_FORWARDED_PROTO&quot;.</dd> 
<dt>&quot;host&quot;</dt> 
<dd>Checks whether we are behind a proxy using the &quot;behind_proxy&quot; configuration option, and if so returns the first &quot;HTTP_X_FORWARDED_HOST&quot;, since this is a comma separated list. <p>If you have not configured that you are behind a proxy, it returns HTTP header &quot;HTTP_HOST&quot;.</p> </dd> 
<dt>&quot;keep_alive&quot;</dt> 
<dd>HTTP header: &quot;HTTP_KEEP_ALIVE&quot;.</dd> 
<dt>&quot;referer&quot;</dt> 
<dd>HTTP header: &quot;HTTP_REFERER&quot;.</dd> 
<dt>&quot;user_agent&quot;</dt> 
<dd>HTTP header: &quot;HTTP_USER_AGENT&quot;.</dd> 
<dt>&quot;x_requested_with&quot;</dt> 
<dd>HTTP header: &quot;HTTP_X_REQUESTED_WITH&quot;.</dd>
</dl> <h2>Fetching only params from a given source</h2>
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
<p>If another value is given for $source, then an exception is triggered.</p> <h2>EXTRA SPEED</h2>
<p>If Dancer2::Core::Request detects the following modules as installed, it will use them to speed things up:</p>
<ul> <li>URL::Encode::XS</li> <li>CGI::Deurl::XS</li>
</ul> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
