---
title: "Apache::TestRequest(3)"
name: "apache-testrequest"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-testrequest/"
description: "Apache::TestRequest – Send requests to your Apache test server"
---

<p>Apache::TestRequest – Send requests to your Apache test server</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::Test qw(ok have_lwp);
  use Apache::TestRequest qw(GET POST);
  use Apache::Constants qw(HTTP_OK);
  plan tests =&gt; 1, have_lwp;
  my $res = GET '/test.html';
  ok $res-&gt;code == HTTP_OK, "Request is ok";</code></pre><h2>DESCRIPTION</h2>
<p><b>Apache::TestRequest</b> provides convenience functions to allow you to make requests to your Apache test server in your test scripts. It subclasses &quot;LWP::UserAgent&quot;, so that you have access to all if its methods, but also exports a number of useful functions likely useful for majority of your test requests. Users of the old &quot;Apache::test&quot; (or &quot;Apache::testold&quot;) module, take note! Herein lie most of the functions you'll need to use to replace &quot;Apache::test&quot; in your test suites.</p>
<p>Each of the functions exported by &quot;Apache::TestRequest&quot; uses an &quot;LWP::UserAgent&quot; object to submit the request and retrieve its results. The return value for many of these functions is an HTTP::Response object. See HTTP::Response for documentation of its methods, which you can use in your tests. For example, use the code() and content() methods to test the response code and content of your request. Using &quot;GET&quot;, you can perform a couple of tests using these methods like this:</p>

<pre>  use Apache::Test qw(ok have_lwp);
  use Apache::TestRequest qw(GET POST);
  use Apache::Constants qw(HTTP_OK);
  plan tests =&gt; 2, have_lwp;
  my $uri = &quot;/test.html?foo=1&amp;bar=2&quot;;
  my $res = GET $uri;
  ok $res-&gt;code == HTTP_OK, &quot;Check that the request was OK&quot;;
  ok $res-&gt;content eq &quot;foo =&gt; 1, bar =&gt; 2&quot;, &quot;Check its content&quot;;
</pre>
<p>Note that you can also use &quot;Apache::TestRequest&quot; with &quot;Test::Builder&quot; and its derivatives, including &quot;Test::More&quot;:</p>

<pre>  use Test::More;
  # ...
  is $res-&gt;code, HTTP_OK, &quot;Check that the request was OK&quot;;
  is $res-&gt;content, &quot;foo =&gt; 1, bar =&gt; 2&quot;, &quot;Check its content&quot;;
</pre> <h2>CONFIGURATION FUNCTION</h2>
<p>You can tell &quot;Apache::TestRequest&quot; what kind of &quot;LWP::UserAgent&quot; object to use for its convenience functions with user_agent(). This function uses its arguments to construct an internal global &quot;LWP::UserAgent&quot; object that will be used for all subsequent requests made by the convenience functions. The arguments it takes are the same as for the &quot;LWP::UserAgent&quot; constructor. See the &quot;LWP::UserAgent&quot; documentation for a complete list.</p>
<p>The user_agent() function only creates the internal &quot;LWP::UserAgent&quot; object the first time it is called. Since this function is called internally by &quot;Apache::TestRequest&quot;, you should always use the &quot;reset&quot; parameter to force it to create a new global &quot;LWP::UserAgent&quot; Object:</p>

<pre>  Apache::TestRequest::user_agent(reset =&gt; 1, %params);
</pre>
<p>user_agent() differs from &quot;LWP::UserAgent-&gt;new&quot; in two additional ways. First, it supports an additional parameter, &quot;keep_alive&quot;, which enables connection persistence, where the same connection is used to process multiple requests (and, according to the &quot;LWP::UserAgent&quot; documentation, has the effect of loading and enabling the new experimental HTTP/1.1 protocol module).</p>
<p>And finally, the semantics of the &quot;requests_redirectable&quot; parameter is different than for &quot;LWP::UserAgent&quot; in that you can pass it a boolean value as well as an array for &quot;LWP::UserAgent&quot;. To force &quot;Apache::TestRequest&quot; not to follow redirects in any of its convenience functions, pass a false value to &quot;requests_redirectable&quot;:</p>

<pre>  Apache::TestRequest::user_agent(reset =&gt; 1,
                                  requests_redirectable =&gt; 0);
</pre>
<p>If LWP is not installed, then you can still pass in an array reference as &quot;LWP::UserAgent&quot; expects. &quot;Apache::TestRequest&quot; will examine the array and allow redirects if the array contains more than one value or if there is only one value and that value is not &quot;POST&quot;:</p>

<pre>  # Always allow redirection.
  my $redir = have_lwp() ? [qw(GET HEAD POST)] : 1;
  Apache::TestRequest::user_agent(reset =&gt; 1,
                                  requests_redirectable =&gt; $redir);
