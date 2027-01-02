---
title: "JSON::RPC::Common::Marshal::HTTP(3)"
name: "json-rpc-common-marshal-http"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common-marshal-http/"
description: "JSON::RPC::Common::Marshal::HTTP – Convert HTTP::Request and HTTP::Response to/from JSON::RPC::Common calls and returns."
---

<p>JSON::RPC::Common::Marshal::HTTP – Convert HTTP::Request and HTTP::Response to/from JSON::RPC::Common calls and returns.</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use JSON::RPC::Common::Marshal::HTTP;
        my $m = JSON::RPC::Common::Marshal::HTTP-&gt;new;
        my $call = $m-&gt;request_to_call($http_request);
        my $res = $call-&gt;call($object);
        my $http_response = $m-&gt;result_to_response($res);</code></pre><h2>DESCRIPTION</h2>
<p>This object provides marshalling routines to convert calls and returns to and from HTTP::Request and HTTP::Response objects.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>prefer_get</dt> 
<dd>When encoding a call into a request, prefer GET. <p>Not reccomended.</p> </dd> 
<dt>rest_style_methods</dt> 
<dd>When encoding a GET request, use REST style URI formatting (the method is part of the path, not a parameter).</dd> 
<dt>prefer_encoded_get</dt> 
<dd>When set and a &quot;params&quot; param exists, decode it as Base 64 encoded JSON and use that as the parameters instead of the query parameters. <p>See &lt;http://json-rpc.googlegroups.com/web/json-rpc-over-http.html&gt;.</p> </dd> 
<dt>user_agent</dt> 
<dd>Defaults to the marshal object's class name and the JSON::RPC::Common version number.</dd> 
<dt>content_type</dt> 
 
<dt>accept_content_type</dt> 
 
<dt>content_types</dt> 
 
<dt>accept_content_types</dt> 
<dd>When explicitly set these are the values of the &quot;Content-Type&quot; and &quot;Accept&quot; headers to set. <p>Otherwise they will default to &quot;application/json&quot; with calls/returns version 1.0 and 1.1, and &quot;application/json-rpc&quot; with 2.0 objects.</p> </dd> 
<dt>expand</dt> 
<dd>Whether or not to use an expander on &quot;GET&quot; style calls.</dd> 
<dt>expander</dt> 
<dd>An instance of CGI::Expand or a look alike to use for &quot;GET&quot; parameter expansion.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>request_to_call $http_request</dt> 
 
<dt>post_request_to_call $http_request</dt> 
 
<dt>get_request_to_call $http_request</dt> 
<dd>Convert an HTTP::Request to a JSON::RPC::Common::Procedure::Call. Depending on what style of request it is, &quot;request_to_call&quot; will delegate to a variant method. <p>Get requests call &quot;uri_to_call&quot;</p> </dd> 
<dt>uri_to_call $uri</dt> 
 
<dt>encoded_uri_to_call $uri</dt> 
 
<dt>query_uri_to_call $uri</dt> 
<dd>Parse a call from a GET request's URI.</dd> 
<dt>result_to_response $return</dt> 
<dd>Convert a JSON::RPC::Common::Procedure::Return to an HTTP::Response.</dd> 
<dt>write_result_to_response $result, $response</dt> 
<dd>Write the result into an object like Catalyst::Response.</dd> 
<dt>response_to_result $http_response</dt> 
 
<dt>response_to_result_success $http_response</dt> 
 
<dt>response_to_result_error $http_response</dt> 
<dd>Convert an HTTP::Response to a JSON::RPC::Common::Procedure::Return. <p>A variant is chosen based on &quot;HTTP::Response/is_success&quot;.</p> <p>The error handler will ensure that &quot;error&quot; in JSON::RPC::Common::Procedure::Return is set.</p> </dd> 
<dt>call_to_request $call, %args</dt> 
 
<dt>call_to_get_request $call, %args</dt> 
 
<dt>call_to_post_request $call, %args</dt> 
 
<dt>call_to_uri $call, %args</dt> 
 
<dt>call_to_encoded_uri $call, %args</dt> 
 
<dt>call_to_query_uri $call, %args</dt> 
<dd>Convert a call to a request (or just a URI for GET requests). <p>The arguments can contain a &quot;uri&quot; parameter, which is the base of the request.</p> <p>With GET requests, under &quot;rest_style_methods&quot; that URI's path will be appended, and otherwise parameters will just be added.</p> <p>POST requests do not cloen and alter the URI.</p> <p>If no URI is provided as an argument, &quot;/&quot; will be used.</p> <p>The flags &quot;prefer_get&quot; and &quot;encoded&quot; can also be passed to &quot;call_to_request&quot; to alter the type of request to be generated.</p> </dd> 
<dt>collapse_query_params</dt> 
 
<dt>expand_query_params</dt> 
<dd>Only used for query encoded GET requests. If &quot;expand&quot; is set will cause expansion of the params. Otherwise it's a noop. <p>Subclass and override to process query params into RPC params as necessary.</p> <p>Note that this is <b>NOT</b> in any of the JSON-RPC specs.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
