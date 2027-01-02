---
title: "Test::Nginx::Socket(3)"
name: "test-nginx-socket"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-nginx-socket/"
description: "Test::Nginx::Socket – Socket-backed test scaffold for the Nginx C modules and Nginx/OpenResty-based libraries and applications"
---

<p>Test::Nginx::Socket – Socket-backed test scaffold for the Nginx C modules and Nginx/OpenResty-based libraries and applications</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Nginx::Socket;
    repeat_each(2);
    plan tests =&gt; repeat_each() * 3 * blocks();
    no_shuffle();
    run_tests();
    __DATA__
    === TEST 1: sanity
    --- config
        location /echo {
            echo_before_body hello;
            echo world;
        }
    --- request
        GET /echo
    --- response_body
    hello
    world
    --- error_code: 200
    === TEST 2: set Server
    --- config
        location /foo {
            echo hi;
            more_set_headers 'Server: Foo';
        }
    --- request
        GET /foo
    --- response_headers
    Server: Foo
    --- response_body
    hi
    === TEST 3: clear Server
    --- config
        location /foo {
            echo hi;
            more_clear_headers 'Server: ';
        }
    --- request
        GET /foo
    --- response_headers_like
    Server: nginx.*
    --- response_body
    hi
    === TEST 3: chunk size too small
    --- config
        chunkin on;
        location /main {
            echo_request_body;
        }
    --- more_headers
    Transfer-Encoding: chunked
    --- request eval
    "POST /main
    4\r
    hello\r
    0\r
    \r
    "
    --- error_code: 400
    --- response_body_like: 400 Bad Request</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a test scaffold based on non-blocking IO::Socket for automated testing in Nginx C module development.</p>
<p>This class inherits from Test::Base, thus bringing all its declarative power to the Nginx C module testing practices.</p>
<p>You need to terminate or kill any Nginx processes before running the test suite if you have changed the Nginx server binary. Normally it's as simple as</p>

<pre>  killall nginx
  PATH=/path/to/your/nginx-with-memc-module:$PATH prove -r t