</pre>
<p>But note that redirection will <b>not</b> work with &quot;POST&quot; unless LWP is installed. It's best, therefore, to check &quot;have_lwp&quot; before running tests that rely on a redirection from &quot;POST&quot;.</p>
<p>Sometimes it is desirable to have &quot;Apache::TestRequest&quot; remember cookies sent by the pages you are testing and send them back to the server on subsequent requests. This is especially necessary when testing pages whose functionality relies on sessions or the presence of preferences stored in cookies.</p>
<p>By default, &quot;LWP::UserAgent&quot; does <b>not</b> remember cookies between requests. You can tell it to remember cookies between request by adding:</p>

<pre>  Apache::TestRequest::user_agent(cookie_jar =&gt; {});
</pre>
<p>before issuing the requests.</p> <h2>FUNCTIONS</h2>
<p>&quot;Apache::TestRequest&quot; exports a number of functions that will likely prove convenient for use in the majority of your request tests.</p> <h3>Optional Parameters</h3>
<p>Each function also takes a number of optional arguments.</p>
<dl> 
<dt>redirect_ok</dt> 
<dd>By default a request will follow redirects retrieved from the server. To prevent this behavior, pass a false value to a &quot;redirect_ok&quot; parameter:  <pre>  my $res = GET $uri, redirect_ok =&gt; 0;
    </pre> <p>Alternately, if all of your tests need to disable redirects, tell &quot;Apache::TestRequest&quot; to use an &quot;LWP::UserAgent&quot; object that disables redirects:</p>  <pre>  Apache::TestRequest::user_agent( reset =&gt; 1,
                                   requests_redirectable =&gt; 0 );
    </pre> </dd> 
<dt>cert</dt> 
<dd>If you need to force an SSL request to use a particular SSL certificate, pass the name of the certificate via the &quot;cert&quot; parameter:  <pre>  my $res = GET $uri, cert =&gt; 'my_cert';
    </pre> </dd> 
<dt>content</dt> 
<dd>If you need to add content to your request, use the &quot;content&quot; parameter:  <pre>  my $res = GET $uri, content =&gt; 'hello world!';
    </pre> </dd> 
<dt>filename</dt> 
<dd>The name of a local file on the file system to be sent to the Apache test server via UPLOAD() and its friends.</dd>
</dl> <h3>The Functions</h3>
<p><i>GET</i></p>

<pre>  my $res = GET $uri;
</pre>
<p>Sends a simple GET request to the Apache test server. Returns an &quot;HTTP::Response&quot; object.</p>
<p>You can also supply additional headers to be sent with the request by adding their name/value pairs after the &quot;url&quot; parameter, for example:</p>

<pre>  my $res = GET $url, 'Accept-Language' =&gt; 'de,en-us,en;q=0.5';
</pre>
<p><i>GET_STR</i></p>
<p>A shortcut function for &quot;GET($uri)-&gt;as_string&quot;.</p>
<p><i>GET_BODY</i></p>
<p>A shortcut function for &quot;GET($uri)-&gt;content&quot;.</p>
<p><i>GET_BODY_ASSERT</i></p>
<p>Use this function when your test is outputting content that you need to check, and you want to make sure that the request was successful before comparing the contents of the request. If the request was unsuccessful, &quot;GET_BODY_ASSERT&quot; will return an error message. Otherwise it will simply return the content of the request just as &quot;GET_BODY&quot; would.</p>
<p><i>GET_OK</i></p>
<p>A shortcut function for &quot;GET($uri)-&gt;is_success&quot;.</p>
<p><i>GET_RC</i></p>
<p>A shortcut function for &quot;GET($uri)-&gt;code&quot;.</p>
<p><i>GET_HEAD</i></p>
<p>Throws out the content of the request, and returns the string representation of the request. Since the body has been thrown out, the representation will consist solely of the headers. Furthermore, &quot;GET_HEAD&quot; inserts a &quot;#&quot; at the beginning of each line of the return string, so that the contents are suitable for printing to STDERR during your tests without interfering with the workings of &quot;Test::Harness&quot;.</p>
<p><i>HEAD</i></p>

