---
title: "Dancer2::Test(3)"
name: "dancer2-test"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-test/"
description: "Dancer2::Test – Useful routines for testing Dancer2 apps"
---

<p>Dancer2::Test – Useful routines for testing Dancer2 apps</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More;
    use Plack::Test;
    use HTTP::Request::Common; # install separately
    use YourDancerApp;
    my $app  = YourDancerApp-&gt;to_app;
    my $test = Plack::Test-&gt;create($app);
    my $res = $test-&gt;request( GET '/' );
    is( $res-&gt;code, 200, '[GET /] Request successful' );
    like( $res-&gt;content, qr/hello, world/, '[GET /] Correct content' );
    done_testing;</code></pre><h2>DESCRIPTION</h2>
<p><b>DEPRECATED. This module and all the functions listed below are deprecated. Do</b> <b>not use this module.</b> The routines provided by this module for testing Dancer2 apps are buggy and unnecessary. Instead, use the Plack::Test module as shown in the SYNOPSIS above and ignore the functions in this documentation. Consult the Plack::Test documentation for further details.</p>
<p>This module will be removed from the Dancer2 distribution in the near future. You should migrate all tests that use it over to the Plack::Test module and remove this module from your system. This module will throw warnings to remind you.</p>
<p>For now, you can silence the warnings by setting the &quot;NO_WARN&quot; option:</p>

<pre>    $Dancer::Test::NO_WARN = 1;
</pre>
<p>In the functions below, $test_name is always optional.</p> <h2>FUNCTIONS</h2> <h3>dancer_response ($method, $path, $params, $arg_env);</h3>
<p>Returns a Dancer2::Core::Response object for the given request.</p>
<p>Only $method and $path are required.</p>
<p>$params is a hashref with 'body' as a string; 'headers' can be an arrayref or a HTTP::Headers object, 'files' can be arrayref of hashref, containing some files to upload:</p>

<pre>    dancer_response($method, $path,
        {
            params =&gt; $params,
            body =&gt; $body,
            headers =&gt; $headers,
            files =&gt; [ { filename =&gt; '/path/to/file', name =&gt; 'my_file' } ],
        }
    );
</pre>
<p>A good reason to use this function is for testing POST requests. Since POST requests may not be idempotent, it is necessary to capture the content and status in one shot. Calling the response_status_is and response_content_is functions in succession would make two requests, each of which could alter the state of the application and cause Schrodinger's cat to die.</p>

<pre>    my $response = dancer_response POST =&gt; '/widgets';
    is $response-&gt;status, 202, &quot;response for POST /widgets is 202&quot;;
    is $response-&gt;content, &quot;Widget #1 has been scheduled for creation&quot;,
        &quot;response content looks good for first POST /widgets&quot;;
    $response = dancer_response POST =&gt; '/widgets';
    is $response-&gt;status, 202, &quot;response for POST /widgets is 202&quot;;
    is $response-&gt;content, &quot;Widget #2 has been scheduled for creation&quot;,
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
</pre>
<p>You can also supply a hashref of headers:</p>

<pre>    headers =&gt; { 'Content-Type' =&gt; 'text/plain' }
</pre> <h3>response_status_is ($request, $expected, $test_name);</h3>
<p>Asserts that Dancer2's response for the given request has a status equal to the one given.</p>

<pre>    response_status_is [GET =&gt; '/'], 200, &quot;response for GET / is 200&quot;;
</pre> <h3>route_exists([$method, $path], $test_name)</h3>
<p>Asserts that the given request matches a route handler in Dancer2's registry. If the route would have returned a 404, the route still exists and this test will pass.</p>
<p>Note that because Dancer2 uses the default route handler Dancer2::Handler::File to match files in the public folder when no other route matches, this test will always pass. You can disable the default route handlers in the configs but you probably want &quot;response_status_is&quot; in Dancer2::Test or &quot;dancer_response&quot; in Dancer2::Test</p>

<pre>    route_exists [GET =&gt; '/'], &quot;GET / is handled&quot;;
</pre> <h3>route_doesnt_exist([$method, $path], $test_name)</h3>
<p>Asserts that the given request does not match any route handler in Dancer2's registry.</p>
<p>Note that this test is likely to always fail as any route not matched will be handled by the default route handler in Dancer2::Handler::File. This can be disabled in the configs.</p>

<pre>    route_doesnt_exist [GET =&gt; '/bogus_path'], &quot;GET /bogus_path is not handled&quot;;
</pre> <h3>response_status_isnt([$method, $path], $status, $test_name)</h3>
<p>Asserts that the status of Dancer2's response is not equal to the one given.</p>

<pre>    response_status_isnt [GET =&gt; '/'], 404, &quot;response for GET / is not a 404&quot;;
</pre> <h3>response_content_is([$method, $path], $expected, $test_name)</h3>
<p>Asserts that the response content is equal to the $expected string.</p>

