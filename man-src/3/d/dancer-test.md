---
title: "Dancer::Test(3)"
name: "dancer-test"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-test/"
description: "Dancer::Test – Test helpers to test a Dancer application"
---

<p>Dancer::Test – Test helpers to test a Dancer application</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use Test::More tests =&gt; 2;
    use MyWebApp;
    use Dancer::Test;
    response_status_is [GET =&gt; '/'], 200, "GET / is found";
    response_content_like [GET =&gt; '/'], qr/hello, world/, "content looks good for /";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides test helpers for testing Dancer apps.</p>
<p>Be careful, the module loading order in the example above is very important. Make sure to use &quot;Dancer::Test&quot; <b>after</b> importing the application package otherwise your appdir will be automatically set to &quot;lib&quot; and your test script won't be able to find views, conffiles and other application content.</p>
<p>For all test methods, the first argument can be either an array ref of the method and route, or a scalar containing the route (in which case the method is assumed to be &quot;GET&quot;), or a Dancer::Response object.</p>

<pre>    # all 3 are equivalent
    response_status_is [ GET =&gt; '/' ], 200, 'GET / status is ok';
    response_status_is '/', 200, 'GET / status is ok';
    my $resp = dancer_response GET =&gt; '/';
    response_status_is $resp =&gt; 200, 'GET / status is ok';
</pre> <h2>METHODS</h2> <h3>route_exists([$method, $path], $test_name)</h3>
<p>Asserts that the given request matches a route handler in Dancer's registry.</p>

<pre>    route_exists [GET =&gt; '/'], &quot;GET / is handled&quot;;
</pre> <h3>route_doesnt_exist([$method, $path], $test_name)</h3>
<p>Asserts that the given request does not match any route handler in Dancer's registry.</p>

<pre>    route_doesnt_exist [GET =&gt; '/bogus_path'], &quot;GET /bogus_path is not handled&quot;;
</pre> <h3>response_exists([$method, $path], $test_name)</h3>
<p>Deprecated - Use response_status_isnt and check for status 404.</p>
<p>Asserts that a response is found for the given request (note that even though a route for that path might not exist, a response can be found during request processing, because of filters).</p>

<pre>    response_exists [GET =&gt; '/path_that_gets_redirected_to_home'],
        &quot;response found for unknown path&quot;;
</pre> <h3>response_doesnt_exist([$method, $path], $test_name)</h3>
<p>Deprecated - Use response_status_is and check for status 404.</p>
<p>Asserts that no response is found when processing the given request.</p>

<pre>    response_doesnt_exist [GET =&gt; '/unknown_path'],
        &quot;response not found for unknown path&quot;;
</pre> <h3>response_status_is([$method, $path], $status, $test_name)</h3>
<p>Asserts that Dancer's response for the given request has a status equal to the one given.</p>

<pre>    response_status_is [GET =&gt; '/'], 200, &quot;response for GET / is 200&quot;;
</pre> <h3>response_status_isnt([$method, $path], $status, $test_name)</h3>
<p>Asserts that the status of Dancer's response is not equal to the one given.</p>

<pre>    response_status_isnt [GET =&gt; '/'], 404, &quot;response for GET / is not a 404&quot;;
</pre> <h3>response_content_is([$method, $path], $expected, $test_name)</h3>
<p>Asserts that the response content is equal to the $expected string.</p>

<pre>    response_content_is [GET =&gt; '/'], &quot;Hello, World&quot;,
        &quot;got expected response content for GET /&quot;;
</pre> <h3>response_content_isnt([$method, $path], $not_expected, $test_name)</h3>
<p>Asserts that the response content is not equal to the $not_expected string.</p>

<pre>    response_content_isnt [GET =&gt; '/'], &quot;Hello, World&quot;,
        &quot;got expected response content for GET /&quot;;
</pre> <h3>response_content_is_deeply([$method, $path], $expected_struct, $test_name)</h3>
<p>Similar to <b>response_content_is()</b>, except that if response content and $expected_struct are references, it does a deep comparison walking each data structure to see if they are equivalent.</p>
<p>If the two structures are different, it will display the place where they start differing.</p>

<pre>    response_content_is_deeply [GET =&gt; '/complex_struct'],
        { foo =&gt; 42, bar =&gt; 24},
        &quot;got expected response structure for GET /complex_struct&quot;;
</pre> <h3>response_content_like([$method, $path], $regexp, $test_name)</h3>
<p>Asserts that the response content for the given request matches the regexp given.</p>

<pre>    response_content_like [GET =&gt; '/'], qr/Hello, World/,
        &quot;response content looks good for GET /&quot;;
</pre> <h3>response_content_unlike([$method, $path], $regexp, $test_name)</h3>
<p>Asserts that the response content for the given request does not match the regexp given.</p>

