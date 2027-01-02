---
title: "Dancer2::Manual::Testing(3)"
name: "dancer2-manual-testing"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual-testing/"
description: "Dancer2::Manual::Testing – Writing tests for Dancer2"
---

<p>Dancer2::Manual::Testing – Writing tests for Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>Basic application testing</h2>
<p>Since Dancer2 produces PSGI applications, you can easily write tests using Plack::Test and provide your Dancer application as the app for testing.</p>
<p>A basic test (which we also scaffold with dancer2) looks like this:</p>

<pre>    use strict;
    use warnings;
    use Test::More tests =&gt; 4;
    use Plack::Test;
    use HTTP::Request::Common;
    use_ok('MyApp');
    # create an application
    my $app = MyApp-&gt;to_app;
    isa_ok( $app, 'CODE' );
    # create a testing object
    my $test = Plack::Test-&gt;create($app);
    # now you can call requests on it and get responses
    # requests are of HTTP::Request
    # responses are of HTTP::Response
    # &quot;GET&quot; from HTTP::Request::Common creates an HTTP::Request object
    my $response = $test-&gt;request( GET '/' );
    # same as:
    # my $response = $test-&gt;request( HTTP::Request-&gt;new( GET =&gt; '/' ) );
    ok( $response-&gt;is_success, 'Successful request' );
    is( $response-&gt;content, 'OK', 'Correct response content' );
</pre>
<p>Read the documentation for HTTP::Request and HTTP::Request::Common to see the different options for sending parameters.</p>
<p><i>Subtests</i></p>
<p>Tests can be separated using Test::More's &quot;subtest&quot; functionality, thus creating multiple self-contained tests that don't affect each other.</p>
<p>Assuming we have a different app that we want to test:</p>

<pre>    # MyApp.pm
    package MyApp;
    use Dancer2;
    set serializer =&gt; 'JSON';
    my %users = (
        jason =&gt; {
            name  =&gt; 'Jason',
            likes =&gt; 'planes',
        },
        yanick =&gt; {
            name =&gt; 'Yanick',
            likes =&gt; 'orchids',
        }
    );
    get '/:user' =&gt; sub {
        my $user = route_parameters-&gt;get('user');
        my $user_data = $users{$user};
        if( $user_data ) {
            return { user =&gt; $user_data };
        }
        status 404;
        return {
            error =&gt; 1,
            message =&gt; 'user not found'
        }
    };
    1;
</pre>
<p>This is an example of tests for that route ensuring that we have the correct behavior with regard to the user parameter.</p>

<pre>    # param.t
    use strict;
    use warnings;
    use Test::More;
    use Plack::Test;
    use HTTP::Request::Common;
    use JSON qw/ decode_json /;
    use MyApp;
    # swap 'null' for 'note' to see the logs in your TAP output
    MyApp::set( logger =&gt; 'null' );
    my $test = Plack::Test-&gt;create( MyApp-&gt;to_app );
    subtest 'An empty request' =&gt; sub {
        my $res = $test-&gt;request( GET '/' );
        is $res-&gt;code =&gt; 404, 'user not provided, so not found';
    };
    subtest 'Request with invalid user' =&gt; sub {
        my $res = $test-&gt;request( GET '/sawyer_x' );
        ok !$res-&gt;is_success, 'user not found';
        is $res-&gt;code =&gt; 404, 'ressource not found';
        is decode_json($res-&gt;content)-&gt;{message}, 'user not found', 'error message';
    };
    subtest 'Request with valid user' =&gt; sub {
        my $res = $test-&gt;request( GET '/jason' );
        ok $res-&gt;is_success, 'user found';
        is decode_json($res-&gt;content)-&gt;{user}{likes}, 'planes', 'data present';
    };
    done_testing();
</pre> <h2>Cookies</h2>
<p>To handle cookies, which are mostly used for maintaining sessions, the following modules can be used:</p>
<ul> <li>Test::WWW::Mechanize::PSGI</li> <li>LWP::Protocol::PSGI</li> <li>HTTP::Cookies</li>
</ul>
<p>Taking the previous test, assuming it actually creates and uses cookies for sessions (see cookie and perhaps Dancer2::Session::Cookie for more information on how to do that):</p>

<pre>     # ... all the use statements
     use HTTP::Cookies;
     my $jar  = HTTP::Cookies-&gt;new;
     my $test = Plack::Test-&gt;create( MyApp-&gt;to_app );
     subtest 'Request with invalid user' =&gt; sub {
         my $req = GET '/sawyer_x';
         $jar-&gt;add_cookie_header($req);
         my $res = $test-&gt;request($req);
         ok !$res-&gt;is_success, 'Request failed';
         $jar-&gt;extract_cookies($res);
         ok !$jar-&gt;as_string, 'All cookies deleted';
     };
     subtest 'Request with user' =&gt; sub {
         my $req = GET '/jason';
         $jar-&gt;add_cookie_header($req);
         my $res = $test-&gt;request($req);
         ok $res-&gt;is_success, 'Successful request';
         $jar-&gt;extract_cookies($res);
         ok !$jar-&gt;as_string, 'All cookies deleted';
     };
     done_testing();
</pre>
<p>If you don't want to use an entire user agent for this test, you can use HTTP::Cookies to store cookies and then retrieve them:</p>

<pre>    use strict;
    use warnings;
    use Test::More tests =&gt; 3;
    use Plack::Test;
    use HTTP::Request::Common;
    use HTTP::Cookies;
    use_ok('MyApp');
    my $url  = 'http://localhost';
    my $jar  = HTTP::Cookies-&gt;new();
    my $test = Plack::Test-&gt;create( MyApp-&gt;to_app );
    subtest 'Create session' =&gt; sub {
        my $res = $test-&gt;request( GET &quot;$url/login&quot; );
        ok( $res-&gt;is_success, 'Successful login' );
        # extract cookies from the response and store in the jar
        $jar-&gt;extract_cookies($res);
    };
    subtest 'Check session' =&gt; sub {
        my $req = GET &quot;$url/logout&quot;;
        # add cookies to the request
        $jar-&gt;add_cookie_header($req);
        my $res = $test-&gt;request($req);
        ok( $res-&gt;is_success, 'Successful logout' );
        like(
            $res-&gt;content,
            'Successfully logged out',
            'Got correct log out content',
        );
    };
</pre>
<p>Please note that the request URL must include scheme and host for the call to &quot;add_cookie_header&quot; in HTTP::Cookies to work.</p>
<p><i>Accessing the configuration file</i></p>
<p>By importing Dancer2 in the test files, there is full access to the configuration using the imported keywords:</p>

<pre>     use strict;
     use warnings;
     use Test::More;
     use Plack::Test;
     use HTTP::Request::Common;
     use MyApp;
     use Dancer2;
     my $appname = config-&gt;{'appname'};
     diag &quot;Testing $appname&quot;;
     # ...
</pre> <h2>Plugins</h2>
<p>In order to test plugins, you can create an application on the spot, as part of the test script code, and use the plugin there.</p>

<pre>    use strict;
    use warnings;
    use Test::More tests =&gt; 2;
    use Plack::Test;
    use HTTP::Request::Common;
    {
        package MyTestApp;
        use Dancer2;
        use Dancer2::Plugin::MyPlugin;
        get '/' =&gt; sub { my_keyword };
    }
    my $test = Plack::Test-&gt;create( MyTestApp-&gt;to_app );
    my $res  = $test-&gt;request( GET '/' );
    ok( $res-&gt;is_success, 'Successful request' );
    is( $res-&gt;content, 'MyPlugin-MyKeyword', 'Correct content' );
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
