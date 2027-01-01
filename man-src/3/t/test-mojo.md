---
title: "Test::Mojo(3)"
name: "test-mojo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mojo/"
description: "Test::Mojo – Testing Mojo"
---

<p>Test::Mojo – Testing Mojo</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More;
  use Test::Mojo;
  my $t = Test::Mojo-&gt;new('MyApp');
  # HTML/XML
  $t-&gt;get_ok('/welcome')-&gt;status_is(200)-&gt;text_is('div#message' =&gt; 'Hello!');
  # JSON
  $t-&gt;post_ok('/search.json' =&gt; form =&gt; {q =&gt; 'Perl'})
    -&gt;status_is(200)
    -&gt;header_is('Server' =&gt; 'Mojolicious (Perl)')
    -&gt;header_isnt('X-Bender' =&gt; 'Bite my shiny metal ass!')
    -&gt;json_is('/results/4/title' =&gt; 'Perl rocks!')
    -&gt;json_like('/results/7/title' =&gt; qr/Perl/);
  # WebSocket
  $t-&gt;websocket_ok('/echo')
    -&gt;send_ok('hello')
    -&gt;message_ok
    -&gt;message_is('echo: hello')
    -&gt;finish_ok;
  # Server-Sent Events (SSE)
  $t-&gt;get_sse_ok('/events')
    -&gt;status_is(200)
    -&gt;sse_ok
    -&gt;sse_type_is('message')
    -&gt;sse_text_is('hello mojo')
    -&gt;sse_finish_ok;
  done_testing();</code></pre><h2>DESCRIPTION</h2>
<p>Test::Mojo is a test user agent based on Mojo::UserAgent, it is usually used together with Test::More to test Mojolicious applications. Just run your tests with prove.</p>

<pre>  $ prove -l -v
  $ prove -l -v t/foo.t
</pre>
<p>If it is not already defined, the &quot;MOJO_LOG_LEVEL&quot; environment variable will be set to &quot;trace&quot; or &quot;fatal&quot;, depending on the value of the &quot;HARNESS_IS_VERBOSE&quot; environment variable. And to make it esier to test HTTPS/WSS web services &quot;insecure&quot; in Mojo::UserAgent will be activated by default for &quot;ua&quot;.</p>
<p>See Mojolicious::Guides::Testing for more.</p> <h2>ATTRIBUTES</h2>
<p>Test::Mojo implements the following attributes.</p> <h3>handler</h3>
<pre>  my $cb = $t-&gt;handler;
  $t     = $t-&gt;handler(sub {...});
</pre>
<p>A callback to connect Test::Mojo with Test::More.</p>

<pre>  $t-&gt;handler(sub ($name, @args) {
    return Test::More-&gt;can($name)-&gt;(@args);
  });
</pre> <h3>message</h3>
<pre>  my $msg = $t-&gt;message;
  $t      = $t-&gt;message([text =&gt; $bytes]);
</pre>
<p>Current WebSocket message represented as an array reference containing the frame type and payload.</p>

<pre>  # More specific tests
  use Mojo::JSON qw(decode_json);
  my $hash = decode_json $t-&gt;message-&gt;[1];
  is ref $hash, 'HASH', 'right reference';
  is $hash-&gt;{foo}, 'bar', 'right value';
  # Test custom message
  $t-&gt;message([binary =&gt; $bytes])
    -&gt;json_message_has('/foo/bar')
    -&gt;json_message_hasnt('/bar')
    -&gt;json_message_is('/foo/baz' =&gt; {yada =&gt; [1, 2, 3]});
</pre> <h3>sse</h3>
<pre>  my $event = $t-&gt;sse;
  $t        = $t-&gt;sse({type =&gt; 'message', text =&gt; 'working!'});
</pre>
<p>Current Server-Sent Event (SSE) represented as a hash reference. Note that this attribute is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>success</h3>
<pre>  my $bool = $t-&gt;success;
  $t       = $t-&gt;success($bool);
</pre>
<p>True if the last test was successful.</p>

<pre>  # Build custom tests
  my $location_is = sub ($t, $value, $desc = '') {
    $desc ||= &quot;Location: $value&quot;;
    local $Test::Builder::Level = $Test::Builder::Level + 1;
    return $t-&gt;success(is($t-&gt;tx-&gt;res-&gt;headers-&gt;location, $value, $desc));
  };
  $t-&gt;get_ok('/')
    -&gt;status_is(302)
    -&gt;$location_is('https://mojolicious.org')
    -&gt;or(sub { diag 'Must have been Joel!' });