<pre>  my $res = HEAD $uri;
</pre>
<p>Sends a HEAD request to the Apache test server. Returns an &quot;HTTP::Response&quot; object.</p>
<p><i>HEAD_STR</i></p>
<p>A shortcut function for &quot;HEAD($uri)-&gt;as_string&quot;.</p>
<p><i>HEAD_BODY</i></p>
<p>A shortcut function for &quot;HEAD($uri)-&gt;content&quot;. Of course, this means that it will likely return nothing.</p>
<p><i>HEAD_BODY_ASSERT</i></p>
<p>Use this function when your test is outputting content that you need to check, and you want to make sure that the request was successful before comparing the contents of the request. If the request was unsuccessful, &quot;HEAD_BODY_ASSERT&quot; will return an error message. Otherwise it will simply return the content of the request just as &quot;HEAD_BODY&quot; would.</p>
<p><i>HEAD_OK</i></p>
<p>A shortcut function for &quot;GET($uri)-&gt;is_success&quot;.</p>
<p><i>HEAD_RC</i></p>
<p>A shortcut function for &quot;GET($uri)-&gt;code&quot;.</p>
<p><i>HEAD_HEAD</i></p>
<p>Throws out the content of the request, and returns the string representation of the request. Since the body has been thrown out, the representation will consist solely of the headers. Furthermore, &quot;GET_HEAD&quot; inserts a &quot;#&quot; at the beginning of each line of the return string, so that the contents are suitable for printing to STDERR during your tests without interfering with the workings of &quot;Test::Harness&quot;.</p>
<p><i>PUT</i></p>

<pre>  my $res = PUT $uri;
</pre>
<p>Sends a simple PUT request to the Apache test server. Returns an &quot;HTTP::Response&quot; object.</p>
<p><i>PUT_STR</i></p>
<p>A shortcut function for &quot;PUT($uri)-&gt;as_string&quot;.</p>
<p><i>PUT_BODY</i></p>
<p>A shortcut function for &quot;PUT($uri)-&gt;content&quot;.</p>
<p><i>PUT_BODY_ASSERT</i></p>
<p>Use this function when your test is outputting content that you need to check, and you want to make sure that the request was successful before comparing the contents of the request. If the request was unsuccessful, &quot;PUT_BODY_ASSERT&quot; will return an error message. Otherwise it will simply return the content of the request just as &quot;PUT_BODY&quot; would.</p>
<p><i>PUT_OK</i></p>
<p>A shortcut function for &quot;PUT($uri)-&gt;is_success&quot;.</p>
<p><i>PUT_RC</i></p>
<p>A shortcut function for &quot;PUT($uri)-&gt;code&quot;.</p>
<p><i>PUT_HEAD</i></p>
<p>Throws out the content of the request, and returns the string representation of the request. Since the body has been thrown out, the representation will consist solely of the headers. Furthermore, &quot;PUT_HEAD&quot; inserts a &quot;#&quot; at the beginning of each line of the return string, so that the contents are suitable for printing to STDERR during your tests without interfering with the workings of &quot;Test::Harness&quot;.</p>
<p><i>POST</i></p>

<pre>  my $res = POST $uri, [ arg =&gt; $val, arg2 =&gt; $val ];
</pre>
<p>Sends a POST request to the Apache test server and returns an &quot;HTTP::Response&quot; object. An array reference of parameters passed as the second argument will be submitted to the Apache test server as the POST content. Parameters corresponding to those documented in Optional Parameters can follow the optional array reference of parameters, or after $uri.</p>
<p>To upload a chunk of data, simply use:</p>

<pre>  my $res = POST $uri, content =&gt; $data;
</pre>
<p><i>POST_STR</i></p>
<p>A shortcut function for &quot;POST($uri, @args)-&gt;content&quot;.</p>
<p><i>POST_BODY</i></p>
<p>A shortcut function for &quot;POST($uri, @args)-&gt;content&quot;.</p>
<p><i>POST_BODY_ASSERT</i></p>
<p>Use this function when your test is outputting content that you need to check, and you want to make sure that the request was successful before comparing the contents of the request. If the request was unsuccessful, &quot;POST_BODY_ASSERT&quot; will return an error message. Otherwise it will simply return the content of the request just as &quot;POST_BODY&quot; would.</p>
<p><i>POST_OK</i></p>
<p>A shortcut function for &quot;POST($uri, @args)-&gt;is_success&quot;.</p>
<p><i>POST_RC</i></p>
<p>A shortcut function for &quot;POST($uri, @args)-&gt;code&quot;.</p>
<p><i>POST_HEAD</i></p>
<p>Throws out the content of the request, and returns the string representation of the request. Since the body has been thrown out, the representation will consist solely of the headers. Furthermore, &quot;POST_HEAD&quot; inserts a &quot;#&quot; at the beginning of each line of the return string, so that the contents are suitable for printing to STDERR during your tests without interfering with the workings of &quot;Test::Harness&quot;.</p>
<p><i>UPLOAD</i></p>

<pre>  my $res = UPLOAD $uri, \@args, filename =&gt; $filename;
</pre>
<p>Sends a request to the Apache test server that includes an uploaded file. Other POST parameters can be passed as a second argument as an array reference.</p>
<p>&quot;Apache::TestRequest&quot; will read in the contents of the file named via the &quot;filename&quot; parameter for submission to the server. If you'd rather, you can submit use the &quot;content&quot; parameter instead of &quot;filename&quot;, and its value will be submitted to the Apache server as file contents:</p>