</pre>
<p>This module will create a temporary server root under t/servroot/ of the current working directory and starts and uses the nginx executable in the PATH environment.</p>
<p>You will often want to look into <i>t/servroot/logs/error.log</i> when things go wrong ;)</p> <h3>User Guide</h3>
<p>You can find a comprehensive user guide on this test framework in my upcoming book &quot;Programming OpenResty&quot;:</p>
<p>&lt;https://openresty.gitbooks.io/programming-openresty/content/testing/index.html&gt;</p> <h3>Features inherited from Test::Base</h3>
<p>All the features of Test::Base are inherited since it is an ancestor class of this module anyway.</p>
<p>Still we would highlight some of the inherited features here for those unfamiliar with Test::Base.</p>
<p><i>Meta sections</i></p>
<dl> 
<dt>&quot;--- ONLY&quot;</dt> 
<dd>Runs the surrounding test block only. You need to remember removing &quot;--- ONLY&quot; before committing your changes though. Don't worry, the test scaffold would warn you loudly on the console when you left a &quot;--- ONLY&quot; in some test file. <p>It is also very intuitive for the developer's workflow. One does not have to specify a (unique) test name on the command-line; just find the block in the editor, insert a &quot;--- ONLY&quot; line right away, and run the current test file immediately (for Vim users, the final step is as simple as entering &quot;:!prove %&quot; where &quot;:!&quot; is the Vim way of running an external shell command and &quot;%&quot; would get substituted with the current file being edited in Vim's buffer).</p> <p>This is definitely one of the most useful and frequently used features.</p> </dd> 
<dt>&quot;--- SKIP&quot;</dt> 
<dd>Skips the surrounding test block unconditionally. You can use &quot;--- skip_nginx&quot; and &quot;--- skip_nginx2&quot; providied by this module (see their documentation below) to conditionally skip tests according to the current NGINX server versions. You can also use &quot;--- skip_openssl&quot; (see its documentation below) to conditionally skip tests according to the current OpenSSL version.</dd>
</dl>
<p><i>Filters</i></p>
<p>We can use filters to preprocess the values of our blocks, which can make specifying special values much easier.</p>
<p>For example, we could chop off the last new-line character (if any) of the current section value by specifying the &quot;chomp&quot; filter, like this:</p>

<pre>    --- response_body chomp
    Hello world!
</pre>
<p>Without the &quot;chomp&quot; filter, the value of the &quot;response_body&quot; section would take a trailing new line.</p>
<p>We list some of the common filters below (please keep in mind that one can define custom filters!)</p>
<dl> 
<dt>&quot;chomp&quot;</dt> 
<dd>Remove the last character if it is a newline.</dd> 
<dt>&quot;chop&quot;</dt> 
<dd>Remove the last character no matter what it is.</dd> 
<dt>&quot;eval&quot;</dt> 
<dd>Treat the section value as a Perl source code snippet, evaluate it right away, and use the returned value of the Perl code snippet (usually being the value of the last expression). <p>This is very useful for specifying non-printable characters in section values, as in</p>  <pre>    --- response_body eval
    &quot;I don't know what \0 is.\n&quot;
    </pre> </dd>
</dl> <h2>Exported Perl Functions</h2>
<p>The following Perl functions are exported by default:</p> <h3>run_tests</h3>
<p>This is the main entry point of the test scaffold. Calling this Perl function before &quot;__DATA__&quot; makes all the tests run. Other configuration Perl functions <i>must</i> be called before calling this &quot;run_tests&quot; function.</p> <h3>no_shuffle</h3>
<p>By default, the test scaffold always shuffles the order of the test blocks automatically. Calling this function before calling &quot;run_tests&quot; will disable the shuffling.</p> <h3>use_hup</h3>
<p>Calling this function before calling &quot;run_tests&quot; will make the current test scaffold behave as if &quot;TEST_NGINX_USE_HUP&quot; was set to 1.</p> <h3>no_long_string</h3>
<p>By default, failed string equality test will use the Test::LongString module to generate the error message. Calling this function before calling &quot;run_tests&quot; will turn this off.</p> <h3>no_diff</h3>
<p>When the &quot;no_long_string&quot; function is called, the &quot;Text::Diff&quot; module will be used to generate a diff for failed string equality test. Calling this &quot;no_diff&quot; function before calling &quot;run_tests&quot; will turn this diff output format off and just generate the raw &quot;got&quot; text and &quot;expected&quot; text.</p> <h3>worker_connections</h3>
<p>Call this function before calling &quot;run_tests&quot; to set the Nginx's &quot;worker_connections&quot; configuration value. For example,</p>

<pre>    worker_connections(1024);
    run_tests();
</pre>
<p>Default to 64.</p> <h3>repeat_each</h3>
<p>Call this function with an integer argument before run_tests() to ask the test scaffold to run the specified number of duplicate requests for each test block. When it is called without argument, it returns the current setting.</p>
<p>Default to 1.</p> <h3>shutdown_error_log</h3>
<p>You can use this section to check the error log generated during nginx exit.</p>
<p>For example,</p>

<pre>    --- shutdown_error_log
    cleanup resolver
</pre>
<p>or an example for using an array value,</p>

<pre>    --- shutdown_error_log eval
    [&quot;cleanup&quot;, &quot;resolver&quot;]
</pre>
<p><b>WARNING:</b> skip the shutdown_error_log tests under the HUP reload mode.</p> <h3>no_shutdown_error_log</h3>
<p>Very much like the &quot;--- shutdown_error_log&quot; section, but does the opposite test, i.e., pass only when the specified patterns of lines do not appear in the <i>error.log</i> file at all.</p>
<p>Here is an example:</p>

<pre>    --- no_shutdown_error_log
    [error]
</pre>
<p>This test will fail when any of the line in the <i>error.log</i> file contains the string &quot;[error]&quot;.</p> <h3>env_to_nginx</h3>
<p>Specify additional system environmnt variables to be passed into the nginx server.</p>
<p>For example,</p>

<pre>    env_to_nginx(&quot;foo&quot;, &quot;bar=123&quot;, &quot;baz=hello world&quot;);
    run_tests();
</pre>
<p>will result in the following lines to be inserted into the resulting <i>nginx.conf</i> file generated by the test scaffold:</p>

<pre>    env foo;
    env bar=123;
    env 'baz=hello world';
</pre>
<p>The latter two are examples of setting values directly to the environments. You can also set values directly on the Perl land, before calling this &quot;env_to_nginx&quot; function, for instance,</p>

<pre>    $ENV{baz} = 'hello world';
    env_to_nginx(&quot;baz&quot;);
</pre>
<p>If you just want to pass certain environments to a particular test case (or test block), you can just use the &quot;--- main_config&quot; secion directly. For example,</p>

<pre>    --- main_config
    env foo;
    env bar=123;
</pre>
<p>You can check out nginx's official document on its &quot;env&quot; directive below:</p>
<p>&lt;http://nginx.org/r/env&gt;</p>
<p>By default, only the following environments are passed:</p>
<ul> <li>MOCKEAGAIN_VERBOSE</li> <li>MOCKEAGAIN</li> <li>MOCKEAGAIN_WRITE_TIMEOUT_PATTERN</li> <li>LD_PRELOAD</li> <li>LD_LIBRARY_PATH</li> <li>DYLD_INSERT_LIBRARIES</li> <li>DYLD_FORCE_FLAT_NAMESPACE</li> <li>ASAN_OPTIONS</li> <li>MOCKNOEAGAIN_VERBOSE</li> <li>MOCKNOEAGAIN</li>
</ul> <h3>workers</h3>
<p>Call this function before run_tests() to configure Nginx's &quot;worker_processes&quot; directive's value. For example,</p>

<pre>    workers(2);
</pre>
<p>Default to 1.</p> <h3>master_on</h3>
<p>Call this function before run_tests() to turn on the Nginx master process.</p>
<p>By default, the master process is not enabled unless in the &quot;HUP reload&quot; testing mode.</p> <h3>log_level</h3>
<p>Call this function before run_tests() to set the default error log filtering level in Nginx.</p>
<p>This global setting can be overridden by the per-test-block &quot;--- log_level&quot; sections.</p>
<p>Default to &quot;debug&quot;.</p> <h3>check_accum_error_log</h3>
<p>Make &quot;--- error_log&quot; and &quot;--- no_error_log&quot; check accumulated error log across duplicate requests controlled by &quot;repeat_each&quot;. By default, only the error logs belonging to the individual &quot;repeat_each&quot; request is tested.</p> <h3>no_root_location</h3>
<p>By default, the Nginx configuration file generated by the test scaffold automatically emits a &quot;location /&quot;. Calling this function before run_tests() disables this behavior such that the test blocks can have their own root locations.</p> <h3>bail_out</h3>
<p>Aborting the whole test session (not just the current test file) with a specified message.</p>
<p>This function will also do all the necessary cleanup work. So always use this function instead of calling Test::More::BAIL_OUT() directly.</p>
<p>For example,</p>

<pre>    bail_out(&quot;something bad happened!&quot;);
</pre> <h3>add_test_cleanup_handler</h3>
<p>Register custom cleanup handler for the current perl/prove process by specifying a Perl subroutine object as the argument.</p>
<p>For example,</p>

<pre>    add_test_cleanup_handler(sub ($block) {
        print $block-&gt;name, &quot; finish&quot;;
    });
</pre> <h3>add_cleanup_handler</h3>
<p>Register custom cleanup handler for the current perl/prove process by specifying a Perl subroutine object as the argument.</p>
<p>For example,</p>

<pre>    add_cleanup_handler(sub {
        kill INT =&gt; $my_own_child_pid;
        $my_own_socket-&gt;close()
    });
</pre> <h3>add_block_preprocessor</h3>
<p>Add a custom Perl preprocessor to each test block by specifying a Perl subroutine object as the argument.</p>
<p>The processor subroutine is always run right before processing the test block.</p>
<p>This mechanism can be used to add custom sections or modify existing ones.</p>
<p>For example,</p>

<pre>    add_block_preprocessor(sub {
        my $block = shift;
        # use &quot;--- req_headers&quot; for &quot;--- more_Headers&quot;:
        $block-&gt;set_value(&quot;more_headers&quot;, $block-&gt;req_headers);
        # initialize external dependencies like memcached services here...
    });
</pre>
<p>We can leverage this feature to specify a default value for one or more sections in a single test file. For instance,</p>

<pre>    use Test::Nginx::Socket 'no_plan';
    add_block_preprocessor(sub {
        my $block = shift;
        if (!defined $block-&gt;config) {
            $block-&gt;set_value(&quot;config&quot;, &lt;&lt;'_END_');
    location = /t {
        echo $arg_a;
    }
    _END_
        }
    });
    run_tests();
    __DATA__
    === TEST 1:
    --- request
        GET /t?a=3
    --- response_body
    3
    === TEST 2:
    --- request
        GET /t?a=blah
    --- response_body
    blah
    === TEST 3:
    --- config
        location = /t {
            echo ok;
        }
    --- request
        GET /t?a=blah
    --- response_body
    ok
</pre>
<p>Here all the test blocks in this file have a default &quot;--- config&quot; section configured. Some of the test blocks can still specify its own &quot;--- config&quot; section to override the default, as in the `TEST 3` test block above.</p>
<p>You can also make the defaults applicable to all the test files. Just create a subclass of Test::Nginx::Socket (or one of its subclasses like Test::Nginx::Socket::Lua, as in,</p>

<pre>    package t::MyTester;
    use Test::Nginx::Socket -Base;
    add_block_preprocessor(sub {
        my $block = shift;
        if (!defined $block-&gt;config) {
            $block-&gt;set_value(&quot;config&quot;, &lt;&lt;'_END_');
    location = /t {
        echo $arg_a;
    }
    _END_
        }
    });
    1;
</pre>
<p>Save this as file <i>t/MyTester.pm</i>. And then in one of your test file:</p>

<pre>    use t::MyTester 'no_plan';
    run_tests();
    __DATA__
    === TEST 1:
    --- request
        GET /t?a=3
    --- response_body
    3
    === TEST 2:
    --- request
        GET /t?a=blah
    --- response_body
    blah
</pre>
<p>You can do the same with the &quot;--- http_config&quot; section, or even inventing your own new sections. This is very powerful.</p> <h3>add_response_body_check</h3>
<p>Add custom checks for testing response bodies by specifying a Perl subroutine object as the argument.</p>
<p>Below is an example for doing HTML title checks:</p>

<pre>    add_response_body_check(sub {
            my ($block, $body, $req_idx, $repeated_req_idx, $dry_run) = @_;
            my $name = $block-&gt;name;
            my $expected_title = $block-&gt;resp_title;
            if ($expected_title &amp;&amp; !ref $expected_title) {
                $expected_title =~ s/^\s*|\s*$//gs;
            }
            if (defined $expected_title) {
                SKIP: {
                    skip &quot;$name - resp_title - tests skipped due to $dry_run&quot;, 1 if $dry_run;
                    my $title;
                    if ($body =~ m{&lt;\s*title\s*&gt;\s*(.*?)&lt;\s*/\s*title\s*&gt;}) {
                        $title = $1;
                        $title =~ s/\s*$//s;
                    }
                    is_str($title, $expected_title,
                           &quot;$name - resp_title (req $repeated_req_idx)&quot; );
                }
            }
        });
</pre> <h3>is_str</h3>
<p>Performs intelligent string comparison subtests which honors both &quot;no_long_string&quot; and regular expression references in the &quot;expected&quot; argument.</p> <h2>Sections supported</h2>
<p>The following sections are supported:</p> <h3>http2</h3>
<p>Enforces the test scaffold to use the HTTP/2 wire protocol to send the test request.</p>
<p>Under the hood, the test scaffold uses the `curl` command-line utility to do the wire communication with the NGINX server. The `curl` utility must be recent enough to support &quot;--http2-prior-knowledge&quot; command-line options.</p>
<p><b>WARNING:</b> not all the sections and features are supported when this &quot;--- http2&quot; section is specified. For example, this section cannot be used with &quot;--- pipelined_requests&quot; or &quot;--- raw_request&quot;.</p>
<p>See also the TEST_NGINX_USE_HTTP2 system environment for the &quot;http2&quot; test mode.</p> <h3>curl_protocol</h3>
<p>Set protocol (such as http/https) when sending request using 'curl'.</p> <h3>curl_options</h3>
<p>Add extra command line options when using 'curl' to send request.</p>
<p>Below is an example for sending an insecure https request using 'curl':</p>

<pre>    --- http2
    --- curl_options: -k
    --- curl_protocol: https
    --- request
        GET /ping
</pre> <h3>curl_error</h3>
<p>The expected curl error. <br/> --- curl_error</p> <h3>config</h3>
<p>Content of this section will be included in the &quot;server&quot; part of the generated config file. This is the place where you want to put the &quot;location&quot; directive enabling the module you want to test. Example:</p>

<pre>        location /echo {
            echo_before_body hello;
            echo world;
        }
</pre>
<p>Sometimes you simply don't want to bother copying ten times the same configuration for the ten tests you want to run against your module. One way to do this is to write a config section only for the first test in your &quot;.t&quot; file. All subsequent tests will re-use the same config. Please note that this depends on the order of test, so you should run &quot;prove&quot; with variable &quot;TEST_NGINX_NO_SHUFFLE=1&quot; (see below for more on this variable).</p>
<p>Please note that config section goes through environment variable expansion provided the variables to expand start with TEST_NGINX. So, the following is a perfectly legal (provided &quot;TEST_NGINX_HTML_DIR&quot; is set correctly):</p>

<pre>    location /main {
        echo_subrequest POST /sub -f $TEST_NGINX_HTML_DIR/blah.txt;
    }
</pre> <h3>http_config</h3>
<p>Content of this section will be included in the &quot;http&quot; part of the generated config file. This is the place where you want to put the &quot;upstream&quot; directive you might want to test. Example:</p>

<pre>    upstream database {
        postgres_server     127.0.0.1:$TEST_NGINX_POSTGRESQL_PORT
                            dbname=ngx_test user=ngx_test
                            password=wrong_pass;
    }
</pre>
<p>As you guessed from the example above, this section goes through environment variable expansion (variables have to start with TEST_NGINX).</p> <h3>main_config</h3>
<p>Content of this section will be included in the &quot;main&quot; part (or toplevel) of the generated config file. This is very rarely used, except if you are testing nginx core itself. Everything in &quot;--- main_config&quot; will be put before the &quot;http {}&quot; block generated automatically by the test scaffold.</p>
<p>This section goes through environment variable expansion (variables have to start with TEST_NGINX).</p> <h3>post_main_config</h3>
<p>Similar to &quot;main_config&quot;, but the content will be put <i>after</i> the &quot;http {}&quot; block generated by this module.</p> <h3>server_name</h3>
<p>Specify a custom server name (via the &quot;server_name&quot; nginx config directive) for the current test block. Default to &quot;localhost&quot;.</p> <h3>init</h3>
<p>Run a piece of Perl code specified as the content of this &quot;--- init&quot; section before running the tests for the blocks. Note that it is only run once before *all* the repeated requests for this test block.</p> <h3>post_setup_server_root</h3>
<p>Run a piece of Perl code specified as the content of this &quot;--- post_setup_server_root&quot; section to customization the test nginx instance for testing. Unlike &quot;--- init&quot; section, &quot;--- post_setup_server_root&quot; will preserve the changes in &quot;servroot/conf&quot;.</p>
<p>In its most basic form, this section looks like that:</p>

<pre>    --- post_setup_server_root
    use Cwd qw(cwd);
    my $root_dir = cwd();
    `ln -sf ${root_dir}/t/data/mime.types ${root_dir}/t/servroot/conf/mime.types`;
</pre>
<p>This will create a symbolic link for file &quot;mime.types&quot;, allow nginx to loading it by &quot;include mime.types;&quot;</p> <h3>request</h3>
<p>This is probably the most important section. It defines the request(s) you are going to send to the nginx server. It offers a pretty powerful grammar which we are going to walk through one example at a time.</p>
<p>In its most basic form, this section looks like that:</p>

<pre>    --- request
    GET
</pre>
<p>This will just do a GET request on the root (i.e. /) of the server using HTTP/1.1.</p>
<p>Of course, you might want to test something else than the root of your web server and even use a different version of HTTP. This is possible:</p>

<pre>    --- request
    GET /foo HTTP/1.0
</pre>
<p>Please note that specifying HTTP/1.0 will not prevent Test::Nginx from sending the &quot;Host&quot; header. Actually Test::Nginx always sends 2 headers: &quot;Host&quot; (with value localhost) and &quot;Connection&quot; (with value &quot;close&quot; for simple requests and keep-alive for all but the last pipelined_requests).</p>
<p>You can also add a content to your request:</p>

<pre>    --- request
    POST /foo
    Hello world
</pre>
<p>Test::Nginx will automatically calculate the content length and add the corresponding header for you.</p>
<p>This being said, as soon as you want to POST real data, you will be interested in using the more_headers section and using the power of Test::Base filters to urlencode the content you are sending. Which gives us a slightly more realistic example:</p>

<pre>    --- more_headers
    Content-type: application/x-www-form-urlencoded
    --- request eval
    use URI::Escape;
    &quot;POST /rrd/foo
    value=&quot;.uri_escape(&quot;N:12345&quot;)
</pre>
<p>Sometimes a test is more than one request. Typically you want to POST some data and make sure the data has been taken into account with a GET. You can do it using arrays:</p>

<pre>    --- request eval
    [&quot;POST /users
    name=foo&quot;, &quot;GET /users/foo&quot;]
</pre>
<p>This way, REST-like interfaces are pretty easy to test.</p>
<p>When you develop nifty nginx modules you will eventually want to test things with buffers and &quot;weird&quot; network conditions. This is where you split your request into network packets:</p>

<pre>    --- request eval
    [[&quot;POST /users\nna&quot;, &quot;me=foo&quot;]]
</pre>
<p>Here, Test::Nginx will first send the request line, the headers it automatically added for you and the first two letters of the body (&quot;na&quot; in our example) in ONE network packet. Then, it will send the next packet (here it's &quot;me=foo&quot;). When we talk about packets here, this is not exactly correct as there is no way to guarantee the behavior of the TCP/IP stack. What Test::Nginx can guarantee is that this will result in two calls to &quot;syswrite&quot;.</p>
<p>A good way to make <i>almost</i> sure the two calls result in two packets is to introduce a delay (let's say 2 seconds)before sending the second packet:</p>

<pre>    --- request eval
    [[&quot;POST /users\nna&quot;, {value =&gt; &quot;me=foo&quot;, delay_before =&gt; 2}]]
</pre>
<p>Of course, everything can be combined till your brain starts boiling ;) :</p>

<pre>    --- request eval
    use URI::Escape;
    my $val=&quot;value=&quot;.uri_escape(&quot;N:12346&quot;);
    [[&quot;POST /rrd/foo
    &quot;.substr($val, 0, 6),
    {value =&gt; substr($val, 6, 5), delay_before=&gt;5},
    substr($val, 11)],  &quot;GET /rrd/foo&quot;]
</pre>
<p>Adding comments before the actual request spec is also supported, for example,</p>

<pre>   --- request
   # this request contains the URI args
   # &quot;foo&quot; and &quot;bar&quot;:
   GET /api?foo=1&amp;bar=2
</pre> <h3>request_eval</h3>
<p>Use of this section is deprecated and tests using it should replace it with a &quot;request&quot; section with an &quot;eval&quot; filter. More explicitly:</p>

<pre>    --- request_eval
    &quot;POST /echo_body
    hello\x00\x01\x02
    world\x03\x04\xff&quot;
</pre>
<p>should be replaced by:</p>

<pre>    --- request eval
    &quot;POST /echo_body
    hello\x00\x01\x02
    world\x03\x04\xff&quot;
</pre> <h3>pipelined_requests</h3>
<p>Specify pipelined requests that use a single keep-alive connection to the server.</p>
<p>Here is an example from ngx_lua's test suite:</p>

<pre>    === TEST 7: discard body
    --- config
        location = /foo {
            content_by_lua '
                ngx.req.discard_body()
                ngx.say(&quot;body: &quot;, ngx.var.request_body)
            ';
        }
        location = /bar {
            content_by_lua '
                ngx.req.read_body()
                ngx.say(&quot;body: &quot;, ngx.var.request_body)
            ';
        }
    --- pipelined_requests eval
    [&quot;POST /foo
    hello, world&quot;,
    &quot;POST /bar
    hiya, world&quot;]
    --- response_body eval
    [&quot;body: nil\n&quot;,
    &quot;body: hiya, world\n&quot;]
</pre> <h3>more_headers</h3>
<p>Adds the content of this section as headers to the request being sent. Example:</p>

<pre>    --- more_headers
    X-Foo: blah
</pre>
<p>This will add &quot;X-Foo: blah&quot; to the request (on top of the automatically generated headers like &quot;Host&quot;, &quot;Connection&quot; and potentially &quot;Content-Length&quot;).</p> <h3>curl</h3>
<p>When this section is specified, the test scaffold will try generating a &quot;curl&quot; command line for the (first) test request.</p>
<p>For example,</p>

<pre>    --- request
    GET /foo/bar?baz=3
    --- more_headers
    X-Foo: 3
    User-Agent: openresty
    --- curl
</pre>
<p>will produce the following line (to &quot;stderr&quot;) while running this test block:</p>

<pre>    # curl -i -sS -H 'X-Foo: 3' -A openresty 'http://127.0.0.1:1984/foo/bar?baz=3'
</pre>
<p>You need to remember to set the &quot;TEST_NGINX_NO_CLEAN&quot; environment to 1 to prevent the nginx and other processes from quitting automatically upon test exits.</p> <h3>response_body_filters</h3>
<p>Transforms the value of the <i>actual</i> response body data through a series of filters, before being matched against the expected response body data specified by the &quot;response_body&quot; or &quot;response_body_like&quot; sections.</p>
<p>The filters can be specified either as names (for builtin filters) or as arbitrary Perl subroutine references.</p>
<p>The following builtin filter names are supported:</p>
<dl> 
<dt>md5_hex</dt> 
 
<dt>sha1_hex</dt> 
 
<dt>length</dt> 
 
<dt>uc</dt> 
 
<dt>lc</dt> 
 
<dt>ucfirst</dt> 
 
<dt>lcfirst</dt> 

</dl>
<p>Their meanings are self-explanatory.</p>
<p>Here is an example:</p>

<pre>    === TEST 1:
    --- config
        location = /t {
            echo hello;
        }
    --- request
        GET /t
    --- response_body_filters
    uc
    --- response_body
    HELLO
</pre>
<p>Here the actual response body data, &quot;hello&quot;, will go through the fitler, &quot;uc&quot;, to become all-upper-case, before getting matched against the expected pattern specified by the &quot;response_body&quot; section, &quot;HELLO&quot;.</p>
<p>The example above can be rewritten by using raw Perl subroutine reference values:</p>

<pre>    === TEST 1:
    --- config
        location = /t {
            echo hello;
        }
    --- request
        GET /t
    --- response_body_filters eval
    \&amp;CORE::uc
    --- response_body
    HELLO
</pre>
<p>To reference builtin Perl functions like &quot;\&amp;CORE::uc&quot; and &quot;\&amp;CORE::lc&quot;, you need at least perl 5.16.</p>
<p>Multiple builtin filter names can be specified at the same time and they will be applied in order. For example,</p>

<pre>    === TEST 2:
    --- config
        location = /t {
            echo hello;
        }
    --- request
        GET /hello
    --- response_body_filters
    uc lc
    --- response_body
    hello
</pre>
<p>If the response_body_filters value can also be an array reference, mostly useful for specifying multiple Perl subroutine references as the filters:</p>

<pre>    === TEST 3:
    --- config
        location = /t {
            echo hello;
        }
    --- request
        GET /hello
    --- response_body_filters eval
    [\&amp;CORE::uc, \&amp;CORE::lc]
    --- response_body
    hello
</pre>
<p>If the response_body_filters value can also be an two-dimensional array reference, it means the actual response body data will be &quot;isolatedly&quot; applied by the indexed array's filters:</p>

<pre>    === TEST 4:
    --- config
        location = /t {
            echo hello;
        }
    --- request eval
        ['GET /t', 'GET /t']
    --- response_body_filters eval
    [[\&amp;CORE::uc, \&amp;CORE::lc], [\&amp;CORE::uc]]
    --- response_body eval
    ['hello', 'HELLO']
</pre> <h3>response_body_json_sort</h3>
<p>Because the order of the json string output by the lua-cjson is uncertain. In order to compare the output result, we need to sort the response body.</p>

<pre>    --- response_body_json_sort
    --- response_body
    {&quot;a&quot;: 1, &quot;b&quot;: 2}
</pre> <h3>response_body</h3>
<p>The expected value for the body of the submitted request.</p>

<pre>    --- response_body
    hello
</pre>
<p>If the test is made of multiple requests, then the response_body <b>MUST</b> be an array and each request <b>MUST</b> return the corresponding expected body:</p>

<pre>    --- request eval
    [&quot;GET /hello&quot;, &quot;GET /world&quot;]
    --- response_body eval
    [&quot;hello&quot;, &quot;world&quot;]
</pre> <h3>response_body_eval</h3>
<p>Use of this section is deprecated and tests using it should replace it with a &quot;request&quot; section with an &quot;eval&quot; filter. Therefore:</p>

<pre>    --- response_body_eval
    &quot;hello\x00\x01\x02
    world\x03\x04\xff&quot;
</pre>
<p>should be replaced by:</p>

<pre>    --- response_body eval
    &quot;hello\x00\x01\x02
    world\x03\x04\xff&quot;
</pre> <h3>response_body_like</h3>
<p>The body returned by the request MUST match the pattern provided by this section. Example:</p>

<pre>    --- response_body_like
    ^elapsed 0\.00[0-5] sec\.$
</pre>
<p>If the test is made of multiple requests, then response_body_like <b>MUST</b> be an array and each request <b>MUST</b> match the corresponding pattern.</p> <h3>response_body_unlike</h3>
<p>Just like &quot;response_body_like&quot; but this test only pass when the specified pattern does <i>not</i> match the actual response body data.</p> <h3>response_headers</h3>
<p>The headers specified in this section are in the response sent by nginx.</p>

<pre>    --- response_headers
    Content-Type: application/x-resty-dbd-stream
</pre>
<p>Of course, you can specify many headers in this section:</p>

<pre>    --- response_headers
    X-Resty-DBD-Module:
    Content-Type: application/x-resty-dbd-stream
</pre>
<p>The test will be successful only if all headers are found in the response with the appropriate values.</p>
<p>If the test is made of multiple requests, then response_headers <b>MUST</b> be an array and each element of the array is checked against the response to the corresponding request.</p> <h3>response_headers_like</h3>
<p>The value of the headers returned by nginx match the patterns.</p>

<pre>    --- response_headers_like
    X-Resty-DBD-Module: ngx_drizzle \d+\.\d+\.\d+
    Content-Type: application/x-resty-dbd-stream
</pre>
<p>This will check that the response's &quot;Content-Type&quot; is application/x-resty-dbd-stream and that the &quot;X-Resty-DBD-Module&quot; matches &quot;ngx_drizzle \d+\.\d+\.\d+&quot;.</p>
<p>The test will be successful only if all headers are found in the response and if the values match the patterns.</p>
<p>If the test is made of multiple requests, then response_headers_like <b>MUST</b> be an array and each element of the array is checked against the response to the corresponding request.</p> <h3>raw_response_headers_like</h3>
<p>Checks the headers part of the response against this pattern. This is particularly useful when you want to write tests of redirect functions that are not bound to the value of the port your nginx server (under test) is listening to:</p>

<pre>    --- raw_response_headers_like: Location: http://localhost(?::\d+)?/foo\r\n
</pre>
<p>As usual, if the test is made of multiple requests, then raw_response_headers_like <b>MUST</b> be an array.</p> <h3>raw_response_headers_unlike</h3>
<p>Just like &quot;raw_response_headers_like&quot; but the subtest only passes when the regex does <i>not</i> match the raw response headers string.</p> <h3>error_code</h3>
<p>The expected value of the HTTP response code. If not set, this is assumed to be 200. But you can expect other things such as a redirect:</p>

<pre>    --- error_code: 302
</pre>
<p>If the test is made of multiple requests, then error_code <b>MUST</b> be an array with the expected value for the response status of each request in the test.</p> <h3>error_code_like</h3>
<p>Just like &quot;error_code&quot;, but accepts a Perl regex as the value, for example:</p>

<pre>    --- error_code_like: ^(?:500)?$
</pre>
<p>If the test is made of multiple requests, then error_code_like <b>MUST</b> be an array with the expected value for the response status of each request in the test.</p> <h3>timeout</h3>
<p>Specify the timeout value (in seconds) for the HTTP client embedded into the test scaffold. This has nothing to do with the server side configuration. When the timeout expires, the test scaffold will immediately close the socket for connecting to the Nginx server being tested.</p>
<p>Note that, just as almost all the timeout settings in the Nginx world, this timeout also specifies the maximum waiting time between two successive I/O events on the same socket handle, rather than the total waiting time for the current socket operation.</p>
<p>When the timeout setting expires, a test failure will be triggered with the message &quot;ERROR: client socket timed out - TEST NAME&quot;, unless you have specified &quot;--- abort&quot; at the same time.</p>
<p>Here is an example:</p>

<pre>    === TEST 1: test timeout
    --- location
        location = /t {
            echo_sleep 1;
            echo ok;
        }
    --- request
        GET /t
    --- response_body
    ok
    --- timeout: 1.5
</pre>
<p>An optional time unit can be specified, for example,</p>

<pre>    --- timeout: 50ms
</pre>
<p>Acceptable time units are &quot;s&quot; (seconds) and &quot;ms&quot; (milliseconds). If no time unit is specified, then default to seconds.</p>
<p>Default to 3s.</p> <h3>error_log_file</h3>
<p>Specify the global error log file for the current test block only.</p>
<p>Right now, it will not affect the &quot;--- error_log&quot; section and etc accordingly.</p> <h3>error_log</h3>
<p>Checks if the pattern or multiple patterns all appear in lines of the <i>error.log</i> file.</p>
<p>For example,</p>

<pre>    === TEST 1: matched with j
    --- config
        location /re {
            content_by_lua '
                m = ngx.re.match(&quot;hello, 1234&quot;, &quot;([0-9]+)&quot;, &quot;j&quot;)
                if m then
                    ngx.say(m[0])
                else
                    ngx.say(&quot;not matched!&quot;)
                end
            ';
        }
    --- request
        GET /re
    --- response_body
    1234
    --- error_log: pcre JIT compiling result: 1
</pre>
<p>Then the substring &quot;pcre JIT compiling result: 1&quot; must appear literally in a line of <i>error.log</i>.</p>
<p>Multiple patterns are also supported, for example:</p>

<pre>    --- error_log eval
    [&quot;abc&quot;, qr/blah/]
</pre>
<p>then the substring &quot;abc&quot; must appear literally in a line of <i>error.log</i>, and the regex &quot;qr/blah&quot; must also match a line in <i>error.log</i>.</p>
<p>By default, only the part of the error logs corresponding to the current request is checked. You can make it check accumulated error logs by calling the &quot;check_accum_error_log&quot; Perl function before calling &quot;run_tests&quot; in the boilerplate Perl code above the &quot;__DATA__&quot; line.</p> <h3>access_log</h3>
<p>Similar to the error_log section, but for asserting appearance of patterns in the nginx access log file.</p>
<p>Below is an example:</p>

<pre>    === TEST 1: check access log
    --- config
        location /t {
            content_by_lua_block {
                ngx.say(&quot;hello&quot;)
            }
        }
    --- request
    GET /t
    --- response_body
    hello
    --- access_log
    GET /t
</pre> <h3>no_access_log</h3>
<p>Similar to the no_error_log section, but for asserting appearance of patterns in the nginx access log file.</p>
<p>Below is an example:</p>

<pre>    === TEST 1: check access log
    --- config
        location /t {
            content_by_lua_block {
                ngx.say(&quot;hello&quot;)
            }
        }
    --- request
    GET /t
    --- response_body
    hello
    --- no_access_log
    GET /p
</pre> <h3>abort</h3>
<p>Makes the test scaffold not to treat &quot;--- timeout&quot; expiration as a test failure.</p> <h3>shutdown</h3>
<p>Perform a &quot;shutdown&quot;() operation on the client socket connecting to Nginx as soon as sending out all the request data. This section takes an (optional) integer value for the argument to the &quot;shutdown&quot; function call. For example,</p>

<pre>    --- shutdown: 1
</pre>
<p>will make the connection stop sending data, which is the default.</p> <h3>no_error_log</h3>
<p>Very much like the &quot;--- error_log&quot; section, but does the opposite test, i.e., pass only when the specified patterns of lines do not appear in the <i>error.log</i> file at all.</p>
<p>Here is an example:</p>

<pre>    --- no_error_log
    [error]
</pre>
<p>This test will fail when any of the line in the <i>error.log</i> file contains the string &quot;[error]&quot;.</p>
<p>Just like the &quot;--- error_log&quot; section, one can also specify multiple patterns:</p>

<pre>    --- no_error_log eval
    [&quot;abc&quot;, qr/blah/]
</pre>
<p>Then if any line in <i>error.log</i> contains the string &quot;abc&quot; or match the Perl regex &quot;qr/blah/&quot;, then the test will fail.</p> <h3>grep_error_log</h3>
<p>This section specifies the Perl regex pattern for filtering out the Nginx error logs.</p>
<p>You can specify a verbatim substring being matched in the error log messages, as in</p>

<pre>    --- grep_error_log chop
    some thing we want to see
</pre>
<p>or specify a Perl regex object to match against the error log message lines, as in</p>

<pre>    --- grep_error_log eval
    qr/something should be: \d+/
</pre>
<p>All the matched substrings in the error log messages will be concatenated by a newline character as a whole to be compared with the value of the &quot;--- grep_error_log_out&quot; section.</p> <h3>grep_error_log_out</h3>
<p>This section contains the expected output for the filtering operations specified by the &quot;--- grep_error_log&quot; section.</p>
<p>If the filtered output varies among the repeated requests (specified by the &quot;repeat_each&quot; function, then you can specify a Perl array as the value, as in</p>

<pre>    --- grep_error_log_out eval
    [&quot;output for req 0&quot;, &quot;output for req 1&quot;]
</pre> <h3>log_level</h3>
<p>Overrides the default error log level for the current test block.</p>
<p>For example:</p>

<pre>    --- log_level: debug
</pre>
<p>The default error log level can be specified in the Perl code by calling the log_level() function, as in</p>

<pre>    use Test::Nginx::Socket;
    repeat_each(2);
    plan tests =&gt; repeat_each() * (3 * blocks());
    log_level('warn');
    run_tests();
    __DATA__
    ...
</pre> <h3>raw_request</h3>
<p>The exact request to send to nginx. This is useful when you want to test some behaviors that are not available with &quot;request&quot; such as an erroneous &quot;Content-Length&quot; header or splitting packets right in the middle of headers:</p>

<pre>    --- raw_request eval
    [&quot;POST /rrd/taratata HTTP/1.1\r
    Host: localhost\r
    Connection: close\r
    Content-Type: application/&quot;,
    &quot;x-www-form-urlencoded\r
    Content-Length:15\r\n\r\nvalue=N%3A12345&quot;]
</pre>
<p>This can also be useful to tests &quot;invalid&quot; request lines:</p>

<pre>    --- raw_request
    GET /foo HTTP/2.0 THE_FUTURE_IS_NOW
</pre> <h3>http09</h3>
<p>Specifies that the HTTP 0.9 protocol is used. This affects how &quot;Test::Nginx::Socket&quot; parses the response.</p>
<p>Below is an example from ngx_headers_more module's test suite:</p>

<pre>    === TEST 38: HTTP 0.9 (set)
    --- config
        location /foo {
            more_set_input_headers 'X-Foo: howdy';
            echo &quot;x-foo: $http_x_foo&quot;;
        }
    --- raw_request eval
    &quot;GET /foo\r\n&quot;
    --- response_headers
    ! X-Foo
    --- response_body
    x-foo:
    --- http09
</pre> <h3>ignore_response</h3>
<p>Do not attempt to parse the response or run the response related subtests.</p> <h3>reload_fails</h3>
<p>Allows the NGINX HUP reload fails, which means that the server will still use the previous test block's nginx configuration.</p>
<p>This only makes sense in the HUP reload testing mode.</p> <h3>user_files</h3>
<p>With this section you can create a file that will be copied in the html directory of the nginx server under test. For example:</p>

<pre>    --- user_files
    &gt;&gt;&gt; blah.txt
    Hello, world
</pre>
<p>will create a file named &quot;blah.txt&quot; in the html directory of the nginx server tested. The file will contain the text &quot;Hello, world&quot;.</p>
<p>Multiple files are supported, for example,</p>

<pre>    --- user_files
    &gt;&gt;&gt; foo.txt
    Hello, world!
    &gt;&gt;&gt; bar.txt
    Hello, heaven!
</pre>
<p>An optional last modified timestamp (in elpased seconds since Epoch) is supported, for example,</p>

<pre>    --- user_files
    &gt;&gt;&gt; blah.txt 199801171935.33
    Hello, world
</pre>
<p>It's also possible to specify a Perl data structure for the user files to be created, for example,</p>

<pre>    --- user_files eval
    [
        [ &quot;foo.txt&quot; =&gt; &quot;Hello, world!&quot;, 199801171935.33 ],
        [ &quot;bar.txt&quot; =&gt; &quot;Hello, heaven!&quot; ],
    ]
</pre> <h3>skip_eval</h3>
<p>Skip the specified number of subtests (in the current test block) if the result of running a piece of Perl code is true.</p>
<p>The format for this section is</p>

<pre>    --- skip_eval
    &lt;subtest-count&gt;: &lt;perl-code&gt;
</pre>
<p>For example, to skip 3 subtests when the current operating system is not Linux:</p>

<pre>    --- skip_eval
    3: $^O ne 'linux'
</pre>
<p>or equivalently,</p>

<pre>    --- skip_eval: 3: $^O ne 'linux'
</pre> <h3>skip_nginx</h3>
<p>Skip the specified number of subtests (in the current test block) for the specified version range of nginx.</p>
<p>The format for this section is</p>

<pre>    --- skip_nginx
    &lt;subtest-count&gt;: &lt;op&gt; &lt;version&gt;
</pre>
<p>The &lt;subtest-count&gt; value must be a positive integer. The &lt;op&gt; value could be either &quot;&gt;&quot;, &quot;&gt;=&quot;, &quot;&lt;&quot;, or &quot;&lt;=&quot;. the &lt;version&gt; part is a valid nginx version number, like 1.0.2.</p>
<p>An example is</p>

<pre>    === TEST 1: sample
    --- config
        location /t { echo hello; }
    --- request
        GET /t
    --- response_body
    --- skip_nginx
    2: &lt; 0.8.54
</pre>
<p>That is, skipping 2 subtests in this test block for nginx versions older than 0.8.54.</p>
<p>This &quot;skip_nginx&quot; section only allows you to specify one boolean expression as the skip condition. If you want to use two boolean expressions, you should use the &quot;skip_nginx2&quot; section instead.</p> <h3>skip_nginx2</h3>
<p>This section is similar to &quot;skip_nginx&quot;, but the skip condition consists of two boolean expressions joined by the operator &quot;and&quot; or &quot;or&quot;.</p>
<p>The format for this section is</p>

<pre>    --- skip_nginx2
    &lt;subtest-count&gt;: &lt;op&gt; &lt;version&gt; and|or &lt;op&gt; &lt;version&gt;
</pre>
<p>For example:</p>

<pre>    === TEST 1: sample
    --- config
        location /t { echo hello; }
    --- request
        GET /t
    --- response_body
    --- skip_nginx2
    2: &lt; 0.8.53 and &gt;= 0.8.41
</pre> <h3>skip_openssl</h3>
<p>Skip the specified number of subtests (in the current test block) for the specified version range of OpenSSL.</p>
<p>The format for this section is</p>

<pre>    --- skip_openssl
    &lt;subtest-count&gt;: &lt;op&gt; &lt;version&gt;
</pre>
<p>The &lt;subtest-count&gt; value must be a positive integer. The &lt;op&gt; value could be either &quot;&gt;&quot;, &quot;&gt;=&quot;, &quot;&lt;&quot;, or &quot;&lt;=&quot;. The &lt;version&gt; part is a valid OpenSSL version number, like 1.1.1 or &quot;1.1.0h&quot;.</p>
<p>An example is</p>

<pre>    === TEST 1: sample
    --- config
        location /t { echo hello; }
    --- request
        GET /t
    --- response_body
    --- skip_openssl
    2: &lt; 1.1.1
</pre>
<p>That is, skipping 2 subtests in this test block for OpenSSL versions older than 1.1.1.</p>
<p>This &quot;skip_openssl&quot; section only allows you to specify one boolean expression as the skip condition.</p> <h3>todo</h3>
<p>Mark tests as todo. Currently they are not used but they should be.</p>
<p>The format for this section is</p>

<pre>    --- todo
    &lt;subtest-count&gt;: &lt;reason&gt;
</pre>
<p>The &lt;subtest-count&gt; value must be a positive integer.</p>
<p>&lt;reason&gt; is logged when you run tests with --directives.</p> <h3>stap</h3>
<p>This section is used to specify user systemtap script file (.stp file)</p>
<p>Here's an example:</p>

<pre>    === TEST 1: stap sample
    --- config
        location /t { echo hello; }
    --- stap
    probe process(&quot;nginx&quot;).function(&quot;ngx_http_finalize_request&quot;)
    {
        printf(&quot;finalize %s?%s\n&quot;, ngx_http_req_uri($r),
               ngx_http_req_args($r))
    }
    --- stap_out
    finalize /test?a=3&amp;b=4
    --- request
    GET /test?a=3&amp;b=4
    --- response_body
    hello
</pre>
<p>There's some macros that can be used in the &quot;--- stap&quot; section value. These macros will be expanded by the test scaffold automatically.</p>
<dl> 
<dt>F(function_name)</dt> 
<dd>This expands to &quot;probe process(&quot;nginx&quot;).function(&quot;function_name&quot;)&quot;. For example, <br/> the sample above can be rewritten as  <pre>    === TEST 1: stap sample
    --- config
        location /t { echo hello; }
    --- stap
    F(ngx_http_finalize_request)
    {
        printf(&quot;finalize %s?%s\n&quot;, ngx_http_req_uri($r),
               ngx_http_req_args($r))
    }
    --- stap_out
    finalize /test?a=3&amp;b=4
    --- request
    GET /test?a=3&amp;b=4
    --- response_body
    hello
    </pre> </dd> 
<dt>T()</dt> 
<dd>This macro will be expanded to &quot;println(&quot;Fire &quot;, pp())&quot;.</dd> 
<dt>M(static-probe-name)</dt> 
<dd>This macro will be expanded to &quot;probe process(&quot;nginx&quot;).mark(&quot;static-probe-name&quot;)&quot;. <p>For example,</p>  <pre>    M(http-subrequest-start)
    {
        ...
    }
    </pre> <p>will be expanded to</p>  <pre>    probe process(&quot;nginx&quot;).mark(&quot;http-subrequest-start&quot;)
    {
        ...
    }
    </pre> </dd>
</dl> <h3>stap_out</h3>
<p>This section specifies the expected literal output of the systemtap script specified by &quot;stap&quot;.</p> <h3>stap_out_like</h3>
<p>Just like &quot;stap_out&quot;, but specify a Perl regex pattern instead.</p> <h3>stap_out_unlike</h3>
<p>Just like &quot;stap_like&quot;, but the subtest only passes when the specified pattern does <i>not</i> match the output of the systemtap script.</p> <h3>wait</h3>
<p>Takes an integer value for the seconds of time to wait right after processing the Nginx response and before performing the error log and/or systemtap output checks.</p> <h3>udp_listen</h3>
<p>Instantiates a UDP server listening on the port specified in the background for the test case to access. The server will be started and shut down at each iteration of the test case (if repeat_each is set to 3, then there are 3 iterations).</p>
<p>The UDP server will first read and discard a datagram and then send back a datagram with the content specified by the &quot;udp_reply&quot; section value.</p>
<p>Here is an example:</p>

<pre>    === TEST 1: udp access
    --- config
        location = /t {
            content_by_lua '
                local udp = ngx.socket.udp()
                udp:setpeername(&quot;127.0.0.1&quot;, 19232)
                udp:send(&quot;blah&quot;)
                local data, err = udp:receive()
                ngx.say(&quot;received: &quot;, data)
            ';
        }
    --- udp_listen: 19232
    --- udp_reply: hello world
    --- request
    GET /t
    --- response_body
    received: hello world
</pre>
<p>Datagram UNIX domain socket is also supported if a path name ending with &quot;.sock&quot; is given to this directive. For instance,</p>

<pre>    === TEST 2: datagram unix domain socket access
    --- config
        location = /t {
            content_by_lua '
                local udp = ngx.socket.udp()
                udp:setpeername(&quot;unix:a.sock&quot;)
                udp:send(&quot;blah&quot;)
                local data, err = udp:receive()
                ngx.say(&quot;received: &quot;, data)
            ';
        }
    --- udp_listen: a.sock
    --- udp_reply: hello world
    --- request
    GET /t
    --- response_body
    received: hello world
</pre> <h3>udp_reply</h3>
<p>This section specifies the datagram reply content for the UDP server created by the &quot;udp_listen&quot; section.</p>
<p>You can also specify a delay time before sending out the reply via the &quot;udp_reply_delay&quot; section. By default, there is no delay.</p>
<p>An array value can be specified to make the embedded UDP server to send multiple replies as specified, for example:</p>

<pre>    --- udp_reply eval
    [ &quot;hello&quot;, &quot;world&quot; ]
</pre>
<p>This section also accepts a Perl subroutine value that can be used to generate dynamic response packet or packets based on the actual query, for example:</p>

<pre>    --- udp_reply eval
    sub {
        my $req = shift;
        return &quot;hello, $req&quot;;
    }
</pre>
<p>The custom Perl subroutine can also return an array reference, for example,</p>

<pre>    --- udp_reply eval
    sub {
        my $req = shift;
        return [&quot;hello, $req&quot;, &quot;hiya, $req&quot;];
    }
</pre>
<p>See the &quot;udp_listen&quot; section for more details.</p> <h3>udp_reply_delay</h3>
<p>This section specifies the delay time before sending out the reply specified by the &quot;udp_reply&quot; section.</p>
<p>It is 0 delay by default.</p>
<p>An optional time unit can be specified, for example,</p>

<pre>    --- udp_reply_delay: 50ms
</pre>
<p>Acceptable time units are &quot;s&quot; (seconds) and &quot;ms&quot; (milliseconds). If no time unit is specified, then default to seconds.</p> <h3>udp_query</h3>
<p>Tests whether the UDP query sent to the embedded UDP server is equal to what is specified by this directive.</p>
<p>For example,</p>

<pre>    === TEST 1: udp access
    --- config
        location = /t {
            content_by_lua '
                local udp = ngx.socket.udp()
                udp:setpeername(&quot;127.0.0.1&quot;, 19232)
                udp:send(&quot;blah&quot;)
                local data, err = udp:receive()
                ngx.say(&quot;received: &quot;, data)
            ';
        }
    --- udp_listen: 19232
    --- udp_reply: hello world
    --- request
    GET /t
    --- udp_query: hello world
    --- response_body
    received: hello world
</pre> <h3>tcp_listen</h3>
<p>Just like &quot;udp_listen&quot;, but starts an embedded TCP server listening on the port specified. For example,</p>

<pre>    --- tcp_listen: 12345
</pre>
<p>Stream-typed unix domain socket is also supported. Just specify the path to the socket file, as in</p>

<pre>    --- tcp_listen: /tmp/my-socket.sock
</pre> <h3>tcp_no_close</h3>
<p>When this section is present, the embedded TCP server (if any) will not close the current TCP connection.</p> <h3>tcp_reply_delay</h3>
<p>Just like &quot;udp_reply_delay&quot;, but for the embedded TCP server.</p> <h3>tcp_reply</h3>
<p>Just like &quot;udp_reply&quot;, but for the embedded TCP server.</p>
<p>Like the &quot;udp_reply&quot; section, this section also accepts a Perl subroutine value that can be used to generate dynamic response packet or packets based on the actual query, for example:</p>

<pre>    --- tcp_reply eval
    sub {
        my $req = shift;
        return &quot;hello, $req&quot;;
    }
</pre>
<p>The custom Perl subroutine can also return an array reference, for example,</p>

<pre>    --- tcp_reply eval
    sub {
        my $req = shift;
        return [&quot;hello, $req&quot;, &quot;hiya, $req&quot;];
    }
</pre> <h3>tcp_query</h3>
<p>Just like &quot;udp_query&quot;, but for the embedded TCP server.</p> <h3>tcp_query_len</h3>
<p>Specifies the expected TCP query received by the embedded TCP server.</p>
<p>If &quot;tcp_query&quot; is specified, &quot;tcp_query_len&quot; defaults to the length of the value of &quot;tcp_query&quot;.</p> <h3>tcp_query_auto_timeout</h3>
<p>If you don't know the query data length in advance, you can specify this option with an timeout argument.</p>
<p>The default timeout for reading from peer is 0.1 sec.</p> <h3>tcp_shutdown</h3>
<p>Shuts down the reading part, writing part, or both in the embedded TCP server as soon as a new connection is established. Its value specifies which part to shut down: 0 for read part only, 1 for write part only, and 2 for both directions.</p> <h3>raw_request_middle_delay</h3>
<p>Delay in sec between sending successive packets in the &quot;raw_request&quot; array value. Also used when a request is split in packets.</p> <h3>no_check_leak</h3>
<p>Skip the tests in the current test block in the &quot;check leak&quot; testing mode (i.e, with &quot;TEST_NGINX_CHECK_LEAK&quot;=1).</p> <h3>must_die</h3>
<p>Test the cases that Nginx must die right after starting. If a value is specified, the exit code must match the specified value.</p>
<p>Normal request and response cycle is not done. But you can still use the &quot;error_log&quot; section to check if there is an error message to be seen.</p>
<p>This is meant to test bogus configuration is noticed and given proper error message. It is normal to see stderr error message when running these tests (you can use suppress_stderr to suppress these messages).</p>
<p>Below is an example:</p>

<pre>    === TEST 1: bad &quot;return&quot; directive
    --- config
        location = /t {
            return a b c;
        }
    --- request
        GET /t
    --- must_die
    --- error_log
    invalid number of arguments in &quot;return&quot; directive
    --- no_error_log
    [error]
</pre>
<p>This configuration ignores &quot;TEST_NGINX_USE_VALGRIND&quot; &quot;TEST_NGINX_USE_STAP&quot; or &quot;TEST_NGINX_CHECK_LEAK&quot; since there is no point to check other things when the nginx is expected to die right away.</p>
<p>This directive is handled before checking &quot;TEST_NGINX_IGNORE_MISSING_DIRECTIVES&quot;.</p> <h3>suppress_stderr</h3>
<p>Send stderr of the nginx to the /dev/null. Useful with must_die.</p> <h3>server_addr_for_client</h3>
<p>This section specifies the server address Test::Nginx will connect to. If server_addr_for_client is not set, then 127.0.0.1 is used.</p> <h2>Environment variables</h2>
<p>All environment variables starting with &quot;TEST_NGINX_&quot; are expanded in the sections used to build the configuration of the server that tests automatically starts. The following environment variables are supported by this module:</p> <h3>TEST_NGINX_REUSE_PORT</h3>
<p>When this environment is set to a true value, the test scaffold would add the &quot;resuseport&quot; parameter to the &quot;listen&quot; directive automatically generated in <i>nginx.conf</i>.</p> <h3>TEST_NGINX_USE_HTTP2</h3>
<p>Enables the &quot;http2&quot; test mode by enforcing using the (plain text) HTTP/2 protocol to send the test request.</p>
<p>Under the hood, the test scaffold uses the `curl` command-line utility to do the wire communication with the NGINX server. The `curl` utility must be recent enough to support &quot;--http2-prior-knowledge&quot; command-line options.</p>
<p><b>WARNING:</b> not all the sections and features are supported in the &quot;http2&quot; test mode. For example, the pipelined_requests and raw_request will still use the HTTP/1 protocols even in the &quot;http2&quot; test mode. Similarly, test blocks explicitly require the HTTP 1.0 protocol will still use HTTP 1.0.</p>
<p>One can enable HTTP/2 mode for an individual test block by specifying the http2 section, as in</p>

<pre>    --- http2
</pre>
<p>One can disable HTTP/2 mode for an individual test block by specifying the no_http2 section, as in</p>

<pre>    --- no_http2
</pre> <h3>TEST_NGINX_USE_HTTP3</h3>
<p>Enables the &quot;http3&quot; test mode by enforcing using the HTTP/3 protocol to send the test request.</p>
<p>Under the hood, the test scaffold uses the `curl` command-line utility to do the wire communication with the NGINX server. The `curl` utility must be recent enough to support both the &quot;--http3&quot; command-line options.</p>
<p><b>WARNING:</b> not all the sections and features are supported in the &quot;http3&quot; test mode. For example, the pipelined_requests and raw_request will still use the HTTP/1 protocols even in the &quot;http3&quot; test mode. Similarly, test blocks explicitly require the HTTP 1.0 protocol will still use HTTP 1.0.</p>
<p>One can enable HTTP/3 mode for an individual test block by specifying the http3 section, as in</p>

<pre>    --- http3
</pre>
<p>One can disable HTTP/3 mode for an individual test block by specifying the no_http3 section, as in</p>

<pre>    --- no_http3
</pre> <h3>TEST_NGINX_HTTP3_CRT</h3>
<p>When running in http3 mode, you need to specify the default certificate.</p> <h3>TEST_NGINX_HTTP3_KEY</h3>
<p>When running in http3 mode, you need to specify the default key.</p> <h3>TEST_NGINX_QUIC_IDLE_TIMEOUT</h3>
<p>HTTP3 connections are not closed when the requests finished. When reload nginx, the older nginx will not exit unitl the older connections idle timeout reach. The default idle timeout is 60 seconds which is too long for the test scaffold.</p>
<p>Change the idle timeout value by environment var TEST_NGINX_QUIC_IDLE_TIMEOUT. Default idle timeout value is 0.6s if not set.</p>

<pre>    export TEST_NGINX_QUIC_IDLE_TIMEOUT=0.1
</pre> <h3>TEST_NGINX_VERBOSE</h3>
<p>Controls whether to output verbose debugging messages in Test::Nginx. Default to empty.</p> <h3>TEST_NGINX_BENCHMARK</h3>
<p>When set to an non-empty and non-zero value, then the test scaffold enters the benchmarking testing mode by invoking &quot;weighttp&quot; (for HTTP 1.1 requests) and &quot;ab&quot; (for HTTP 1.0 requests) to run each test case with the test request repeatedly.</p>
<p>When specifying a positive number as the value, then this number is used for the total number of repeated requests. For example,</p>

<pre>    export TEST_NGINX_BENCHMARK=1000
</pre>
<p>will result in 1000 repeated requests for each test block. Default to 100000.</p>
<p>When a second number is specified (separated from the first number by spaces), then this second number is used for the concurrency level for the benchmark. For example,</p>

<pre>    export TEST_NGINX_BENCHMARK='1000 10'
</pre>
<p>will result in 1000 repeated requests over 10 concurrent connections for each test block. The default concurrency level is 2 (or 1 if the number of requests is 1).</p>
<p>The &quot;benchmark&quot; testing mode will also output to stderr the actual &quot;ab&quot; or &quot;weighttp&quot; command line used by the test scaffold. For example,</p>

<pre>    weighttp -c2 -k -n2000 -H 'Host: foo.com' http://127.0.0.1:1984/t
</pre>
<p>See also the &quot;TEST_NGINX_BENCHMARK_WARMUP&quot; environment.</p>
<p>This testing mode requires the &quot;unbuffer&quot; command-line utility from the &quot;expect&quot; package.</p> <h3>TEST_NGINX_BENCHMARK_WARMUP</h3>
<p>Specify the number of &quot;warm-up&quot; requests performed before the actual benchmark requests for each test block.</p>
<p>The latencies of the warm-up requests never get included in the final benchmark results.</p>
<p>Only meaningful in the &quot;benchmark&quot; testing mode.</p>
<p>See also the &quot;TEST_NGINX_BENCHMARK&quot; environment.</p> <h3>TEST_NGINX_CHECK_LEAK</h3>
<p>When set to 1, the test scaffold performs the most general memory leak test by means of calling &quot;weighttpd&quot;/&quot;ab&quot; and &quot;ps&quot;.</p>
<p>Specifically, it starts &quot;weighttp&quot; (for HTTP 1.1 &quot;GET&quot; requests) or &quot;ab&quot; (for HTTP 1.0 requests) to repeatedly hitting Nginx for seconds in a sub-process, and then after about 1 second, it will start sampling the RSS value of the Nginx process by calling the &quot;ps&quot; utility every 20 ms. Finally, it will output all the sample point data and the line slope of the linear regression result on the 100 sample points.</p>
<p>One typical output for non-leaking test cases:</p>

<pre>    t/075-logby.t .. 3/17 TEST 2: log_by_lua_file
    LeakTest: [2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176 2176 2176 2176 2176 2176 2176
     2176 2176 2176]
    LeakTest: k=0.0
</pre>
<p>and here is an example of leaking:</p>

<pre>    TEST 5: ngx.ctx available in log_by_lua (not defined yet)
    LeakTest: [4396 4440 4476 4564 4620 4708 4752
     4788 4884 4944 4996 5032 5080 5132 5188 5236
     5348 5404 5464 5524 5596 5652 5700 5776 5828
     5912 5964 6040 6108 6108 6316 6316 6584 6672
     6672 6752 6820 6912 6912 6980 7064 7152 7152
     7240 7340 7340 7432 7508 7508 7600 7700 7700
     7792 7896 7896 7992 7992 8100 8100 8204 8296
     8296 8416 8416 8512 8512 8624 8624 8744 8744
     8848 8848 8968 8968 9084 9084 9204 9204 9324
     9324 9444 9444 9584 9584 9704 9704 9832 9832
     9864 9964 9964 10096 10096 10488 10488 10488
     10488 10488 11052 11052]
    LeakTest: k=64.1
</pre>
<p>Even very small leaks can be amplified and caught easily by this testing mode because their slopes will usually be far above 1.0.</p>
<p>One can configure the number of sample points via the TEST_NGINX_CHECK_LEAK_COUNT system environment, for example, to sample 1000 data points, we can set the following environment <i>before</i> running the test:</p>

<pre>    export TEST_NGINX_CHECK_LEAK_COUNT=1000
</pre>
<p>For now, only &quot;GET&quot;, &quot;POST&quot;, &quot;PUT&quot;, and &quot;HEAD&quot; requests are supported (due to the limited HTTP support in both &quot;ab&quot; and &quot;weighttp&quot;). Other methods specified in the test cases will turn to &quot;GET&quot; with force.</p>
<p>The tests in this mode will always succeed because this mode also enforces the &quot;dry-run&quot; mode.</p>
<p>Test blocks carrying the &quot;--- no_check_leak&quot; directive will be skipped in this testing mode.</p> <h3>TEST_NGINX_CHECK_LEAK_COUNT</h3>
<p>Takes a number value which controls how many data points to be sampled in the &quot;check leak&quot; test mode. See TEST_NGINX_CHECK_LEAK for more details.</p>
<p>Defaults to 100.</p> <h3>TEST_NGINX_USE_HUP</h3>
<p>When set to 1, the test scaffold will try to send &quot;HUP&quot; signal to the Nginx master process to reload the config file between successive test blocks (but not successive &quot;repeat_each&quot; sub-tests within the same test block). When this environment is set to 1, it will also enforce the &quot;master_process on&quot; config line in the <i>nginx.conf</i> file, because Nginx is buggy in processing HUP signal when the master process is off.</p> <h3>TEST_NGINX_LOAD_MODULES</h3>
<p>This environment takes a list of dynamic NGINX module files' paths. The test scaffold generates a series of &quot;load_module&quot; directives in the top-level scope of <i>nginx.conf</i>.</p>
<p>For example, when this environment takes the value &quot;../../work/nginx/modules/ngx_http_headers_more_filter_module.so ../../work/nginx/modules/ngx_http_lua_module.so &quot;, then the following snippet will be generated in <i>nginx.conf</i>:</p>

<pre>    load_module ../../work/nginx/modules/ngx_http_headers_more_filter_module.so;
    load_module ../../work/nginx/modules/ngx_http_lua_module.so;
</pre>
<p>This requires at least NGINX 1.9.11 to work.</p> <h3>TEST_NGINX_POSTPONE_OUTPUT</h3>
<p>Defaults to empty. This environment takes positive integer numbers as its value and it will cause the auto-generated nginx.conf file to have a &quot;postpone_output&quot; setting in the http {} block.</p>
<p>For example, setting TEST_NGINX_POSTPONE_OUTPUT to 1 will have the following line in nginx.conf's http {} block:</p>

<pre>    postpone_output 1;
</pre>
<p>and it will effectively disable the write buffering in nginx's ngx_http_write_module.</p> <h3>TEST_NGINX_NO_CLEAN</h3>
<p>When this environment is set to 1, it will prevent the test scaffold from quitting the Nginx server at the end of the run. This is very useful when you want to use other tools like gdb or curl inspect the Nginx server manually afterwards.</p> <h3>TEST_NGINX_NO_NGINX_MANAGER</h3>
<p>Defaults to 0. If set to 1, Test::Nginx module will not manage (configure/start/stop) the &quot;nginx&quot; process. Can be useful to run tests against an already configured (and running) nginx server.</p> <h3>TEST_NGINX_FAST_SHUTDOWN</h3>
<p>Defaults to 0. If set to 1, Test::Nginx module will stop &quot;nginx&quot; process with SIGTERM.</p> <h3>TEST_NGINX_NO_SHUFFLE</h3>
<p>Defaults to 0. If set to 1, will make sure the tests are run in the order they appear in the test file (and not in random order).</p> <h3>TEST_NGINX_USE_VALGRIND</h3>
<p>If set, Test::Nginx will start nginx with valgrind with the the value of this environment as the options.</p>
<p>Nginx is actually started with &quot;valgrind -q $TEST_NGINX_USE_VALGRIND --gen-suppressions=all --suppressions=valgrind.suppress&quot;, the suppressions option being used only if there is actually a valgrind.suppress file.</p>
<p>If this environment is set to the number 1 or any other non-zero numbers, then it is equivalent to taking the value &quot;--tool=memcheck --leak-check=full&quot;.</p> <h3>TEST_NGINX_VALGRIND_EXIT_ON_FIRST_ERR</h3>
<p>If set, Test::Nginx will add &quot;--exit-on-first-error=yes --error-exitcode=1&quot; options for the valgrind.</p>
<p>Nginx is actually started with &quot;valgrind -q $TEST_NGINX_USE_VALGRIND --gen-suppressions=all --suppressions=valgrind.suppress --exit-on-first-error=yes --error-exitcode=1&quot;, the suppressions option being used only if there is actually a valgrind.suppress file.</p>
<p>If this environment is set to the number 1 or any other non-zero numbers, then it is equivalent to taking the value &quot;--exit-on-first-error=yes --error-exitcode=1&quot;.</p>
<p>You would prefer to turn on this option when multiple invalid memory accesses exist.</p> <h3>TEST_NGINX_USE_RR</h3>
<p>Uses Mozilla rr to record the execution of the nginx server run by the test scaffold.</p>
<p>This feature is experimental.</p> <h3>TEST_NGINX_USE_STAP</h3>
<p>When set to true values (like 1), the test scaffold will use systemtap to instrument the nginx process.</p>
<p>You can specify the stap script in the &quot;stap&quot; section.</p>
<p>Note that you need to use the &quot;stap-nginx&quot; script from the &quot;nginx-dtrace&quot; project.</p> <h3>TEST_NGINX_STAP_OUT</h3>
<p>You can specify the output file for the systemtap tool. By default, a random file name under the system temporary directory is generated.</p>
<p>It's common to specify &quot;TEST_NGINX_STAP_OUT=/dev/stderr&quot; when debugging.</p> <h3>TEST_NGINX_BINARY</h3>
<p>The command to start nginx. Defaults to &quot;nginx&quot;. Can be used as an alternative to setting &quot;PATH&quot; to run a specific nginx instance.</p> <h3>TEST_NGINX_LOG_LEVEL</h3>
<p>Value of the last argument of the &quot;error_log&quot; configuration directive. Defaults to &quot;debug&quot;.</p> <h3>TEST_NGINX_MASTER_PROCESS</h3>
<p>Value of the &quot;master_process&quot; configuration directive. Defaults to &quot;off&quot;.</p> <h3>TEST_NGINX_SERVER_PORT</h3>
<p>Value of the port the server started by Test::Nginx will listen to. If not set, &quot;TEST_NGINX_PORT&quot; is used. If &quot;TEST_NGINX_PORT&quot; is not set, then 1984 is used. See below for typical use.</p> <h3>TEST_NGINX_CLIENT_PORT</h3>
<p>Value of the port Test::Nginx will direct requests to. If not set, &quot;TEST_NGINX_PORT&quot; is used. If &quot;TEST_NGINX_PORT&quot; is not set, then 1984 is used. A typical use of this feature is to test extreme network conditions by adding a &quot;proxy&quot; between Test::Nginx and nginx itself. This is described in the &quot;etcproxy integration&quot; section of this module README.</p> <h3>TEST_NGINX_PORT</h3>
<p>A shortcut for setting both &quot;TEST_NGINX_CLIENT_PORT&quot; and &quot;TEST_NGINX_SERVER_PORT&quot;.</p> <h3>TEST_NGINX_SLEEP</h3>
<p>How much time (in seconds) should Test::Nginx sleep between two calls to &quot;syswrite&quot; when sending request data. Defaults to 0.015 (seconds).</p> <h3>TEST_NGINX_FORCE_RESTART_ON_TEST</h3>
<p>Defaults to 1. If set to 0, Test::Nginx will not restart the nginx server when the config does not change between two tests.</p> <h3>TEST_NGINX_SERVROOT</h3>
<p>The root of the nginx &quot;hierarchy&quot; (where you find the conf, *_tmp and logs directories). This value will be used with the &quot;-p&quot; option of &quot;nginx&quot;. Defaults to appending &quot;t/servroot&quot; to the current directory.</p> <h3>TEST_NGINX_IGNORE_MISSING_DIRECTIVES</h3>
<p>If set to 1 will SKIP all tests which &quot;config&quot; sections resulted in a &quot;unknown directive&quot; when trying to start &quot;nginx&quot;. Useful when you want to run tests on a build of nginx that does not include all modules it should. By default, these tests will FAIL.</p> <h3>TEST_NGINX_EVENT_TYPE</h3>
<p>This environment can be used to specify a event API type to be used by Nginx. Possible values are &quot;epoll&quot;, &quot;kqueue&quot;, &quot;select&quot;, &quot;rtsig&quot;, &quot;poll&quot;, and others.</p>
<p>For example,</p>

<pre>    $ TEST_NGINX_EVENT_TYPE=select prove -r t
</pre> <h3>TEST_NGINX_LD_PRELOAD</h3>
<p>This environment can be used to specify LD_PRELOAD to be used by Nginx. Specifying the LD_PRELOAD environment directly in the command line is undesirable because it will affect other processes other than nginx.</p>
<p>For example,</p>

<pre>    $ TEST_NGINX_LD_PRELOAD=/usr/lib64/libasan.so prove -r t
</pre> <h3>TEST_NGINX_ERROR_LOG</h3>
<p>Error log files from all tests will be appended to the file specified with this variable. There is no default value which disables the feature. This is very useful when debugging. By default, each test triggers a start/stop cycle for &quot;nginx&quot;. All logs are removed before each restart, so you can only see the logs for the last test run (which you usually do not control except if you set &quot;TEST_NGINX_NO_SHUFFLE=1&quot;). With this, you accumulate all logs into a single file that is never cleaned up by Test::Nginx.</p> <h3>TEST_NGINX_RANDOMIZE</h3>
<p>When set, the test scaffold forces the use of random server listening port numbers as well as random &quot;t/servroot_XXXX/&quot; directories. This can help test suite run in multiple parallel jobs via &quot;prove -jN&quot; where &quot;N&quot; is an integer bigger than 1. For instance, &quot;prove -j8 -r t&quot; runs the test suite under <i>t/</i> in 8 parallel jobs, utilizing up to 8 (logical) CPU cores in the same machine.</p>
<p>Note that only test suite <i>without</i> external shared and writable service dependencies (like Memcached, Redis or MySQL) can run in parallel in this way, obviously.</p> <h3>TEST_NGINX_WORKER_USER</h3>
<p>Sets the user account used to run the nginx worker processes when the master process is enabled. This requires root access to run the nginx master process. For instance,</p>

<pre>    export TEST_NGINX_WORKER_USER='agentzh'
</pre>
<p>Defaults to the `root` when the master is run by `root` also. Otherwise defaults to the current user.</p>
<p>One can also add an optional user group separated by spaces, as in</p>

<pre>    export TEST_NGINX_WORKER_USER='agentzh wheel'
</pre> <h3>Special Variables</h3>
<p><i>TEST_NGINX_RAND_PORT_XXX</i></p>
<p>Variables like &quot;TEST_NGINX_RAND_PORT_XXX&quot; are expanded to random and unused unprivileged ports numbers to build the configuration of the server, where &quot;XXX&quot; is an integer from 1985 to 65535.</p>
<p>For instance, &quot;TEST_NGINX_RAND_PORT_1&quot; will be expanded to an port number, such as 1986, and &quot;TEST_NGINX_RAND_PORT_2&quot; will be expanded to another port number, such as 65535.</p> <h3>Valgrind Integration</h3>
<p>Test::Nginx has integrated support for valgrind (&lt;http://valgrind.org&gt;) even though by default it does not bother running it with the tests because valgrind will significantly slow down the test suite.</p>
<p>First ensure that your valgrind executable visible in your PATH env. And then run your test suite with the &quot;TEST_NGINX_USE_VALGRIND&quot; env set to true:</p>

<pre>   TEST_NGINX_USE_VALGRIND=1 prove -r t
</pre>
<p>If you see false alarms, you do have a chance to skip them by defining a ./valgrind.suppress file at the root of your module source tree, as in</p>
<p>&lt;https://github.com/chaoslawful/drizzle-nginx-module/blob/master/valgrind.suppress&gt;</p>
<p>This is the suppression file for ngx_drizzle. Test::Nginx will automatically use it to start nginx with valgrind memcheck if this file does exist at the expected location.</p>
<p>If you do see a lot of &quot;Connection refused&quot; errors while running the tests this way, then you probably have a slow machine (or a very busy one) that the default waiting time is not sufficient for valgrind to start. You can define the sleep time to a larger value by setting the &quot;TEST_NGINX_SLEEP&quot; env:</p>

<pre>   TEST_NGINX_SLEEP=1 prove -r t
</pre>
<p>The time unit used here is &quot;second&quot;. The default sleep setting just fits my ThinkPad (&quot;Core2Duo T9600&quot;).</p>
<p>Applying the no-pool patch to your nginx core is recommended while running nginx with valgrind:</p>
<p>&lt;https://github.com/shrimp/no-pool-nginx&gt;</p>
<p>The nginx memory pool can prevent valgrind from spotting lots of invalid memory reads/writes as well as certain double-free errors. We did find a lot more memory issues in many of our modules when we first introduced the no-pool patch in practice ;)</p>
<p>There's also more advanced features in Test::Nginx that have never documented. I'd like to write more about them in the near future ;)</p> <h3>Etcproxy Integration</h3>
<p><b>WARNING:</b> use etcproxy is no longer recommended because the mockeagain is way more effective and efficient:</p>
<p>&lt;https://github.com/openresty/mockeagain&gt;</p>
<p>The default settings in etcproxy (https://github.com/chaoslawful/etcproxy) makes this small TCP proxy split the TCP packets into bytes and introduce 1 ms latency among them.</p>
<p>There's usually various TCP chains that we can put etcproxy into, for example</p>
<p><i>Test::Nginx &lt;=&gt; nginx</i></p>

<pre>  $ ./etcproxy 1234 1984
</pre>
<p>Here we tell etcproxy to listen on port 1234 and to delegate all the TCP traffic to the port 1984, the default port that Test::Nginx makes nginx listen to.</p>
<p>And then we tell Test::Nginx to test against the port 1234, where etcproxy listens on, rather than the port 1984 that nginx directly listens on:</p>

<pre>  $ TEST_NGINX_CLIENT_PORT=1234 prove -r t/
</pre>
<p>Then the TCP chain now looks like this:</p>

<pre>  Test::Nginx &lt;=&gt; etcproxy (1234) &lt;=&gt; nginx (1984)
</pre>
<p>So etcproxy can effectively emulate extreme network conditions and exercise &quot;unusual&quot; code paths in your nginx server by your tests.</p>
<p>In practice, *tons* of weird bugs can be captured by this setting. Even ourselves didn't expect that this simple approach is so effective.</p>
<p><i>nginx &lt;=&gt; memcached</i></p>
<p>We first start the memcached server daemon on port 11211:</p>

<pre>   memcached -p 11211 -vv
</pre>
<p>and then we another etcproxy instance to listen on port 11984 like this</p>

<pre>   $ ./etcproxy 11984 11211
</pre>
<p>Then we tell our t/foo.t test script to connect to 11984 rather than 11211:</p>

<pre>  # foo.t
  use Test::Nginx::Socket;
  repeat_each(1);
  plan tests =&gt; 2 * repeat_each() * blocks();
  $ENV{TEST_NGINX_MEMCACHED_PORT} ||= 11211;  # make this env take a default value
  run_tests();
  __DATA__
  === TEST 1: sanity
  --- config
  location /foo {
       set $memc_cmd set;
       set $memc_key foo;
       set $memc_value bar;
       memc_pass 127.0.0.1:$TEST_NGINX_MEMCACHED_PORT;
  }
  --- request
      GET /foo
  --- response_body_like: STORED
  --- error_code: 201
</pre>
<p>The Test::Nginx library will automatically expand the special macro $TEST_NGINX_MEMCACHED_PORT to the environment with the same name. You can define your own $TEST_NGINX_BLAH_BLAH_PORT macros as long as its prefix is &quot;TEST_NGINX_&quot; and all in upper case letters.</p>
<p>And now we can run your test script against the etcproxy port 11984:</p>

<pre>   TEST_NGINX_MEMCACHED_PORT=11984 prove t/foo.t
</pre>
<p>Then the TCP chains look like this:</p>

<pre>   Test::Nginx &lt;=&gt; nginx (1984) &lt;=&gt; etcproxy (11984) &lt;=&gt; memcached (11211)
</pre>
<p>If &quot;TEST_NGINX_MEMCACHED_PORT&quot; is not set, then it will take the default value 11211, which is what we want when there's no etcproxy configured:</p>

<pre>   Test::Nginx &lt;=&gt; nginx (1984) &lt;=&gt; memcached (11211)
</pre>
<p>This approach also works for proxied mysql and postgres traffic. Please see the live test suite of ngx_drizzle and ngx_postgres for more details.</p>
<p>Usually we set both &quot;TEST_NGINX_CLIENT_PORT&quot; and &quot;TEST_NGINX_MEMCACHED_PORT&quot; (and etc) at the same time, effectively yielding the following chain:</p>

<pre>   Test::Nginx &lt;=&gt; etcproxy (1234) &lt;=&gt; nginx (1984) &lt;=&gt; etcproxy (11984) &lt;=&gt; memcached (11211)
</pre>
<p>as long as you run two separate etcproxy instances in two separate terminals.</p>
<p>It's easy to verify if the traffic actually goes through your etcproxy server. Just check if the terminal running etcproxy emits outputs. By default, etcproxy always dump out the incoming and outgoing data to stdout/stderr.</p> <h2>SOURCE REPOSITORY</h2>
<p>This module has a Git repository on Github, which has access for all:</p>
<p>&lt;https://github.com/openresty/test-nginx&gt;</p>
<p>If you want a commit bit, feel free to drop me a line.</p> <h2>Community</h2> <h3>English Mailing List</h3>
<p>The &quot;openresty-en&quot; mailing list is for English speakers: &lt;https://groups.google.com/group/openresty-en&gt;</p> <h3>Chinese Mailing List</h3>
<p>The &quot;openresty&quot; mailing list is for Chinese speakers: &lt;https://groups.google.com/group/openresty&gt;</p> <h2>AUTHORS</h2>
<p>Yichun &quot;agentzh&quot; Zhang (章亦春) &quot;&lt;agentzh@gmail.com&gt;&quot;, OpenResty Inc.</p>
<p>Antoine BONAVITA &quot;&lt;antoine.bonavita@gmail.com&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2009-2025, Yichun Zhang &quot;&lt;agentzh@gmail.com&gt;&quot;, OpenResty Inc.</p>
<p>Copyright (c) 2011-2012, Antoine BONAVITA &quot;&lt;antoine.bonavita@gmail.com&gt;&quot;.</p>
<p>This module is licensed under the terms of the BSD license.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of the authors nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p> <h2>SEE ALSO</h2>
<p>Test::Nginx::Lua, Test::Nginx::Lua::Stream, Test::Nginx::LWP, Test::Base.</p>