<pre>    response_content_unlike [GET =&gt; '/'], qr/Page not found/,
        &quot;response content looks good for GET /&quot;;
</pre> <h3>response_headers_are_deeply([$method, $path], $expected, $test_name)</h3>
<p>Asserts that the response headers data structure equals the one given.</p>

<pre>    response_headers_are_deeply [GET =&gt; '/'], [ 'X-Powered-By' =&gt; 'Dancer 1.150' ];
</pre> <h3>response_headers_include([$method, $path], $expected, $test_name)</h3>
<p>Asserts that the response headers data structure includes some of the defined ones.</p>

<pre>    response_headers_include [GET =&gt; '/'], [ 'Content-Type' =&gt; 'text/plain' ];
</pre> <h3>response_redirect_location_is([$method, $path], $expected, $test_name)</h3>
<p>Asserts that the location header sent with a 302 redirect is equal to the $expected location.</p>

<pre>    response_redirect_location_is [GET =&gt; '/'], 'http://localhost/index.html';
</pre> <h3>response_redirect_location_like([$method, $path], $regexp, $test_name)</h3>
<p>Asserts that the location header sent with a 302 redirect matches the $regexp provided. Useful if the redirect location includes a query string.</p>

<pre>    response_redirect_location_like [GET =&gt; '/'], qr/some_pattern/;
</pre> <h3>dancer_response($method, $path, { params =&gt; $params, body =&gt; $body, headers =&gt; $headers, files =&gt; [{filename =&gt; '/path/to/file', name =&gt; 'my_file'}] })</h3>
<p>Returns a Dancer::Response object for the given request.</p>
<p>Only $method and $path are required.</p>
<p>$params is a hashref, $body can be a string or a hashref and $headers can be an arrayref or a HTTP::Headers object, $files is an arrayref of hashref, containing some files to upload.</p>
<p>$params always populates the query string, even for POST requests. $body always populates the request body.</p>
<p>Currently, Dancer::Test cannot cope with both <i>body</i> and <i>files</i> passed in the same call.</p>
<p>A good reason to use this function is for testing POST requests. Since POST requests may not be idempotent, it is necessary to capture the content and status in one shot. Calling the response_status_is and response_content_is functions in succession would make two requests, each of which could alter the state of the application and cause Schrodinger's cat to die.</p>

<pre>    my $response = dancer_response POST =&gt; '/widgets';
    is $response-&gt;{status}, 202, &quot;response for POST /widgets is 202&quot;;
    is $response-&gt;{content}, &quot;Widget #1 has been scheduled for creation&quot;,
        &quot;response content looks good for first POST /widgets&quot;;
    $response = dancer_response POST =&gt; '/widgets';
    is $response-&gt;{status}, 202, &quot;response for POST /widgets is 202&quot;;
    is $response-&gt;{content}, &quot;Widget #2 has been scheduled for creation&quot;,
        &quot;response content looks good for second POST /widgets&quot;;
</pre>
<p>It's possible to test file uploads:</p>

<pre>    post '/upload' =&gt; sub { return upload('image')-&gt;content };
    $response = dancer_response(POST =&gt; '/upload', {files =&gt; [{name =&gt; 'image', filename =&gt; '/path/to/image.jpg'}]});
</pre>
<p>In addition, you can supply the file contents as the &quot;data&quot; key:</p>

<pre>    my $data  = 'A test string that will pretend to be file contents.';
    $response = dancer_response(POST =&gt; '/upload', {
        files =&gt; [{name =&gt; 'test', filename =&gt; &quot;filename.ext&quot;, data =&gt; $data}]
    });
</pre> <h3>read_logs</h3>
<pre>    my $logs = read_logs;
</pre>
<p>Returns an array ref of all log messages issued by the app since the last call to &quot;read_logs&quot;.</p>
<p>For example:</p>

<pre>    warning &quot;Danger!  Warning!&quot;;
    debug   &quot;I like pie.&quot;;
    is_deeply read_logs, [
        { level =&gt; &quot;warning&quot;, message =&gt; &quot;Danger!  Warning!&quot; },
        { level =&gt; &quot;debug&quot;,   message =&gt; &quot;I like pie.&quot;, }
    ];
    error &quot;Put out the light.&quot;;
    is_deeply read_logs, [
        { level =&gt; &quot;error&quot;, message =&gt; &quot;Put out the light.&quot; },
    ];
</pre>
<p>See Dancer::Logger::Capture for more details.</p> <h2>LICENSE</h2>
<p>This module is free software and is distributed under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>This module has been written by Alexis Sukrieh &lt;sukria@sukria.net&gt;</p> <h2>SEE ALSO</h2>
<p>Test::More</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