</pre> <h3>tx</h3>
<pre>  my $tx = $t-&gt;tx;
  $t     = $t-&gt;tx(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Current transaction, usually a Mojo::Transaction::HTTP or Mojo::Transaction::WebSocket object.</p>

<pre>  # More specific tests
  is $t-&gt;tx-&gt;res-&gt;json-&gt;{foo}, 'bar', 'right value';
  ok $t-&gt;tx-&gt;res-&gt;content-&gt;is_multipart, 'multipart content';
  is $t-&gt;tx-&gt;previous-&gt;res-&gt;code, 302, 'right status';
</pre> <h3>ua</h3>
<pre>  my $ua = $t-&gt;ua;
  $t     = $t-&gt;ua(Mojo::UserAgent-&gt;new);
</pre>
<p>User agent used for testing, defaults to a Mojo::UserAgent object.</p>

<pre>  # Allow redirects
  $t-&gt;ua-&gt;max_redirects(10);
  $t-&gt;get_ok('/redirect')-&gt;status_is(200)-&gt;content_like(qr/redirected/);
  # Switch protocol from HTTP to HTTPS
  $t-&gt;ua-&gt;server-&gt;url('https');
  $t-&gt;get_ok('/secure')-&gt;status_is(200)-&gt;content_like(qr/secure/);
  # Use absolute URL for request with Basic authentication
  my $url = $t-&gt;ua-&gt;server-&gt;url-&gt;userinfo('sri:secr3t')-&gt;path('/secrets.json');
  $t-&gt;post_ok($url =&gt; json =&gt; {limit =&gt; 10})
    -&gt;status_is(200)
    -&gt;json_is('/1/content', 'Mojo rocks!');
  # Customize all transactions (including followed redirects)
  $t-&gt;ua-&gt;on(start =&gt; sub ($ua, $tx) { $tx-&gt;req-&gt;headers-&gt;accept_language('en-US') });
  $t-&gt;get_ok('/hello')-&gt;status_is(200)-&gt;content_like(qr/Howdy/);
</pre> <h2>METHODS</h2>
<p>Test::Mojo inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>app</h3>
<pre>  my $app = $t-&gt;app;
  $t      = $t-&gt;app(Mojolicious-&gt;new);
</pre>
<p>Access application with &quot;app&quot; in Mojo::UserAgent::Server.</p>

<pre>  # Change log level
  $t-&gt;app-&gt;log-&gt;level('fatal');
  # Test application directly
  is $t-&gt;app-&gt;defaults-&gt;{foo}, 'bar', 'right value';
  ok $t-&gt;app-&gt;routes-&gt;find('echo')-&gt;is_websocket, 'WebSocket route';
  my $c = $t-&gt;app-&gt;build_controller;
  ok $c-&gt;render(template =&gt; 'foo'), 'rendering was successful';
  is $c-&gt;res-&gt;status, 200, 'right status';
  is $c-&gt;res-&gt;body, 'Foo!', 'right content';
  # Change application behavior
  $t-&gt;app-&gt;hook(before_dispatch =&gt; sub ($c) {
    $c-&gt;render(text =&gt; 'This request did not reach the router.') if $c-&gt;req-&gt;url-&gt;path-&gt;contains('/user');
  });
  $t-&gt;get_ok('/user')-&gt;status_is(200)-&gt;content_like(qr/not reach the router/);
  # Extract additional information
  my $stash;
  $t-&gt;app-&gt;hook(after_dispatch =&gt; sub ($c) { $stash = $c-&gt;stash });
  $t-&gt;get_ok('/hello')-&gt;status_is(200);
  is $stash-&gt;{foo}, 'bar', 'right value';
</pre> <h3>attr_is</h3>
<pre>  $t = $t-&gt;attr_is('img.cat', 'alt', 'Grumpy cat');
  $t = $t-&gt;attr_is('img.cat', 'alt', 'Grumpy cat', 'right alt text');
</pre>
<p>Checks text content of attribute with &quot;attr&quot; in Mojo::DOM at the CSS selectors first matching HTML/XML element for exact match with &quot;at&quot; in Mojo::DOM.</p> <h3>attr_isnt</h3>
<pre>  $t = $t-&gt;attr_isnt('img.cat', 'alt', 'Calm cat');
  $t = $t-&gt;attr_isnt('img.cat', 'alt', 'Calm cat', 'different alt text');
</pre>
<p>Opposite of &quot;attr_is&quot;.</p> <h3>attr_like</h3>
<pre>  $t = $t-&gt;attr_like('img.cat', 'alt', qr/Grumpy/);
  $t = $t-&gt;attr_like('img.cat', 'alt', qr/Grumpy/, 'right alt text');
</pre>
<p>Checks text content of attribute with &quot;attr&quot; in Mojo::DOM at the CSS selectors first matching HTML/XML element for similar match with &quot;at&quot; in Mojo::DOM.</p> <h3>attr_unlike</h3>
<pre>  $t = $t-&gt;attr_unlike('img.cat', 'alt', qr/Calm/);
  $t = $t-&gt;attr_unlike('img.cat', 'alt', qr/Calm/, 'different alt text');
</pre>
<p>Opposite of &quot;attr_like&quot;.</p> <h3>content_is</h3>
<pre>  $t = $t-&gt;content_is('working!');
  $t = $t-&gt;content_is('working!', 'right content');
</pre>
<p>Check response content for exact match after retrieving it from &quot;text&quot; in Mojo::Message.</p> <h3>content_isnt</h3>
<pre>  $t = $t-&gt;content_isnt('working!');
  $t = $t-&gt;content_isnt('working!', 'different content');
</pre>
<p>Opposite of &quot;content_is&quot;.</p> <h3>content_like</h3>
<pre>  $t = $t-&gt;content_like(qr/working!/);
  $t = $t-&gt;content_like(qr/working!/, 'right content');
</pre>
<p>Check response content for similar match after retrieving it from &quot;text&quot; in Mojo::Message.</p> <h3>content_type_is</h3>
<pre>  $t = $t-&gt;content_type_is('text/html');
  $t = $t-&gt;content_type_is('text/html', 'right content type');
</pre>
<p>Check response &quot;Content-Type&quot; header for exact match.</p> <h3>content_type_isnt</h3>
<pre>  $t = $t-&gt;content_type_isnt('text/html');
  $t = $t-&gt;content_type_isnt('text/html', 'different content type');
</pre>
<p>Opposite of &quot;content_type_is&quot;.</p> <h3>content_type_like</h3>
<pre>  $t = $t-&gt;content_type_like(qr/text/);
  $t = $t-&gt;content_type_like(qr/text/, 'right content type');
</pre>
<p>Check response &quot;Content-Type&quot; header for similar match.</p> <h3>content_type_unlike</h3>
<pre>  $t = $t-&gt;content_type_unlike(qr/text/);
  $t = $t-&gt;content_type_unlike(qr/text/, 'different content type');
</pre>
<p>Opposite of &quot;content_type_like&quot;.</p> <h3>content_unlike</h3>
<pre>  $t = $t-&gt;content_unlike(qr/working!/);
  $t = $t-&gt;content_unlike(qr/working!/, 'different content');
</pre>
<p>Opposite of &quot;content_like&quot;.</p> <h3>delete_ok</h3>
<pre>  $t = $t-&gt;delete_ok('http://example.com/foo');
  $t = $t-&gt;delete_ok('/foo');
  $t = $t-&gt;delete_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  $t = $t-&gt;delete_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  $t = $t-&gt;delete_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform a &quot;DELETE&quot; request and check for transport errors, takes the same arguments as &quot;delete&quot; in Mojo::UserAgent, except for the callback.</p> <h3>element_count_is</h3>
<pre>  $t = $t-&gt;element_count_is('div.foo[x=y]', 5);
  $t = $t-&gt;element_count_is('html body div', 30, 'thirty elements');
</pre>
<p>Checks the number of HTML/XML elements matched by the CSS selector with &quot;find&quot; in Mojo::DOM.</p> <h3>element_exists</h3>
<pre>  $t = $t-&gt;element_exists('div.foo[x=y]');
  $t = $t-&gt;element_exists('html head title', 'has a title');
</pre>
<p>Checks for existence of the CSS selectors first matching HTML/XML element with &quot;at&quot; in Mojo::DOM.</p>

<pre>  # Check attribute values
  $t-&gt;get_ok('/login')
    -&gt;element_exists('label[for=email]')
    -&gt;element_exists('input[name=email][type=text][value*=&quot;example.com&quot;]')
    -&gt;element_exists('label[for=pass]')
    -&gt;element_exists('input[name=pass][type=password]')
    -&gt;element_exists('input[type=submit][value]');
</pre> <h3>element_exists_not</h3>
<pre>  $t = $t-&gt;element_exists_not('div.foo[x=y]');
  $t = $t-&gt;element_exists_not('html head title', 'has no title');
</pre>
<p>Opposite of &quot;element_exists&quot;.</p> <h3>finish_ok</h3>
<pre>  $t = $t-&gt;finish_ok;
  $t = $t-&gt;finish_ok(1000);
  $t = $t-&gt;finish_ok(1003 =&gt; 'Cannot accept data!');
</pre>
<p>Close WebSocket connection gracefully.</p> <h3>finished_ok</h3>
<pre>  $t = $t-&gt;finished_ok(1000);
</pre>
<p>Wait for WebSocket connection to be closed gracefully and check status.</p> <h3>get_ok</h3>
<pre>  $t = $t-&gt;get_ok('http://example.com/foo');
  $t = $t-&gt;get_ok('/foo');
  $t = $t-&gt;get_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  $t = $t-&gt;get_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  $t = $t-&gt;get_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform a &quot;GET&quot; request and check for transport errors, takes the same arguments as &quot;get&quot; in Mojo::UserAgent, except for the callback.</p>

<pre>  # Run tests against remote host
  $t-&gt;get_ok('https://docs.mojolicious.org')-&gt;status_is(200);
  # Use relative URL for request with Basic authentication
  $t-&gt;get_ok('//sri:secr3t@/secrets.json')
    -&gt;status_is(200)
    -&gt;json_is('/1/content', 'Mojo rocks!');
  # Run additional tests on the transaction
  $t-&gt;get_ok('/foo')-&gt;status_is(200);
  is $t-&gt;tx-&gt;res-&gt;dom-&gt;at('input')-&gt;val, 'whatever', 'right value';
</pre> <h3>get_sse_ok</h3>
<pre>  $t = $t-&gt;get_sse_ok('http://example.com/events');
  $t = $t-&gt;get_sse_ok('/events');
  $t = $t-&gt;get_sse_ok('/events' =&gt; {Accept =&gt; 'text/event-stream'} =&gt; 'Content!');
  $t = $t-&gt;get_sse_ok('/events' =&gt; {Accept =&gt; 'text/event-stream'} =&gt; form =&gt; {a =&gt; 'b'});
  $t = $t-&gt;get_sse_ok('/events' =&gt; {Accept =&gt; 'text/event-stream'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform a &quot;GET&quot; reequest to establish a Server-Sent Events (SSE) connection, takes the same arguments as &quot;get&quot; in Mojo::UserAgent, except for the callback. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>head_ok</h3>
<pre>  $t = $t-&gt;head_ok('http://example.com/foo');
  $t = $t-&gt;head_ok('/foo');
  $t = $t-&gt;head_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  $t = $t-&gt;head_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  $t = $t-&gt;head_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform a &quot;HEAD&quot; request and check for transport errors, takes the same arguments as &quot;head&quot; in Mojo::UserAgent, except for the callback.</p> <h3>header_exists</h3>
<pre>  $t = $t-&gt;header_exists('ETag');
  $t = $t-&gt;header_exists('ETag', 'header exists');
</pre>
<p>Check if response header exists.</p> <h3>header_exists_not</h3>
<pre>  $t = $t-&gt;header_exists_not('ETag');
  $t = $t-&gt;header_exists_not('ETag', 'header is missing');
</pre>
<p>Opposite of &quot;header_exists&quot;.</p> <h3>header_is</h3>
<pre>  $t = $t-&gt;header_is(ETag =&gt; '&quot;abc321&quot;');
  $t = $t-&gt;header_is(ETag =&gt; '&quot;abc321&quot;', 'right header');
</pre>
<p>Check response header for exact match.</p> <h3>header_isnt</h3>
<pre>  $t = $t-&gt;header_isnt(Etag =&gt; '&quot;abc321&quot;');
  $t = $t-&gt;header_isnt(ETag =&gt; '&quot;abc321&quot;', 'different header');
</pre>
<p>Opposite of &quot;header_is&quot;.</p> <h3>header_like</h3>
<pre>  $t = $t-&gt;header_like(ETag =&gt; qr/abc/);
  $t = $t-&gt;header_like(ETag =&gt; qr/abc/, 'right header');
</pre>
<p>Check response header for similar match.</p> <h3>header_unlike</h3>
<pre>  $t = $t-&gt;header_unlike(ETag =&gt; qr/abc/);
  $t = $t-&gt;header_unlike(ETag =&gt; qr/abc/, 'different header');
</pre>
<p>Opposite of &quot;header_like&quot;.</p> <h3>json_has</h3>
<pre>  $t = $t-&gt;json_has('/foo');
  $t = $t-&gt;json_has('/minibar', 'has a minibar');
</pre>
<p>Check if JSON response contains a value that can be identified using the given JSON Pointer with Mojo::JSON::Pointer.</p> <h3>json_hasnt</h3>
<pre>  $t = $t-&gt;json_hasnt('/foo');
  $t = $t-&gt;json_hasnt('/minibar', 'no minibar');
</pre>
<p>Opposite of &quot;json_has&quot;.</p> <h3>json_is</h3>
<pre>  $t = $t-&gt;json_is({foo =&gt; [1, 2, 3]});
  $t = $t-&gt;json_is('/foo' =&gt; [1, 2, 3]);
  $t = $t-&gt;json_is('/foo/1' =&gt; 2, 'right value');
</pre>
<p>Check the value extracted from JSON response using the given JSON Pointer with Mojo::JSON::Pointer, which defaults to the root value if it is omitted.</p>

<pre>  # Use an empty JSON Pointer to test the whole JSON response with a test description
  $t-&gt;json_is('' =&gt; {foo =&gt; [1, 2, 3]}, 'right object');
</pre> <h3>json_like</h3>
<pre>  $t = $t-&gt;json_like('/foo/1' =&gt; qr/^\d+$/);
  $t = $t-&gt;json_like('/foo/1' =&gt; qr/^\d+$/, 'right value');
</pre>
<p>Check the value extracted from JSON response using the given JSON Pointer with Mojo::JSON::Pointer for similar match.</p> <h3>json_message_has</h3>
<pre>  $t = $t-&gt;json_message_has('/foo');
  $t = $t-&gt;json_message_has('/minibar', 'has a minibar');
</pre>
<p>Check if JSON WebSocket message contains a value that can be identified using the given JSON Pointer with Mojo::JSON::Pointer.</p> <h3>json_message_hasnt</h3>
<pre>  $t = $t-&gt;json_message_hasnt('/foo');
  $t = $t-&gt;json_message_hasnt('/minibar', 'no minibar');
</pre>
<p>Opposite of &quot;json_message_has&quot;.</p> <h3>json_message_is</h3>
<pre>  $t = $t-&gt;json_message_is({foo =&gt; [1, 2, 3]});
  $t = $t-&gt;json_message_is('/foo' =&gt; [1, 2, 3]);
  $t = $t-&gt;json_message_is('/foo/1' =&gt; 2, 'right value');
</pre>
<p>Check the value extracted from JSON WebSocket message using the given JSON Pointer with Mojo::JSON::Pointer, which defaults to the root value if it is omitted.</p> <h3>json_message_like</h3>
<pre>  $t = $t-&gt;json_message_like('/foo/1' =&gt; qr/^\d+$/);
  $t = $t-&gt;json_message_like('/foo/1' =&gt; qr/^\d+$/, 'right value');
</pre>
<p>Check the value extracted from JSON WebSocket message using the given JSON Pointer with Mojo::JSON::Pointer for similar match.</p> <h3>json_message_unlike</h3>
<pre>  $t = $t-&gt;json_message_unlike('/foo/1' =&gt; qr/^\d+$/);
  $t = $t-&gt;json_message_unlike('/foo/1' =&gt; qr/^\d+$/, 'different value');
</pre>
<p>Opposite of &quot;json_message_like&quot;.</p> <h3>json_unlike</h3>
<pre>  $t = $t-&gt;json_unlike('/foo/1' =&gt; qr/^\d+$/);
  $t = $t-&gt;json_unlike('/foo/1' =&gt; qr/^\d+$/, 'different value');
</pre>
<p>Opposite of &quot;json_like&quot;.</p> <h3>message_is</h3>
<pre>  $t = $t-&gt;message_is({binary =&gt; $bytes});
  $t = $t-&gt;message_is({text   =&gt; $bytes});
  $t = $t-&gt;message_is('working!');
  $t = $t-&gt;message_is('working!', 'right message');
</pre>
<p>Check WebSocket message for exact match.</p> <h3>message_isnt</h3>
<pre>  $t = $t-&gt;message_isnt({binary =&gt; $bytes});
  $t = $t-&gt;message_isnt({text   =&gt; $bytes});
  $t = $t-&gt;message_isnt('working!');
  $t = $t-&gt;message_isnt('working!', 'different message');
</pre>
<p>Opposite of &quot;message_is&quot;.</p> <h3>message_like</h3>
<pre>  $t = $t-&gt;message_like({binary =&gt; qr/$bytes/});
  $t = $t-&gt;message_like({text   =&gt; qr/$bytes/});
  $t = $t-&gt;message_like(qr/working!/);
  $t = $t-&gt;message_like(qr/working!/, 'right message');
</pre>
<p>Check WebSocket message for similar match.</p> <h3>message_ok</h3>
<pre>  $t = $t-&gt;message_ok;
  $t = $t-&gt;message_ok('got a message');
</pre>
<p>Wait for next WebSocket message to arrive.</p>

<pre>  # Wait for message and perform multiple tests on it
  $t-&gt;websocket_ok('/time')
    -&gt;message_ok
    -&gt;message_like(qr/\d+/)
    -&gt;message_unlike(qr/\w+/)
    -&gt;finish_ok;
</pre> <h3>message_unlike</h3>
<pre>  $t = $t-&gt;message_unlike({binary =&gt; qr/$bytes/});
  $t = $t-&gt;message_unlike({text   =&gt; qr/$bytes/});
  $t = $t-&gt;message_unlike(qr/working!/);
  $t = $t-&gt;message_unlike(qr/working!/, 'different message');
</pre>
<p>Opposite of &quot;message_like&quot;.</p> <h3>new</h3>
<pre>  my $t = Test::Mojo-&gt;new;
  my $t = Test::Mojo-&gt;new('MyApp');
  my $t = Test::Mojo-&gt;new('MyApp', {foo =&gt; 'bar'});
  my $t = Test::Mojo-&gt;new(Mojo::File-&gt;new('/path/to/myapp.pl'));
  my $t = Test::Mojo-&gt;new(Mojo::File-&gt;new('/path/to/myapp.pl'), {foo =&gt; 'bar'});
  my $t = Test::Mojo-&gt;new(MyApp-&gt;new);
  my $t = Test::Mojo-&gt;new(MyApp-&gt;new, {foo =&gt; 'bar'});
</pre>
<p>Construct a new Test::Mojo object. In addition to a class name or Mojo::File object pointing to the application script, you can pass along a hash reference with configuration values that will be used to override the application configuration. The special configuration value &quot;config_override&quot; will be set in &quot;config&quot; in Mojolicious as well, which is used to disable configuration plugins like Mojolicious::Plugin::Config, Mojolicious::Plugin::JSONConfig and Mojolicious::Plugin::NotYAMLConfig for tests.</p>

<pre>  # Load application script relative to the &quot;t&quot; directory
  use Mojo::File qw(curfile);
  my $t = Test::Mojo-&gt;new(curfile-&gt;dirname-&gt;sibling('myapp.pl'));
</pre> <h3>options_ok</h3>
<pre>  $t = $t-&gt;options_ok('http://example.com/foo');
  $t = $t-&gt;options_ok('/foo');
  $t = $t-&gt;options_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  $t = $t-&gt;options_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  $t = $t-&gt;options_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform a &quot;OPTIONS&quot; request and check for transport errors, takes the same arguments as &quot;options&quot; in Mojo::UserAgent, except for the callback.</p> <h3>or</h3>
<pre>  $t = $t-&gt;or(sub {...});
</pre>
<p>Execute callback if the value of &quot;success&quot; is false.</p>

<pre>  # Diagnostics
  $t-&gt;get_ok('/bad')-&gt;or(sub { diag 'Must have been Glen!' })
    -&gt;status_is(200)-&gt;or(sub { diag $t-&gt;tx-&gt;res-&gt;dom-&gt;at('title')-&gt;text });
</pre> <h3>patch_ok</h3>
<pre>  $t = $t-&gt;patch_ok('http://example.com/foo');
  $t = $t-&gt;patch_ok('/foo');
  $t = $t-&gt;patch_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  $t = $t-&gt;patch_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  $t = $t-&gt;patch_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform a &quot;PATCH&quot; request and check for transport errors, takes the same arguments as &quot;patch&quot; in Mojo::UserAgent, except for the callback.</p> <h3>post_ok</h3>
<pre>  $t = $t-&gt;post_ok('http://example.com/foo');
  $t = $t-&gt;post_ok('/foo');
  $t = $t-&gt;post_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  $t = $t-&gt;post_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  $t = $t-&gt;post_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform a &quot;POST&quot; request and check for transport errors, takes the same arguments as &quot;post&quot; in Mojo::UserAgent, except for the callback.</p>

<pre>  # Test file upload
  my $upload = {foo =&gt; {content =&gt; 'bar', filename =&gt; 'baz.txt'}};
  $t-&gt;post_ok('/upload' =&gt; form =&gt; $upload)-&gt;status_is(200);
  # Test JSON API
  $t-&gt;post_ok('/hello.json' =&gt; json =&gt; {hello =&gt; 'world'})
    -&gt;status_is(200)
    -&gt;json_is({bye =&gt; 'world'});
</pre> <h3>post_sse_ok</h3>
<pre>  $t = $t-&gt;post_sse_ok('http://example.com/events');
  $t = $t-&gt;post_sse_ok('/events');
  $t = $t-&gt;post_sse_ok('/events' =&gt; {Accept =&gt; 'text/event-stream'} =&gt; 'Content!');
  $t = $t-&gt;post_sse_ok('/events' =&gt; {Accept =&gt; 'text/event-stream'} =&gt; form =&gt; {a =&gt; 'b'});
  $t = $t-&gt;post_sse_ok('/events' =&gt; {Accept =&gt; 'text/event-stream'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform a &quot;POST&quot; reequest to establish a Server-Sent Events (SSE) connection, takes the same arguments as &quot;post&quot; in Mojo::UserAgent, except for the callback. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>put_ok</h3>
<pre>  $t = $t-&gt;put_ok('http://example.com/foo');
  $t = $t-&gt;put_ok('/foo');
  $t = $t-&gt;put_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  $t = $t-&gt;put_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  $t = $t-&gt;put_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform a &quot;PUT&quot; request and check for transport errors, takes the same arguments as &quot;put&quot; in Mojo::UserAgent, except for the callback.</p> <h3>query_ok</h3>
<pre>  $t = $t-&gt;query_ok('http://example.com/foo');
  $t = $t-&gt;query_ok('/foo');
  $t = $t-&gt;query_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  $t = $t-&gt;query_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  $t = $t-&gt;query_ok('/foo' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform a &quot;QUERY&quot; request and check for transport errors, takes the same arguments as &quot;query&quot; in Mojo::UserAgent, except for the callback.</p> <h3>request_ok</h3>
<pre>  $t = $t-&gt;request_ok(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Perform request and check for transport errors.</p>

<pre>  # Request with custom method
  my $tx = $t-&gt;ua-&gt;build_tx(FOO =&gt; '/test.json' =&gt; json =&gt; {foo =&gt; 1});
  $t-&gt;request_ok($tx)-&gt;status_is(200)-&gt;json_is({success =&gt; 1});
  # Request with custom cookie
  my $tx = $t-&gt;ua-&gt;build_tx(GET =&gt; '/account');
  $tx-&gt;req-&gt;cookies({name =&gt; 'user', value =&gt; 'sri'});
  $t-&gt;request_ok($tx)-&gt;status_is(200)-&gt;text_is('head &gt; title' =&gt; 'Hello sri');
  # Custom WebSocket handshake
  my $tx = $t-&gt;ua-&gt;build_websocket_tx('/foo');
  $tx-&gt;req-&gt;headers-&gt;remove('User-Agent');
  $t-&gt;request_ok($tx)-&gt;message_ok-&gt;message_is('bar')-&gt;finish_ok;
</pre> <h3>reset_session</h3>
<pre>  $t = $t-&gt;reset_session;
</pre>
<p>Reset user agent session.</p> <h3>send_ok</h3>
<pre>  $t = $t-&gt;send_ok({binary =&gt; $bytes});
  $t = $t-&gt;send_ok({text   =&gt; $bytes});
  $t = $t-&gt;send_ok({json   =&gt; {test =&gt; [1, 2, 3]}});
  $t = $t-&gt;send_ok([$fin, $rsv1, $rsv2, $rsv3, $op, $payload]);
  $t = $t-&gt;send_ok($chars);
  $t = $t-&gt;send_ok($chars, 'sent successfully');
</pre>
<p>Send message or frame via WebSocket.</p>

<pre>  # Send JSON object as &quot;Text&quot; message
  $t-&gt;websocket_ok('/echo.json')
    -&gt;send_ok({json =&gt; {test =&gt; 'I ♥ Mojolicious!'}})
    -&gt;message_ok
    -&gt;json_message_is('/test' =&gt; 'I ♥ Mojolicious!')
    -&gt;finish_ok;
</pre> <h3>sse_finish_ok</h3>
<pre>  $t = $t-&gt;sse_finish_ok;
</pre>
<p>Close Server-Sent Events connection. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>sse_finished_ok</h3>
<pre>  $t = $t-&gt;sse_finished_ok;
</pre>
<p>Wait for Server-Sent Events connection to be closed. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>sse_ok</h3>
<pre>  $t = $t-&gt;sse_ok;
  $t = $t-&gt;sse_ok('got an event');
</pre>
<p>Wait for next Server-Sent Event to arrive. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>sse_id_is</h3>
<pre>  $t = $t-&gt;sse_id_is(123);
  $t = $t-&gt;sse_id_is(123, 'right id');
</pre>
<p>Check Server-Sent Event id for exact match. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>sse_id_isnt</h3>
<pre>  $t = $t-&gt;sse_id_isnt(123);
  $t = $t-&gt;sse_id_isnt(123, 'different id');
</pre>
<p>Opposite of &quot;sse_id_is&quot;. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>sse_text_is</h3>
<pre>  $t = $t-&gt;sse_text_is('working!');
  $t = $t-&gt;sse_text_is('working!', 'right text');
</pre>
<p>Check Server-Sent Event text for exact match. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>sse_text_isnt</h3>
<pre>  $t = $t-&gt;sse_text_isnt('working!');
  $t = $t-&gt;sse_text_isnt('working!', 'different text');
</pre>
<p>Opposite of &quot;sse_text_is&quot;. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>sse_text_like</h3>
<pre>  $t = $t-&gt;sse_text_like(qr/working/);
  $t = $t-&gt;sse_text_like(qr/working/, 'right text');
</pre>
<p>Check Server-Sent Event text for exact match. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>sse_text_unlike</h3>
<pre>  $t = $t-&gt;sse_text_unlike(qr/working/);
  $t = $t-&gt;sse_text_unlike(qr/working/, 'different text');
</pre>
<p>Opposite of &quot;sse_text_like&quot;. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>sse_type_is</h3>
<pre>  $t = $t-&gt;sse_type_is('message');
  $t = $t-&gt;sse_type_is('message', 'right type');
</pre>
<p>Check Server-Sent Event type for exact match. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>sse_type_isnt</h3>
<pre>  $t = $t-&gt;sse_type_isnt('message');
  $t = $t-&gt;sse_type_isnt('message', 'different type');
</pre>
<p>Opposite of &quot;sse_type_is&quot;. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>status_is</h3>
<pre>  $t = $t-&gt;status_is(200);
  $t = $t-&gt;status_is(200, 'right status');
</pre>
<p>Check response status for exact match.</p> <h3>status_isnt</h3>
<pre>  $t = $t-&gt;status_isnt(200);
  $t = $t-&gt;status_isnt(200, 'different status');
</pre>
<p>Opposite of &quot;status_is&quot;.</p> <h3>test</h3>
<pre>  $t = $t-&gt;test('is', 'first value', 'second value', 'right value');
</pre>
<p>Call Test::More functions through &quot;handler&quot;, used to implement Test::Mojo roles. The result will be stored in &quot;success&quot;.</p> <h3>text_is</h3>
<pre>  $t = $t-&gt;text_is('div.foo[x=y]' =&gt; 'Hello!');
  $t = $t-&gt;text_is('html head title' =&gt; 'Hello!', 'right title');
</pre>
<p>Checks text content of the CSS selectors first matching HTML/XML element for exact match with &quot;at&quot; in Mojo::DOM.</p> <h3>text_isnt</h3>
<pre>  $t = $t-&gt;text_isnt('div.foo[x=y]' =&gt; 'Hello!');
  $t = $t-&gt;text_isnt('html head title' =&gt; 'Hello!', 'different title');
</pre>
<p>Opposite of &quot;text_is&quot;.</p> <h3>text_like</h3>
<pre>  $t = $t-&gt;text_like('div.foo[x=y]' =&gt; qr/Hello/);
  $t = $t-&gt;text_like('html head title' =&gt; qr/Hello/, 'right title');
</pre>
<p>Checks text content of the CSS selectors first matching HTML/XML element for similar match with &quot;at&quot; in Mojo::DOM.</p> <h3>text_unlike</h3>
<pre>  $t = $t-&gt;text_unlike('div.foo[x=y]' =&gt; qr/Hello/);
  $t = $t-&gt;text_unlike('html head title' =&gt; qr/Hello/, 'different title');
</pre>
<p>Opposite of &quot;text_like&quot;.</p> <h3>websocket_ok</h3>
<pre>  $t = $t-&gt;websocket_ok('http://example.com/echo');
  $t = $t-&gt;websocket_ok('/echo');
  $t = $t-&gt;websocket_ok('/echo' =&gt; {DNT =&gt; 1} =&gt; ['v1.proto']);
</pre>
<p>Open a WebSocket connection with transparent handshake, takes the same arguments as &quot;websocket&quot; in Mojo::UserAgent, except for the callback.</p>

<pre>  # WebSocket with permessage-deflate compression
  $t-&gt;websocket_ok('/' =&gt; {'Sec-WebSocket-Extensions' =&gt; 'permessage-deflate'})
    -&gt;send_ok('y' x 50000)
    -&gt;message_ok
    -&gt;message_is('z' x 50000)
    -&gt;finish_ok;
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
