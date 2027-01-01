---
title: "Plack::Test(3)"
name: "plack-test"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-test/"
description: "Plack::Test – Test PSGI applications with various backends"
---

<p>Plack::Test – Test PSGI applications with various backends</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Test;
  use HTTP::Request::Common;
  # Simple OO interface
  my $app = sub { return [ 200, [], [ "Hello" ] ] };
  my $test = Plack::Test-&gt;create($app);
  my $res = $test-&gt;request(GET "/");
  is $res-&gt;content, "Hello";
  # traditional - named params
  test_psgi
      app =&gt; sub {
          my $env = shift;
          return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ "Hello World" ] ],
      },
      client =&gt; sub {
          my $cb  = shift;
          my $req = HTTP::Request-&gt;new(GET =&gt; "http://localhost/hello");
          my $res = $cb-&gt;($req);
          like $res-&gt;content, qr/Hello World/;
      };
  # positional params (app, client)
  my $app = sub { return [ 200, [], [ "Hello" ] ] };
  test_psgi $app, sub {
      my $cb  = shift;
      my $res = $cb-&gt;(GET "/");
      is $res-&gt;content, "Hello";
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Test is a unified interface to test PSGI applications using HTTP::Request and HTTP::Response objects. It also allows you to run PSGI applications in various ways. The default backend is &quot;Plack::Test::MockHTTP&quot;, but you may also use any Plack::Handler implementation to run live HTTP requests against a web server.</p> <h2>METHODS</h2>
<dl> 
<dt>create</dt> 
<dd> <pre>  $test = Plack::Test-&gt;create($app, %options);
    </pre> <p>creates an instance of Plack::Test implementation class. $app has to be a valid PSGI application code reference.</p> </dd> 
<dt>request</dt> 
<dd> <pre>  $res = $test-&gt;request($request);
    </pre> <p>takes an HTTP::Request object, runs it through the PSGI application to test and returns an HTTP::Response object.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>Plack::Test also provides a functional interface that takes two callbacks, each of which represents PSGI application and HTTP client code that tests the application.</p>
<dl> 
<dt>test_psgi</dt> 
<dd> <pre>  test_psgi $app, $client;
  test_psgi app =&gt; $app, client =&gt; $client;
    </pre> <p>Runs the client test code $client against a PSGI application $app. The client callback gets one argument $cb, a callback that accepts an &quot;HTTP::Request&quot; object and returns an &quot;HTTP::Response&quot; object.</p> <p>Use HTTP::Request::Common to import shortcuts for creating requests for &quot;GET&quot;, &quot;POST&quot;, &quot;DELETE&quot;, and &quot;PUT&quot; operations.</p> <p>For your convenience, the &quot;HTTP::Request&quot; given to the callback automatically uses the HTTP protocol and the localhost (<i>127.0.0.1</i> by default), so the following code just works:</p>  <pre>  use HTTP::Request::Common;
  test_psgi $app, sub {
      my $cb  = shift;
      my $res = $cb-&gt;(GET &quot;/hello&quot;);
  };
    </pre> <p>Note that however, it is not a good idea to pass an arbitrary (i.e. user-input) string to &quot;GET&quot; or even &quot;HTTP::Request-&gt;new&quot; by assuming that it always represents a path, because:</p>  <pre>  my $req = GET &quot;//foo/bar&quot;;
    </pre> <p>would represent a request for a URL that has no scheme, has a hostname <i>foo</i> and a path <i>/bar</i>, instead of a path <i>//foo/bar</i> which you might actually want.</p> </dd>
</dl> <h2>OPTIONS</h2>
<p>Specify the Plack::Test backend using the environment variable &quot;PLACK_TEST_IMPL&quot; or $Plack::Test::Impl package variable.</p>
<p>The available values for the backend are:</p>
<dl> 
<dt>MockHTTP</dt> 
<dd>(Default) Creates a PSGI env hash out of HTTP::Request object, runs the PSGI application in-process and returns HTTP::Response.</dd> 
<dt>Server</dt> 
<dd>Runs one of Plack::Handler backends (&quot;Standalone&quot; by default) and sends live HTTP requests to test.</dd> 
<dt>ExternalServer</dt> 
<dd>Runs tests against an external server specified in the &quot;PLACK_TEST_EXTERNALSERVER_URI&quot; environment variable instead of spawning the application in a server locally.</dd>
</dl>
<p>For instance, test your application with the &quot;HTTP::Server::ServerSimple&quot; server backend with:</p>

<pre>  &gt; env PLACK_TEST_IMPL=Server PLACK_SERVER=HTTP::Server::ServerSimple \
    prove -l t/test.t
</pre> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
