---
title: "Mojolicious::Guides::Testing(3)"
name: "mojolicious-guides-testing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-guides-testing/"
description: "Mojolicious::Guides::Testing – Web Application Testing Made Easy"
---

<p>Mojolicious::Guides::Testing – Web Application Testing Made Easy</p> <h2>OVERVIEW</h2>
<p>This document is an introduction to testing web applications with Test::Mojo. Test::Mojo can be thought of as a module that provides all of the tools and testing assertions needed to test web applications in a Perl-ish way.</p>
<p>While Test::Mojo can be used to test any web application, it has shortcuts designed to make testing Mojolicious web applications easy and pain-free.</p>
<p>Please refer to the Test::Mojo documentation for a complete reference to many of the ideas and syntax introduced in this document.</p>
<p>A test file for a simple web application might look like:</p>

<pre>  use Mojo::Base -strict;
  use Test::Mojo;
  use Test::More;
  # Start a Mojolicious app named &quot;Celestial&quot;
  my $t = Test::Mojo-&gt;new('Celestial');
  # Post a JSON document
  $t-&gt;post_ok('/notifications' =&gt; json =&gt; {event =&gt; 'full moon'})
    -&gt;status_is(201)
    -&gt;json_is('/message' =&gt; 'notification created');
  # Perform GET requests and look at the responses
  $t-&gt;get_ok('/sunrise')
    -&gt;status_is(200)
    -&gt;content_like(qr/ am$/);
  $t-&gt;get_ok('/sunset')
    -&gt;status_is(200)
    -&gt;content_like(qr/ pm$/);
  # Post a URL-encoded form
  $t-&gt;post_ok('/insurance' =&gt; form =&gt; {name =&gt; 'Jimmy', amount =&gt; '€3.000.000'})
    -&gt;status_is(200);
  # Use Test::More's like() to check the response
  like $t-&gt;tx-&gt;res-&gt;dom-&gt;at('div#thanks')-&gt;text, qr/thank you/, 'thanks';
  done_testing();
</pre>
<p>In the rest of this document we'll explore these concepts and others related to Test::Mojo.</p> <h2>CONCEPTS</h2>
<p>Essentials every Mojolicious developer should know.</p> <h3>Test::Mojo at a glance</h3>
<p>The Test::More module bundled with Perl includes several primitive test assertions, such as &quot;ok&quot;, &quot;is&quot;, &quot;isnt&quot;, &quot;like&quot;, &quot;unlike&quot;, &quot;cmp_ok&quot;, etc. An assertion &quot;passes&quot; if its expression returns a true value. The assertion method prints &quot;ok&quot; or &quot;not ok&quot; if an assertion passes or fails (respectively).</p>
<p>Test::Mojo supplies additional test assertions organized around the web application request/response transaction (transport, response headers, response bodies, etc.), and WebSocket communications.</p>
<p>One interesting thing of note: the return value of Test::Mojo object assertions is always the test object itself, allowing us to &quot;chain&quot; test assertion methods. So rather than grouping related test statements like this:</p>

<pre>  $t-&gt;get_ok('/frogs');
  $t-&gt;status_is(200);
  $t-&gt;content_like(qr/bullfrog/);
  $t-&gt;content_like(qr/hypnotoad/);
</pre>
<p>Method chaining allows us to connect test assertions that belong together:</p>

<pre>  $t-&gt;get_ok('/frogs')
    -&gt;status_is(200)
    -&gt;content_like(qr/bullfrog/)
    -&gt;content_like(qr/hypnotoad/);
</pre>
<p>This makes for a much more <i>concise</i> and <i>coherent</i> testing experience: concise because we are not repeating the invocant for each test, and coherent because assertions that belong to the same request are syntactically bound in the same method chain.</p>
<p>Occasionally it makes sense to break up a test to perform more complex assertions on a response. Test::Mojo exposes the entire transaction object so you can get all the data you need from a response:</p>

<pre>  $t-&gt;put_ok('/bees' =&gt; json =&gt; {type =&gt; 'worker', name =&gt; 'Karl'})
    -&gt;status_is(202)
    -&gt;json_has('/id');
  # Pull out the id from the response
  my $newbee = $t-&gt;tx-&gt;res-&gt;json('/id');
  # Make a new request with data from the previous response
  $t-&gt;get_ok(&quot;/bees/$newbee&quot;)
    -&gt;status_is(200)
    -&gt;json_is('/name' =&gt; 'Karl');
