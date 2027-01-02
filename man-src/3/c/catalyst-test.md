---
title: "Catalyst::Test(3)"
name: "catalyst-test"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-test/"
description: "Catalyst::Test – Test Catalyst Applications"
---

<p>Catalyst::Test – Test Catalyst Applications</p> <h2>SYNOPSIS</h2>
<pre><code>    # Helper
    script/test.pl
    # Tests
    use Catalyst::Test 'TestApp';
    my $content  = get('index.html');           # Content as string
    my $response = request('index.html');       # HTTP::Response object
    my($res, $c) = ctx_request('index.html');      # HTTP::Response &amp; context object
    use HTTP::Request::Common;
    my $response = request POST '/foo', [
        bar =&gt; 'baz',
        something =&gt; 'else'
    ];
    # Run tests against a remote server
    CATALYST_SERVER='http://localhost:3000/' prove -r -l lib/ t/
    use Catalyst::Test 'TestApp';
    use Test::More tests =&gt; 1;
    ok( get('/foo') =~ /bar/ );
    # mock virtual hosts
    use Catalyst::Test 'MyApp', { default_host =&gt; 'myapp.com' };
    like( get('/whichhost'), qr/served by myapp.com/ );
    like( get( '/whichhost', { host =&gt; 'yourapp.com' } ), qr/served by yourapp.com/ );
    {
        local $Catalyst::Test::default_host = 'otherapp.com';
        like( get('/whichhost'), qr/served by otherapp.com/ );
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to make requests to a Catalyst application either without a server, by simulating the environment of an HTTP request using HTTP::Request::AsCGI or remotely if you define the CATALYST_SERVER environment variable. This module also adds a few Catalyst-specific testing methods as displayed in the method section.</p>
<p>The get and request functions take either a URI or an HTTP::Request object.</p> <h2>INLINE TESTS WILL NO LONGER WORK</h2>
<p>While it used to be possible to inline a whole test app into a &quot;.t&quot; file for a distribution, this will no longer work.</p>
<p>The convention is to place your Catalyst test apps into &quot;t/lib&quot; in your distribution. E.g.: &quot;t/lib/TestApp.pm&quot;, &quot;t/lib/TestApp/Controller/Root.pm&quot;, etc.. Multiple test apps can be used in this way.</p>
<p>Then write your &quot;.t&quot; files like so:</p>

<pre>    use strict;
    use warnings;
    use FindBin '$Bin';
    use lib &quot;$Bin/lib&quot;;
    use Test::More tests =&gt; 6;
    use Catalyst::Test 'TestApp';
</pre> <h2>METHODS</h2> <h3>$content = get( ... )</h3>
<p>Returns the content.</p>

<pre>    my $content = get('foo/bar?test=1');
</pre>
<p>Note that this method doesn't follow redirects, so to test for a correctly redirecting page you'll need to use a combination of this method and the request method below:</p>

<pre>    my $res = request('/'); # redirects to /y
    warn $res-&gt;header('location');
    use URI;
    my $uri = URI-&gt;new($res-&gt;header('location'));
    is ( $uri-&gt;path , '/y');
    my $content = get($uri-&gt;path);
</pre>
<p>Note also that the content is returned as raw bytes, without any attempt to decode it into characters.</p> <h3>$res = request( ... );</h3>
<p>Returns an HTTP::Response object. Accepts an optional hashref for request header configuration; currently only supports setting 'host' value.</p>

<pre>    my $res = request('foo/bar?test=1');
    my $virtual_res = request('foo/bar?test=1', {host =&gt; 'virtualhost.com'});
</pre>
<p>Alternately, you can pass in an HTTP::Request::Common object to set arbitrary request headers.</p>

<pre>    my $res = request(GET '/foo/bar',
        X-Foo =&gt; 'Bar',
        Authorization =&gt; 'Bearer JWT_HERE',
        ...
    );
</pre> <h3>($res, $c) = ctx_request( ... );</h3>
<p>Works exactly like request, except it also returns the Catalyst context object, $c. Note that this only works for local requests.</p> <h3>action_ok($url [, $test_name ])</h3>
<p>Fetches the given URL and checks that the request was successful. An optional second argument can be given to specify the name of the test.</p> <h3>action_redirect($url [, $test_name ])</h3>
<p>Fetches the given URL and checks that the request was a redirect. An optional second argument can be given to specify the name of the test.</p> <h3>action_notfound($url [, $test_name ])</h3>
<p>Fetches the given URL and checks that the request was not found. An optional second argument can be given to specify the name of the test.</p> <h3>content_like( $url, $regexp [, $test_name ] )</h3>
<p>Fetches the given URL and returns whether the content matches the regexp. An optional third argument can be given to specify the name of the test.</p> <h3>contenttype_is($url, $type [, $test_name ])</h3>
<p>Verify the given URL has a content type of $type and optionally specify a test name.</p> <h2>SEE ALSO</h2>
<p>Catalyst, Test::WWW::Mechanize::Catalyst, Test::WWW::Selenium::Catalyst, Test::More, HTTP::Request::Common</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