<pre> response_content_is [GET =&gt; '/'], &quot;Hello, World&quot;,
        &quot;got expected response content for GET /&quot;;
</pre> <h3>response_content_isnt([$method, $path], $not_expected, $test_name)</h3>
<p>Asserts that the response content is not equal to the $not_expected string.</p>

<pre>    response_content_isnt [GET =&gt; '/'], &quot;Hello, World&quot;,
        &quot;got expected response content for GET /&quot;;
</pre> <h3>response_content_like([$method, $path], $regexp, $test_name)</h3>
<p>Asserts that the response content for the given request matches the regexp given.</p>

<pre>    response_content_like [GET =&gt; '/'], qr/Hello, World/,
        &quot;response content looks good for GET /&quot;;
</pre> <h3>response_content_unlike([$method, $path], $regexp, $test_name)</h3>
<p>Asserts that the response content for the given request does not match the regexp given.</p>

<pre>    response_content_unlike [GET =&gt; '/'], qr/Page not found/,
        &quot;response content looks good for GET /&quot;;
</pre> <h3>response_content_is_deeply([$method, $path], $expected_struct, $test_name)</h3>
<p>Similar to <b>response_content_is()</b>, except that if response content and $expected_struct are references, it does a deep comparison walking each data structure to see if they are equivalent.</p>
<p>If the two structures are different, it will display the place where they start differing.</p>

<pre>    response_content_is_deeply [GET =&gt; '/complex_struct'],
        { foo =&gt; 42, bar =&gt; 24},
        &quot;got expected response structure for GET /complex_struct&quot;;
</pre> <h3>response_is_file ($request, $test_name);</h3> <h3>response_headers_are_deeply([$method, $path], $expected, $test_name)</h3>
<p>Asserts that the response headers data structure equals the one given.</p>

<pre>    response_headers_are_deeply [GET =&gt; '/'], [ 'X-Powered-By' =&gt; 'Dancer2 1.150' ];
</pre> <h3>response_headers_include([$method, $path], $expected, $test_name)</h3>
<p>Asserts that the response headers data structure includes some of the defined ones.</p>

<pre>    response_headers_include [GET =&gt; '/'], [ 'Content-Type' =&gt; 'text/plain' ];
</pre> <h3><b>route_pod_coverage()</b></h3>
<p>Returns a structure describing pod coverage in your apps</p>
<p>for one app like this:</p>

<pre>    package t::lib::TestPod;
    use Dancer2;
    =head1 NAME
    TestPod
    =head2 ROUTES
    =over
    =cut
    =item get &quot;/in_testpod&quot;
    testpod
    =cut
    get '/in_testpod' =&gt; sub {
        return 'get in_testpod';
    };
    get '/hello' =&gt; sub {
        return &quot;hello world&quot;;
    };
    =item post '/in_testpod/*'
    post in_testpod
    =cut
    post '/in_testpod/*' =&gt; sub {
        return 'post in_testpod';
    };
    =back
    =head2 SPECIALS
    =head3 PUBLIC
    =over
    =item get &quot;/me:id&quot;
    =cut
    get &quot;/me:id&quot; =&gt; sub {
        return &quot;ME&quot;;
    };
    =back
    =head3 PRIVAT
    =over
    =item post &quot;/me:id&quot;
    post /me:id
    =cut
    post &quot;/me:id&quot; =&gt; sub {
        return &quot;ME&quot;;
    };
    =back
    =cut
    1;
</pre>
<p>route_pod_coverage;</p>
<p>would return something like:</p>

<pre>    {
        't::lib::TestPod' =&gt; {
            'has_pod'             =&gt; 1,
            'routes'              =&gt; [
                &quot;post /in_testpod/*&quot;,
                &quot;post /me:id&quot;,
                &quot;get /in_testpod&quot;,
                &quot;get /hello&quot;,
                &quot;get /me:id&quot;
            ],
            'undocumented_routes' =&gt; [
                &quot;get /hello&quot;
            ]
        }
    }
</pre> <h3>is_pod_covered('is pod covered')</h3>
<p>Asserts that your apps have pods for all routes</p>

<pre>    is_pod_covered 'is pod covered'
</pre>
<p>to avoid test failures, you should document all your routes with one of the following: head1, head2,head3,head4, item.</p>

<pre>    ex:
    =item get '/login'
    route to login
    =cut
    if you use:
    any '/myaction' =&gt; sub {
        # code
    }
    or
    any ['get', 'post'] =&gt; '/myaction' =&gt; sub {
        # code
    };
    you need to create pods for each one of the routes created there.
</pre> <h3>import</h3>
<p>When Dancer2::Test is imported, it should be passed all the applications that are supposed to be tested.</p>
<p>If none passed, then the caller is supposed to be the sole application to test.</p>

<pre>    # t/sometest.t
    use t::lib::Foo;
    use t::lib::Bar;
    use Dancer2::Test apps =&gt; ['t::lib::Foo', 't::lib::Bar'];
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