</pre>
<p>The Test::Mojo object is <i>stateful</i>. As long as we haven't started a new transaction by invoking one of the *_ok methods, the request and response objects from the previous transaction are available in the Test::Mojo object:</p>

<pre>  # First transaction
  $t-&gt;get_ok('/frogs?q=bullfrog' =&gt; {'Content-Type' =&gt; 'application/json'})
    -&gt;status_is(200)
    -&gt;json_like('/0/species' =&gt; qr/catesbeianus/i);
  # Still first transaction
  $t-&gt;content_type_is('application/json');
  # Second transaction
  $t-&gt;get_ok('/frogs?q=banjo' =&gt; {'Content-Type' =&gt; 'text/html'})
    -&gt;status_is(200)
    -&gt;content_like(qr/interioris/i);
  # Still second transaction
  $t-&gt;content_type_is('text/html');
</pre>
<p>This statefulness also enables Test::Mojo to handle sessions, follow redirects, and inspect past responses during a redirect.</p> <h3>The Test::Mojo object</h3>
<p>The Test::Mojo object manages the Mojolicious application lifecycle (if a Mojolicious application class is supplied) as well as exposes the built-in Mojo::UserAgent object. To create a bare Test::Mojo object:</p>

<pre>  my $t = Test::Mojo-&gt;new;
</pre>
<p>This object initializes a Mojo::UserAgent object and provides a variety of test assertion methods for accessing a web application. For example, with this object, we could test any running web application:</p>

<pre>  $t-&gt;get_ok('https://www.google.com/')
    -&gt;status_is(200)
    -&gt;content_like(qr/search/i);
</pre>
<p>You can access the user agent directly if you want to make web requests without triggering test assertions:</p>

<pre>  my $tx = $t-&gt;ua-&gt;post('https://duckduckgo.com/html' =&gt; form =&gt; {q =&gt; 'hypnotoad'});
  $tx-&gt;result-&gt;dom-&gt;find('a.result__a')-&gt;each(sub { say $_-&gt;text });
</pre>
<p>See Mojo::UserAgent for the complete API and return values.</p> <h3>Testing Mojolicious applications</h3>
<p>If you pass the name of a Mojolicious application class (e.g., 'MyApp') to the Test::Mojo constructor, Test::Mojo will instantiate the class and start it, and cause it to listen on a random (unused) port number. Testing a Mojolicious application using Test::Mojo will never conflict with running applications, including the application you're testing.</p>
<p>The Mojo::UserAgent object in Test::Mojo will know where the application is running and make requests to it. Once the tests have completed, the Mojolicious application will be torn down.</p>

<pre>  # Listens on localhost:32114 (some unused TCP port)
  my $t = Test::Mojo-&gt;new('Frogs');
</pre>
<p>To test a Mojolicious::Lite application, pass the file path to the application script to the constructor.</p>

<pre>  # Load application script relative to the &quot;t&quot; directory
  use Mojo::File qw(curfile);
  my $t = Test::Mojo-&gt;new(curfile-&gt;dirname-&gt;sibling('myapp.pl'));
</pre>
<p>The object initializes a Mojo::UserAgent object, loads the Mojolicious application, binds and listens on a free TCP port (e.g., 32114), and starts the application event loop. When the Test::Mojo object ($t) goes out of scope, the application is stopped.</p>
<p>Relative URLs in the test object method assertions (&quot;get_ok&quot;, &quot;post_ok&quot;, etc.) will be sent to the Mojolicious application started by Test::Mojo:</p>

<pre>  # Rewritten to &quot;http://localhost:32114/frogs&quot;
  $t-&gt;get_ok('/frogs');
</pre>
<p>Test::Mojo has a lot of handy shortcuts built into it to make testing Mojolicious or Mojolicious::Lite applications enjoyable.</p>
<p><i>An example</i></p>
<p>Let's spin up a Mojolicious application using &quot;mojo generate app MyApp&quot;. The &quot;mojo&quot; utility will create a working application and a &quot;t&quot; directory with a working test file:</p>