<pre>  my $res = UPLOAD $uri, undef, content =&gt; &quot;This is file content&quot;;
</pre>
<p>The name of the file sent to the server will simply be &quot;b&quot;. Note that in this case, you cannot pass other POST arguments to UPLOAD() -- they would be ignored.</p>
<p><i>UPLOAD_BODY</i></p>
<p>A shortcut function for &quot;UPLOAD($uri, @params)-&gt;content&quot;.</p>
<p><i>UPLOAD_BODY_ASSERT</i></p>
<p>Use this function when your test is outputting content that you need to check, and you want to make sure that the request was successful before comparing the contents of the request. If the request was unsuccessful, &quot;UPLOAD_BODY_ASSERT&quot; will return an error message. Otherwise it will simply return the content of the request just as &quot;UPLOAD_BODY&quot; would.</p>
<p><i>OPTIONS</i></p>

<pre>  my $res = OPTIONS $uri;
</pre>
<p>Sends an &quot;OPTIONS&quot; request to the Apache test server. Returns an &quot;HTTP::Response&quot; object with the <i>Allow</i> header, indicating which methods the server supports. Possible methods include &quot;OPTIONS&quot;, &quot;GET&quot;, &quot;HEAD&quot; and &quot;POST&quot;. This function thus can be useful for testing what options the Apache server supports. Consult the HTTPD 1.1 specification, section 9.2, at <i>http://www.faqs.org/rfcs/rfc2616.html</i> for more information.</p> <h3>URL Manipulation Functions</h3>
<p>&quot;Apache::TestRequest&quot; also includes a few helper functions to aid in the creation of urls used in the functions above.</p>
<p><i>&quot;module2path&quot;</i><i></i></p>

<pre>  $path = Apache::TestRequest::module2path($module_name);
</pre>
<p>Convert a module name to a path, safe for use in the various request methods above. e.g. &quot;::&quot; can't be used in URLs on win32. For example:</p>

<pre>  $path = Apache::TestRequest::module2path('Foo::Bar');
</pre>
<p>returns:</p>

<pre>  /Foo__Bar
</pre>
<p><i>&quot;module2url&quot;</i><i></i></p>

<pre>  $url = Apache::TestRequest::module2url($module);
  $url = Apache::TestRequest::module2url($module, \%options);
</pre>
<p>Convert a module name to a full URL including the current configurations &quot;hostname:port&quot; and sets &quot;module&quot; accordingly.</p>

<pre>  $url = Apache::TestRequest::module2url('Foo::Bar');
</pre>
<p>returns:</p>

<pre>  http://$hostname:$port/Foo__Bar
</pre>
<p>The default scheme used is &quot;http&quot;. You can override this by passing your preferred scheme into an optional second param. For example:</p>

<pre>  $module = 'MyTestModule::TestHandler';
  $url = Apache::TestRequest::module2url($module, {scheme =&gt; 'https'});
</pre>
<p>returns:</p>

<pre>  https://$hostname:$port/MyTestModule__TestHandler
</pre>
<p>You may also override the default path with a path of your own:</p>

<pre>  $module = 'MyTestModule::TestHandler';
  $url = Apache::TestRequest::module2url($module, {path =&gt; '/foo'});
</pre>
<p>returns:</p>

<pre>  http://$hostname:$port/foo
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables can affect the behavior of &quot;Apache::TestRequest&quot;:</p>
<dl> 
<dt>APACHE_TEST_PRETEND_NO_LWP</dt> 
<dd>If the environment variable &quot;APACHE_TEST_PRETEND_NO_LWP&quot; is set to a true value, &quot;Apache::TestRequest&quot; will pretend that LWP is not available so one can test whether the test suite will survive on a system which doesn't have libwww-perl installed.</dd> 
<dt>APACHE_TEST_HTTP_09_OK</dt> 
<dd>If the environment variable &quot;APACHE_TEST_HTTP_09_OK&quot; is set to a true value, &quot;Apache::TestRequest&quot; will allow HTTP/0.9 responses from the server to proceed. The default behavior is to die if the response protocol is not either HTTP/1.0 or HTTP/1.1.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Apache::Test is the main Apache testing module. Use it to set up your tests, create a plan, and to ensure that you have the Apache version and modules you need.</p>
<p>Use Apache::TestMM in your <i>Makefile.PL</i> to set up your distribution for testing.</p> <h2>AUTHOR</h2>
<p>Doug MacEachern with contributions from Geoffrey Young, Philippe M. Chiasson, Stas Bekman and others. Documentation by David Wheeler.</p>
<p>Questions can be asked at the test-dev &lt;at&gt; httpd.apache.org list. For more information see: <i>http://httpd.apache.org/test/</i> and <i>http://perl.apache.org/docs/general/testing/testing.html</i>.</p>