<pre>  $ mojo generate app MyApp
  [mkdir] /my_app/script
  [write] /my_app/script/my_app
  [chmod] /my_app/script/my_app 744
  ...
  [mkdir] /my_app/t
  [write] /my_app/t/basic.t
  ...
</pre>
<p>Let's run the tests (we'll create the &quot;log&quot; directory to quiet the application output):</p>

<pre>  $ cd my_app
  $ mkdir log
  $ prove -lv t
  t/basic.t ..
  ok 1 - GET /
  ok 2 - 200 OK
  ok 3 - content is similar
  1..3
  ok
  All tests successful.
  Files=1, Tests=3,  0 wallclock secs ( 0.03 usr  0.01 sys +  0.33 cusr  0.07 csys =  0.44 CPU)
  Result: PASS
</pre>
<p>The boilerplate test file looks like this:</p>

<pre>  use Mojo::Base -strict;
  use Test::More;
  use Test::Mojo;
  my $t = Test::Mojo-&gt;new('MyApp');
  $t-&gt;get_ok('/')-&gt;status_is(200)-&gt;content_like(qr/Mojolicious/i);
  done_testing();
</pre>
<p>Here we can see our application class name &quot;MyApp&quot; is passed to the Test::Mojo constructor. Under the hood, Test::Mojo creates a new Mojo::Server instance, loads &quot;MyApp&quot; (which we just created), and runs the application. We write our tests with relative URLs because Test::Mojo takes care of getting the request to the running test application (since its port may change between runs).</p>
<p><i>Testing with configuration data</i></p>
<p>We can alter the behavior of our application using environment variables (such as &quot;MOJO_MODE&quot;) and through configuration values. One nice feature of Test::Mojo is its ability to pass configuration values directly from its constructor.</p>
<p>Let's modify our application and add a &quot;feature flag&quot; to enable a new feature when the &quot;enable_weather&quot; configuration value is set:</p>

<pre>  # Load configuration from hash returned by &quot;my_app.conf&quot;
  my $config = $self-&gt;plugin('Config');
  # Normal route to controller
  $r-&gt;get('/')-&gt;to('example#welcome');
  # NEW: this route only exists if &quot;enable_weather&quot; is set in the configuration
  if ($config-&gt;{enable_weather}) {
    $r-&gt;get('/weather' =&gt; sub ($c) {
      $c-&gt;render(text =&gt; &quot;It's hot! 🔥&quot;);
    });
  }
</pre>
<p>To test this new feature, we don't even need to create a configuration file—we can simply pass the configuration data to the application directly via Test::Mojo's constructor:</p>

<pre>  my $t = Test::Mojo-&gt;new(MyApp =&gt; {enable_weather =&gt; 1});
  $t-&gt;get_ok('/')-&gt;status_is(200)-&gt;content_like(qr/Mojolicious/i);
  $t-&gt;get_ok('/weather')-&gt;status_is(200)-&gt;content_like(qr/🔥/);
</pre>
<p>When we run these tests, Test::Mojo will pass this configuration data to the application, which will cause it to create a special &quot;/weather&quot; route that we can access in our tests. Unless &quot;enable_weather&quot; is set in a configuration file, this route will not exist when the application runs. Feature flags like this allow us to do soft rollouts of features, targeting a small audience for a period of time. Once the feature has been proven, we can refactor the conditional and make it a full release.</p>
<p>This example shows how easy it is to start testing a Mojolicious application and how to set specific application configuration directives from a test file.</p>
<p><i>Testing application helpers</i></p>
<p>Let's say we register a helper in our application to generate an HTTP Basic Authorization header:</p>

<pre>  use Mojo::Util qw(b64_encode);
  app-&gt;helper(basic_auth =&gt; sub ($c, @values) {
    return {Authorization =&gt; 'Basic ' . b64_encode join(':' =&gt; @values), ''};
  });
</pre>
<p>How do we test application helpers like this? Test::Mojo has access to the application object, which allows us to invoke helpers from our test file:</p>

<pre>  my $t = Test::Mojo-&gt;new('MyApp');
  is_deeply $t-&gt;app-&gt;basic_auth(bif =&gt; &quot;Bif's Passwerdd&quot;), {Authorization =&gt; 'Basic YmlmOkJpZidzIFBhc3N3ZXJkZA=='},
    'correct header value';
</pre>
<p>Any aspect of the application (helpers, plugins, routes, etc.) can be introspected from Test::Mojo through the application object. This enables us to get deep test coverage of Mojolicious-based applications.</p> <h2>ASSERTIONS</h2>
<p>This section describes the basic test assertions supplied by Test::Mojo. There are four broad categories of assertions for HTTP requests:</p>
<ul> <li>HTTP requests</li> <li>HTTP response status</li> <li>HTTP response headers</li> <li>HTTP response content/body</li>
</ul>
<p>WebSocket test assertions are covered in &quot;Testing WebSocket web services&quot;.</p> <h3>HTTP request assertions</h3>
<p>Test::Mojo has a Mojo::UserAgent object that allows it to make HTTP requests and check for HTTP transport errors. HTTP request assertions include &quot;get_ok&quot;, &quot;post_ok&quot;, etc. These assertions do not test whether the request was handled <i>successfully</i>, only that the web application handled the request in an HTTP compliant way.</p>
<p>You may also make HTTP requests using custom verbs (beyond &quot;GET&quot;, &quot;POST&quot;, &quot;PUT&quot;, etc.) by building your own transaction object. See &quot;Custom transactions&quot; below.</p>
<p><i>Using HTTP request assertions</i></p>
<p>To post a URL-encoded form to the &quot;/calls&quot; endpoint of an application, we simply use the &quot;form&quot; content type shortcut:</p>

<pre>  $t-&gt;post_ok('/calls' =&gt; form =&gt; {to =&gt; '+43.55.555.5555'});
</pre>
<p>Which will create the following HTTP request:</p>

<pre>  POST /calls HTTP/1.1
  Content-Length: 20
  Content-Type: application/x-www-form-urlencoded
  to=%2B43.55.555.5555
</pre>
<p>The *_ok HTTP request assertion methods accept the same arguments as their corresponding Mojo::UserAgent methods (except for the callback argument). This allows us to set headers and build query strings for authentic test situations:</p>

<pre>  $t-&gt;get_ok('/internal/personnel' =&gt; {Authorization =&gt; 'Token secret-password'} =&gt; form =&gt; {q =&gt; 'Professor Plum'});
</pre>
<p>which generates the following request:</p>

<pre>  GET /internal/personnel?q=Professor+Plum HTTP/1.1
  Content-Length: 0
  Authorization: Token secret-password
</pre>
<p>The &quot;form&quot; content generator (see Mojo::UserAgent::Transactor) will generate a query string for &quot;GET&quot; requests and &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; for POST requests.</p>
<p>While these *_ok assertions make the HTTP <i>requests</i> we expect, they tell us little about <i>how well</i> the application handled the request. The application we're testing might have returned any content-type, body, or HTTP status code (200, 302, 400, 404, 500, etc.) and we wouldn't know it.</p>
<p>Test::Mojo provides assertions to test almost every aspect of the HTTP response, including the HTTP response status code, the value of the &quot;Content-Type&quot; header, and other arbitrary HTTP header information.</p> <h3>HTTP response status code</h3>
<p>While not technically an HTTP header, the status line is the first line in an HTTP response and is followed by the response headers. Testing the response status code is common in REST-based and other web applications that use the HTTP status codes to broadly indicate the type of response the server is returning.</p>
<p>Testing the status code is as simple as adding the &quot;status_is&quot; assertion:</p>

<pre>  $t-&gt;post_ok('/doorbell' =&gt; form =&gt; {action =&gt; 'ring once'})
    -&gt;status_is(200);
</pre>
<p>Along with &quot;status_isnt&quot;, this will cover most needs. For more elaborate status code testing, you can access the response internals directly:</p>

<pre>  $t-&gt;post_ok('/doorbell' =&gt; form =&gt; {action =&gt; 'ring once'});
  is $t-&gt;tx-&gt;res-&gt;message, 'Moved Permanently', 'try next door';
</pre> <h3>HTTP response headers</h3>
<p>Test::Mojo allows us to inspect and make assertions about HTTP response headers. The &quot;Content-Type&quot; header is commonly tested and has its own assertion:</p>

<pre>  $t-&gt;get_ok('/map-of-the-world.pdf')
    -&gt;content_type_is('application/pdf');
</pre>
<p>This is equivalent to the more verbose:</p>

<pre>  $t-&gt;get_ok('/map-of-the-world.pdf')
    -&gt;header_is('Content-Type' =&gt; 'application/pdf');
</pre>
<p>We can test for multiple headers in a single response using method chains:</p>

<pre>  $t-&gt;get_ok('/map-of-the-world.pdf')
    -&gt;content_type_is('application/pdf')
    -&gt;header_isnt('Compression' =&gt; 'gzip')
    -&gt;header_unlike('Server' =&gt; qr/IIS/i);
</pre> <h3>HTTP response content assertions</h3>
<p>Test::Mojo also exposes a rich set of assertions for testing the body of a response, whether that body be HTML, plain-text, or JSON. The &quot;content_*&quot; methods look at the body of the response as plain text (as defined by the response's character set):</p>

<pre>  $t-&gt;get_ok('/scary-things/spiders.json')
    -&gt;content_is('{&quot;arachnid&quot;:&quot;brown recluse&quot;}');
</pre>
<p>Although this is a JSON document, &quot;content_is&quot; treats it as if it were a text document. This may be useful for situations where we're looking for a particular string and not concerned with the structure of the document. For example, we can do the same thing with an HTML document:</p>

<pre>  $t-&gt;get_ok('/scary-things/spiders.html')
    -&gt;content_like(qr{&lt;title&gt;All The Spiders&lt;/title&gt;});
</pre>
<p>But because Test::Mojo has access to everything that Mojo::UserAgent does, we can introspect JSON documents as well as DOM-based documents (HTML, XML) with assertions that allow us to check for the existence of elements as well as inspect the content of text nodes.</p>
<p><i>JSON response assertions</i></p>
<p>Test::Mojo's Mojo::UserAgent has access to a JSON parser, which allows us to test to see if a JSON response contains a value at a location in the document using JSON pointer syntax:</p>

<pre>  $t-&gt;get_ok('/animals/friendly.json')
    -&gt;json_has('/beings/jeremiah/age');
</pre>
<p>This assertion tells us that the &quot;friendly.json&quot; document contains a value at the &quot;/beings/jeremiah/age&quot; JSON pointer location. We can also inspect the value at JSON pointer locations:</p>

<pre>  $t-&gt;get_ok('/animals/friendly.json')
    -&gt;json_has('/beings/jeremiah/age')
    -&gt;json_is('/beings/jeremiah/age' =&gt; 42)
    -&gt;json_like('/beings/jeremiah/species' =&gt; qr/bullfrog/i);
</pre>
<p>JSON pointer syntax makes testing JSON responses simple and readable.</p>
<p><i>DOM response assertions</i></p>
<p>We can also inspect HTML and XML responses using the Mojo::DOM parser in the user agent. Here are a few examples from the Test::Mojo documentation:</p>

<pre>  $t-&gt;text_is('div.foo[x=y]' =&gt; 'Hello!');
  $t-&gt;text_is('html head title' =&gt; 'Hello!', 'right title');
</pre>
<p>The Mojo::DOM parser uses the CSS selector syntax described in Mojo::DOM::CSS, allowing us to test for values in HTML and XML documents without resorting to typically verbose and inflexible DOM traversal methods.</p> <h2>ADVANCED TOPICS</h2>
<p>This section describes some complex (but common) testing situations that Test::Mojo excels in making simple.</p> <h3>Redirects</h3>
<p>The Mojo::UserAgent object in Test::Mojo can handle HTTP redirections internally to whatever level you need. Let's say we have a web service that redirects &quot;/1&quot; to &quot;/2&quot;, &quot;/2&quot; redirects to &quot;/3&quot;, &quot;/3&quot; redirects to &quot;/4&quot;, and &quot;/4&quot; redirects to &quot;/5&quot;:</p>

<pre>  GET /1
</pre>
<p>returns:</p>

<pre>  302 Found
  Location: /2
</pre>
<p>and:</p>

<pre>  GET /2
</pre>
<p>returns:</p>

<pre>  302 Found
  Location: /3
</pre>
<p>and so forth, up to &quot;/5&quot;:</p>

<pre>  GET /5
</pre>
<p>which returns the data we wanted:</p>

<pre>  200 OK
  {&quot;message&quot;:&quot;this is five&quot;}
</pre>
<p>We can tell the user agent in Test::Mojo how to deal with redirects. Each test is making a request to &quot;GET /1&quot;, but we vary the number of redirects the user agent should follow with each test:</p>

<pre>  my $t = Test::Mojo-&gt;new;
  $t-&gt;get_ok('/1')
    -&gt;header_is(location =&gt; '/2');
  $t-&gt;ua-&gt;max_redirects(1);
  $t-&gt;get_ok('/1')
    -&gt;header_is(location =&gt; '/3');
  $t-&gt;ua-&gt;max_redirects(2);
  $t-&gt;get_ok('/1')
    -&gt;header_is(location =&gt; '/4');
  # Look at the previous hop
  is $t-&gt;tx-&gt;previous-&gt;res-&gt;headers-&gt;location, '/3', 'previous redirect';
  $t-&gt;ua-&gt;max_redirects(3);
  $t-&gt;get_ok('/1')
    -&gt;header_is(location =&gt; '/5');
  $t-&gt;ua-&gt;max_redirects(4);
  $t-&gt;get_ok('/1')
    -&gt;json_is('/message' =&gt; 'this is five');
</pre>
<p>When we set &quot;max_redirects&quot;, it stays set for the life of the test object until we change it.</p>
<p>Test::Mojo's handling of HTTP redirects eliminates the need for making many, sometimes an unknown number, of redirections to keep testing precise and easy to follow (ahem).</p> <h3>Cookies and session management</h3>
<p>We can use Test::Mojo to test applications that keep session state in cookies. By default, the Mojo::UserAgent object in Test::Mojo will manage session for us by saving and sending cookies automatically, just like common web browsers:</p>

<pre>  use Mojo::Base -strict;
  use Test::More;
  use Test::Mojo;
  my $t = Test::Mojo-&gt;new('MyApp');
  # No authorization cookie
  $t-&gt;get_ok('/')
    -&gt;status_is(401)
    -&gt;content_is('Please log in');
  # Application sets an authorization cookie
  $t-&gt;post_ok('/login' =&gt; form =&gt; {password =&gt; 'let me in'})
    -&gt;status_is(200)
    -&gt;content_is('You are logged in');
  # Sends the cookie from the previous transaction
  $t-&gt;get_ok('/')
    -&gt;status_is(200)
    -&gt;content_like(qr/You logged in at \d+/);
  # Clear the cookies
  $t-&gt;reset_session;
  # No authorization cookie again
  $t-&gt;get_ok('/')
    -&gt;status_is(401)
    -&gt;content_is('Please log in');
</pre>
<p>We can also inspect cookies in responses for special values through the transaction's response (Mojo::Message::Response) object:</p>

<pre>  $t-&gt;get_ok('/');
  like $t-&gt;tx-&gt;res-&gt;cookie('smarty'), qr/smarty=pants/, 'cookie found';
</pre> <h3>Custom transactions</h3>
<p>Let's say we have an application that responds to a new HTTP verb &quot;RING&quot; and to use it we must also pass in a secret cookie value. This is not a problem. We can test the application by creating a Mojo::Transaction object, setting the cookie (see Mojo::Message::Request), then passing the transaction object to &quot;request_ok&quot;:</p>

<pre>  # Use custom &quot;RING&quot; verb
  my $tx = $t-&gt;ua-&gt;build_tx(RING =&gt; '/doorbell');
  # Set a special cookie
  $tx-&gt;req-&gt;cookies({name =&gt; 'Secret', value =&gt; &quot;don't tell anybody&quot;});
  # Make the request
  $t-&gt;request_ok($tx)
    -&gt;status_is(200)
    -&gt;json_is('/status' =&gt; 'ding dong');
</pre> <h3>Testing WebSocket web services</h3>
<p>While the message flow on WebSocket connections can be rather dynamic, it more often than not is quite predictable, which allows this rather pleasant Test::Mojo WebSocket API to be used:</p>

<pre>  use Mojo::Base -strict;
  use Test::More;
  use Test::Mojo;
  # Test echo web service
  my $t = Test::Mojo-&gt;new('EchoService');
  $t-&gt;websocket_ok('/echo')
    -&gt;send_ok('Hello Mojo!')
    -&gt;message_ok
    -&gt;message_is('echo: Hello Mojo!')
    -&gt;finish_ok;
  # Test JSON web service
  $t-&gt;websocket_ok('/echo.json')
    -&gt;send_ok({json =&gt; {test =&gt; [1, 2, 3]}})
    -&gt;message_ok
    -&gt;json_message_is('/test' =&gt; [1, 2, 3])
    -&gt;finish_ok;
  done_testing();
</pre>
<p>Because of their inherent asynchronous nature, testing WebSocket communications can be tricky. The Test::Mojo WebSocket assertions serialize messages via event loop primitives. This enables us to treat WebSocket messages as if they were using the same request-response communication pattern we're accustomed to with HTTP.</p>
<p>To illustrate, let's walk through these tests. In the first test, we use the &quot;websocket_ok&quot; assertion to ensure that we can connect to our application's WebSocket route at &quot;/echo&quot; and that it's &quot;speaking&quot; WebSocket protocol to us. The next &quot;send_ok&quot; assertion tests the connection again (in case it closed, for example) and attempts to send the message &quot;Hello Mojo!&quot;. The next assertion, &quot;message_ok&quot;, blocks (using the Mojo::IOLoop singleton in the application) and waits for a response from the server. The response is then compared with 'echo: Hello Mojo!' in the &quot;message_is&quot; assertion, and finally we close and test our connection status again with &quot;finish_ok&quot;.</p>
<p>The second test is like the first, but now we're sending and expecting JSON documents at &quot;/echo.json&quot;. In the &quot;send_ok&quot; assertion we take advantage of Mojo::UserAgent's JSON content generator (see Mojo::UserAgent::Transactor) to marshal hash and array references into JSON documents, and then send them as a WebSocket message. We wait (block) for a response from the server with &quot;message_ok&quot;. Then because we're expecting a JSON document back, we can leverage &quot;json_message_ok&quot; which parses the WebSocket response body and returns an object we can access through Mojo::JSON::Pointer syntax. Then we close (and test) our WebSocket connection.</p>
<p>Testing WebSocket servers does not get any simpler than with Test::Mojo.</p> <h3>Extending Test::Mojo</h3>
<p>If you see that you're writing a lot of test assertions that aren't chainable, you may benefit from writing your own test assertions. Let's say we want to test the &quot;Location&quot; header after a redirect. We'll create a new class with Role::Tiny that implements a test assertion named &quot;location_is&quot;:</p>

<pre>  package Test::Mojo::Role::Location;
  use Mojo::Base -role, -signatures;
  sub location_is ($self, $value, $desc = &quot;Location: $value&quot;) {
    return $self-&gt;test('is', $self-&gt;tx-&gt;res-&gt;headers-&gt;location, $value, $desc);
  }
  1;
</pre>
<p>When we make new test assertions using roles, we want to use method signatures that match other *_is methods in Test::Mojo, so here we accept the test object, the value to compare, and an optional description.</p>
<p>We assign a default description value ($desc), then we use &quot;test&quot; in Test::Mojo to compare the location header with the expected header value, and finally propagates the Test::Mojo object for method chaining.</p>
<p>With this new package, we're ready to compose a new test object that uses the role:</p>

<pre>  my $t = Test::Mojo-&gt;with_roles('+Location')-&gt;new('MyApp');
  $t-&gt;post_ok('/redirect/mojo' =&gt; json =&gt; {message =&gt; 'Mojo, here I come!'})
    -&gt;status_is(302)
    -&gt;location_is('http://mojolicious.org')
    -&gt;or(sub { diag 'I miss tempire.' });
</pre>
<p>In this section we've covered how to add custom test assertions to Test::Mojo with roles and how to use those roles to simplify testing.</p> <h2>MORE</h2>
<p>You can continue with Mojolicious::Guides now or take a look at the Mojolicious wiki &lt;https://github.com/mojolicious/mojo/wiki&gt;, which contains a lot more documentation and examples by many different authors.</p> <h2>SUPPORT</h2>
<p>If you have any questions the documentation might not yet answer, don't hesitate to ask in the Forum &lt;https://forum.mojolicious.org&gt;, or on IRC &lt;https://web.libera.chat/#mojo&gt;.</p>
