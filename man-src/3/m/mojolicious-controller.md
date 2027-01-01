---
title: "Mojolicious::Controller(3)"
name: "mojolicious-controller"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-controller/"
description: "Mojolicious::Controller – Controller base class"
---

<p>Mojolicious::Controller – Controller base class</p> <h2>SYNOPSIS</h2>
<pre><code>  # Controller
  package MyApp::Controller::Foo;
  use Mojo::Base 'Mojolicious::Controller', -signatures;
  # Action
  sub bar ($self) {
    my $name = $self-&gt;param('name');
    $self-&gt;res-&gt;headers-&gt;cache_control('max-age=1, no-cache');
    $self-&gt;render(json =&gt; {hello =&gt; $name});
  }</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Controller is the base class for your Mojolicious controllers. It is also the default controller class unless you set &quot;controller_class&quot; in Mojolicious.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Controller implements the following attributes.</p> <h3>app</h3>
<pre>  my $app = $c-&gt;app;
  $c      = $c-&gt;app(Mojolicious-&gt;new);
</pre>
<p>A reference back to the application that dispatched to this controller, usually a Mojolicious object. Note that this attribute is weakened.</p>

<pre>  # Use application logger
  $c-&gt;app-&gt;log-&gt;debug('Hello Mojo');
  # Generate path
  my $path = $c-&gt;app-&gt;home-&gt;child('templates', 'foo', 'bar.html.ep');
</pre> <h3>match</h3>
<pre>  my $m = $c-&gt;match;
  $c    = $c-&gt;match(Mojolicious::Routes::Match-&gt;new);
</pre>
<p>Router results for the current request, defaults to a Mojolicious::Routes::Match object.</p>

<pre>  # Introspect
  my $name   = $c-&gt;match-&gt;endpoint-&gt;name;
  my $foo    = $c-&gt;match-&gt;endpoint-&gt;pattern-&gt;defaults-&gt;{foo};
  my $action = $c-&gt;match-&gt;stack-&gt;[-1]{action};
</pre> <h3>tx</h3>
<pre>  my $tx = $c-&gt;tx;
  $c     = $c-&gt;tx(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>The transaction that is currently being processed, usually a Mojo::Transaction::HTTP or Mojo::Transaction::WebSocket object. Note that this attribute is weakened. So the object needs to be referenced elsewhere as well when you're performing non-blocking operations and the underlying connection might get closed early.</p>

<pre>  # Check peer information
  my $address = $c-&gt;tx-&gt;remote_address;
  my $port    = $c-&gt;tx-&gt;remote_port;
  # Increase size limit for WebSocket messages to 16MiB
  $c-&gt;tx-&gt;max_websocket_size(16777216) if $c-&gt;tx-&gt;is_websocket;
  # Perform non-blocking operation without knowing the connection status
  my $tx = $c-&gt;tx;
  Mojo::IOLoop-&gt;timer(2 =&gt; sub {
    $c-&gt;app-&gt;log-&gt;debug($tx-&gt;is_finished ? 'Finished' : 'In progress');
  });
</pre> <h2>METHODS</h2>
<p>Mojolicious::Controller inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>continue</h3>
<pre>  $c-&gt;continue;
</pre>
<p>Continue dispatch chain from an intermediate destination with &quot;continue&quot; in Mojolicious::Routes.</p> <h3>cookie</h3>
<pre>  my $value = $c-&gt;cookie('foo');
  $c        = $c-&gt;cookie(foo =&gt; 'bar');
  $c        = $c-&gt;cookie(foo =&gt; 'bar', {path =&gt; '/'});
</pre>
<p>Access request cookie values and create new response cookies. If there are multiple values sharing the same name, and you want to access more than just the last one, you can use &quot;every_cookie&quot;.</p>

<pre>  # Create response cookie with domain and expiration date
  $c-&gt;cookie(user =&gt; 'sri', {domain =&gt; 'example.com', expires =&gt; time + 60});
  # Create secure response cookie
  $c-&gt;cookie(secret =&gt; 'I &lt;3 Mojolicious', {secure =&gt; 1, httponly =&gt; 1});
</pre> <h3>encrypted_cookie</h3>
<pre>  my $value = $c-&gt;encrypted_cookie('foo');
  $c        = $c-&gt;encrypted_cookie(foo =&gt; 'bar');
  $c        = $c-&gt;encrypted_cookie(foo =&gt; 'bar', {path =&gt; '/'});
</pre>
<p>Access encrypted request cookie values and create new encrypted response cookies. If there are multiple values sharing the same name, and you want to access more than just the last one, you can use &quot;every_encrypted_cookie&quot;. Cookies are encrypted with ChaCha20-Poly1305, to prevent tampering, and the ones failing decryption will be automatically discarded.</p> <h3>every_cookie</h3>
<pre>  my $values = $c-&gt;every_cookie('foo');
</pre>
<p>Similar to &quot;cookie&quot;, but returns all request cookie values sharing the same name as an array reference.</p>

<pre>  $ Get first cookie value
  my $first = $c-&gt;every_cookie('foo')-&gt;[0];
</pre> <h3>every_encrypted_cookie</h3>
<pre>  my $values = $c-&gt;every_encrypted_cookie('foo');
</pre>
<p>Similar to &quot;encrypted_cookie&quot;, but returns all encrypted request cookie values sharing the same name as an array reference.</p>

<pre>  # Get first encrypted cookie value
  my $first = $c-&gt;every_encrypted_cookie('foo')-&gt;[0];
</pre> <h3>every_param</h3>
<pre>  my $values = $c-&gt;every_param('foo');
</pre>
<p>Similar to &quot;param&quot;, but returns all values sharing the same name as an array reference.</p>

<pre>  # Get first value
  my $first = $c-&gt;every_param('foo')-&gt;[0];
</pre> <h3>every_signed_cookie</h3>
<pre>  my $values = $c-&gt;every_signed_cookie('foo');
</pre>
<p>Similar to &quot;signed_cookie&quot;, but returns all signed request cookie values sharing the same name as an array reference.</p>

<pre>  # Get first signed cookie value
  my $first = $c-&gt;every_signed_cookie('foo')-&gt;[0];
</pre> <h3>finish</h3>
<pre>  $c = $c-&gt;finish;
  $c = $c-&gt;finish(1000);
  $c = $c-&gt;finish(1003 =&gt; 'Cannot accept data!');
  $c = $c-&gt;finish('Bye!');
</pre>
<p>Close WebSocket connection or long poll stream gracefully. This method will automatically respond to WebSocket handshake requests with a 101 response status, to establish the WebSocket connection.</p> <h3>helpers</h3>
<pre>  my $helpers = $c-&gt;helpers;
</pre>
<p>Return a proxy object containing the current controller object and on which helpers provided by &quot;app&quot; can be called. This includes all helpers from Mojolicious::Plugin::DefaultHelpers and Mojolicious::Plugin::TagHelpers.</p>

<pre>  # Make sure to use the &quot;title&quot; helper and not the controller method
  $c-&gt;helpers-&gt;title('Welcome!');
  # Use a nested helper instead of the &quot;reply&quot; controller method
  $c-&gt;helpers-&gt;reply-&gt;not_found;
</pre> <h3>on</h3>
<pre>  my $cb = $c-&gt;on(finish =&gt; sub {...});
</pre>
<p>Subscribe to events of &quot;tx&quot;, which is usually a Mojo::Transaction::HTTP or Mojo::Transaction::WebSocket object. This method will automatically respond to WebSocket handshake requests with a 101 response status, to establish the WebSocket connection.</p>

<pre>  # Do something after the transaction has been finished
  $c-&gt;on(finish =&gt; sub ($c) {
    $c-&gt;app-&gt;log-&gt;debug('All data has been sent');
  });
  # Receive WebSocket message
  $c-&gt;on(message =&gt; sub ($c, $msg) {
    $c-&gt;app-&gt;log-&gt;debug(&quot;Message: $msg&quot;);
  });
  # Receive JSON object via WebSocket message
  $c-&gt;on(json =&gt; sub ($c, $hash) {
    $c-&gt;app-&gt;log-&gt;debug(&quot;Test: $hash-&gt;{test}&quot;);
  });
  # Receive WebSocket &quot;Binary&quot; message
  $c-&gt;on(binary =&gt; sub ($c, $bytes) {
    my $len = length $bytes;
    $c-&gt;app-&gt;log-&gt;debug(&quot;Received $len bytes&quot;);
  });
</pre> <h3>param</h3>
<pre>  my $value = $c-&gt;param('foo');
  $c        = $c-&gt;param(foo =&gt; 'ba;r');
  $c        = $c-&gt;param(foo =&gt; 'ba;r', 'baz');
  $c        = $c-&gt;param(foo =&gt; ['ba;r', 'baz']);
</pre>
<p>Access route placeholder values that are not reserved stash values, file uploads as well as &quot;GET&quot; and &quot;POST&quot; parameters extracted from the query string and &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; message body, in that order. If there are multiple values sharing the same name, and you want to access more than just the last one, you can use &quot;every_param&quot;. Parts of the request body need to be loaded into memory to parse &quot;POST&quot; parameters, so you have to make sure it is not excessively large. There's a 16MiB limit for requests by default.</p>

<pre>  # Get first value
  my $first = $c-&gt;every_param('foo')-&gt;[0];
</pre>
<p>For more control you can also access request information directly.</p>

<pre>  # Only GET parameters
  my $foo = $c-&gt;req-&gt;query_params-&gt;param('foo');
  # Only POST parameters
  my $foo = $c-&gt;req-&gt;body_params-&gt;param('foo');
  # Only GET and POST parameters
  my $foo = $c-&gt;req-&gt;param('foo');
  # Only file uploads
  my $foo = $c-&gt;req-&gt;upload('foo');
</pre> <h3>render</h3>
<pre>  my $bool = $c-&gt;render;
  my $bool = $c-&gt;render(foo =&gt; 'bar', baz =&gt; 23);
  my $bool = $c-&gt;render(template =&gt; 'foo/index');
  my $bool = $c-&gt;render(template =&gt; 'index', format =&gt; 'html');
  my $bool = $c-&gt;render(data =&gt; $bytes);
  my $bool = $c-&gt;render(text =&gt; 'Hello!');
  my $bool = $c-&gt;render(json =&gt; {foo =&gt; 'bar'});
  my $bool = $c-&gt;render(handler =&gt; 'something');
  my $bool = $c-&gt;render('foo/index');
</pre>
<p>Render content with &quot;renderer&quot; in Mojolicious and emit hooks &quot;before_render&quot; in Mojolicious as well as &quot;after_render&quot; in Mojolicious, or dies if no response could be generated. All additional key/value pairs get merged into the &quot;stash&quot;.</p>

<pre>  # Render characters
  $c-&gt;render(text =&gt; 'I ♥ Mojolicious!');
  # Render characters (alternative)
  $c-&gt;stash(text =&gt; 'I ♥ Mojolicious!')-&gt;render;
  # Render binary data
  use Mojo::JSON qw(encode_json);
  $c-&gt;render(data =&gt; encode_json({test =&gt; 'I ♥ Mojolicious!'}));
  # Render JSON
  $c-&gt;render(json =&gt; {test =&gt; 'I ♥ Mojolicious!'});
  # Render inline template
  $c-&gt;render(inline =&gt; '&lt;%= 1 + 1 %&gt;');
  # Render template &quot;foo/bar.html.ep&quot;
  $c-&gt;render(template =&gt; 'foo/bar', format =&gt; 'html', handler =&gt; 'ep');
  # Render template &quot;test.*.*&quot; with arbitrary values &quot;foo&quot; and &quot;bar&quot;
  $c-&gt;render(template =&gt; 'test', foo =&gt; 'test', bar =&gt; 23);
  # Render template &quot;test.xml.*&quot;
  $c-&gt;render(template =&gt; 'test', format =&gt; 'xml');
  # Render template &quot;test.xml.*&quot; (alternative)
  $c-&gt;render('test', format =&gt; 'xml');
</pre> <h3>render_later</h3>
<pre>  $c = $c-&gt;render_later;
</pre>
<p>Disable automatic rendering to delay response generation, only necessary if automatic rendering would result in a response.</p>

<pre>  # Delayed rendering
  $c-&gt;render_later;
  Mojo::IOLoop-&gt;timer(2 =&gt; sub { $c-&gt;render(text =&gt; 'Delayed by 2 seconds!') });
</pre> <h3>render_maybe</h3>
<pre>  my $bool = $c-&gt;render_maybe;
  my $bool = $c-&gt;render_maybe(foo =&gt; 'bar', baz =&gt; 23);
  my $bool = $c-&gt;render_maybe('foo/index', format =&gt; 'html');
</pre>
<p>Try to render content, but do not call &quot;reply-&gt;not_found&quot; in Mojolicious::Plugin::DefaultHelpers if no response could be generated, all arguments get localized automatically and are only available during this render operation, takes the same arguments as &quot;render&quot;.</p>

<pre>  # Render template &quot;index_local&quot; only if it exists
  $c-&gt;render_maybe('index_local') or $c-&gt;render('index');
</pre> <h3>render_to_string</h3>
<pre>  my $output = $c-&gt;render_to_string('foo/index', format =&gt; 'pdf');
</pre>
<p>Try to render content and return it wrapped in a Mojo::ByteStream object or return &quot;undef&quot;, all arguments get localized automatically and are only available during this render operation, takes the same arguments as &quot;render&quot;.</p>

<pre>  # Render inline template
  my $two = $c-&gt;render_to_string(inline =&gt; '&lt;%= 1 + 1 %&gt;');
</pre> <h3>rendered</h3>
<pre>  $c = $c-&gt;rendered;
  $c = $c-&gt;rendered(302);
</pre>
<p>Finalize response and emit hook &quot;after_dispatch&quot; in Mojolicious, defaults to using a 200 response code.</p>

<pre>  # Custom response
  $c-&gt;res-&gt;headers-&gt;content_type('text/plain');
  $c-&gt;res-&gt;body('Hello World!');
  $c-&gt;rendered(200);
</pre> <h3>req</h3>
<pre>  my $req = $c-&gt;req;
</pre>
<p>Get Mojo::Message::Request object from &quot;tx&quot;.</p>

<pre>  # Longer version
  my $req = $c-&gt;tx-&gt;req;
  # Extract request information
  my $id     = $c-&gt;req-&gt;request_id;
  my $method = $c-&gt;req-&gt;method;
  my $url    = $c-&gt;req-&gt;url-&gt;to_abs;
  my $info   = $c-&gt;req-&gt;url-&gt;to_abs-&gt;userinfo;
  my $host   = $c-&gt;req-&gt;url-&gt;to_abs-&gt;host;
  my $agent  = $c-&gt;req-&gt;headers-&gt;user_agent;
  my $custom = $c-&gt;req-&gt;headers-&gt;header('Custom-Header');
  my $bytes  = $c-&gt;req-&gt;body;
  my $str    = $c-&gt;req-&gt;text;
  my $hash   = $c-&gt;req-&gt;params-&gt;to_hash;
  my $all    = $c-&gt;req-&gt;uploads;
  my $value  = $c-&gt;req-&gt;json;
  my $foo    = $c-&gt;req-&gt;json('/23/foo');
  my $dom    = $c-&gt;req-&gt;dom;
  my $bar    = $c-&gt;req-&gt;dom('div.bar')-&gt;first-&gt;text;
</pre> <h3>res</h3>
<pre>  my $res = $c-&gt;res;
</pre>
<p>Get Mojo::Message::Response object from &quot;tx&quot;.</p>

<pre>  # Longer version
  my $res = $c-&gt;tx-&gt;res;
  # Force file download by setting a response header
  $c-&gt;res-&gt;headers-&gt;content_disposition('attachment; filename=foo.png;');
  # Use a custom response header
  $c-&gt;res-&gt;headers-&gt;header('Custom-Header' =&gt; 'whatever');
  # Make sure response is cached correctly
  $c-&gt;res-&gt;headers-&gt;cache_control('public, max-age=300');
  $c-&gt;res-&gt;headers-&gt;append(Vary =&gt; 'Accept-Encoding');
</pre> <h3>send</h3>
<pre>  $c = $c-&gt;send({binary =&gt; $bytes});
  $c = $c-&gt;send({text   =&gt; $bytes});
  $c = $c-&gt;send({json   =&gt; {test =&gt; [1, 2, 3]}});
  $c = $c-&gt;send([$fin, $rsv1, $rsv2, $rsv3, $op, $payload]);
  $c = $c-&gt;send($chars);
  $c = $c-&gt;send($chars =&gt; sub ($c) {...});
</pre>
<p>Send message or frame non-blocking via WebSocket, the optional drain callback will be executed once all data has been written. This method will automatically respond to WebSocket handshake requests with a 101 response status, to establish the WebSocket connection.</p>

<pre>  # Send &quot;Text&quot; message
  $c-&gt;send('I ♥ Mojolicious!');
  # Send JSON object as &quot;Text&quot; message
  $c-&gt;send({json =&gt; {test =&gt; 'I ♥ Mojolicious!'}});
  # Send JSON object as &quot;Binary&quot; message
  use Mojo::JSON qw(encode_json);
  $c-&gt;send({binary =&gt; encode_json({test =&gt; 'I ♥ Mojolicious!'})});
  # Send &quot;Ping&quot; frame
  use Mojo::WebSocket qw(WS_PING);
  $c-&gt;send([1, 0, 0, 0, WS_PING, 'Hello World!']);
  # Make sure the first message has been written before continuing
  $c-&gt;send('First message!' =&gt; sub ($c) { $c-&gt;send('Second message!') });
</pre>
<p>For mostly idle WebSockets you might also want to increase the inactivity timeout with &quot;inactivity_timeout&quot; in Mojolicious::Plugin::DefaultHelpers, which usually defaults to 30 seconds.</p>

<pre>  # Increase inactivity timeout for connection to 300 seconds
  $c-&gt;inactivity_timeout(300);
</pre> <h3>session</h3>
<pre>  my $session = $c-&gt;session;
  my $foo     = $c-&gt;session('foo');
  $c          = $c-&gt;session({foo =&gt; 'bar'});
  $c          = $c-&gt;session(foo =&gt; 'bar');
</pre>
<p>Persistent data storage for the next few requests, all session data gets serialized with Mojo::JSON and stored Base64 encoded in HMAC-SHA256 signed cookies, to prevent tampering. Note that cookies usually have a 4096 byte (4KiB) limit, depending on browser.</p>

<pre>  # Manipulate session
  $c-&gt;session-&gt;{foo} = 'bar';
  my $foo = $c-&gt;session-&gt;{foo};
  delete $c-&gt;session-&gt;{foo};
  # Expiration date in seconds from now (persists between requests)
  $c-&gt;session(expiration =&gt; 604800);
  # Expiration date as absolute epoch time (only valid for one request)
  $c-&gt;session(expires =&gt; time + 604800);
  # Delete whole session by setting an expiration date in the past
  $c-&gt;session(expires =&gt; 1);
</pre> <h3>signed_cookie</h3>
<pre>  my $value = $c-&gt;signed_cookie('foo');
  $c        = $c-&gt;signed_cookie(foo =&gt; 'bar');
  $c        = $c-&gt;signed_cookie(foo =&gt; 'bar', {path =&gt; '/'});
</pre>
<p>Access signed request cookie values and create new signed response cookies. If there are multiple values sharing the same name, and you want to access more than just the last one, you can use &quot;every_signed_cookie&quot;. Cookies are cryptographically signed with HMAC-SHA256, to prevent tampering, and the ones failing signature verification will be automatically discarded.</p> <h3>stash</h3>
<pre>  my $hash = $c-&gt;stash;
  my $foo  = $c-&gt;stash('foo');
  $c       = $c-&gt;stash({foo =&gt; 'bar', baz =&gt; 23});
  $c       = $c-&gt;stash(foo =&gt; 'bar', baz =&gt; 23);
</pre>
<p>Non-persistent data storage and exchange for the current request, application wide default values can be set with &quot;defaults&quot; in Mojolicious. Some stash values have a special meaning and are reserved, the full list is currently &quot;action&quot;, &quot;app&quot;, &quot;cb&quot;, &quot;controller&quot;, &quot;data&quot;, &quot;extends&quot;, &quot;format&quot;, &quot;handler&quot;, &quot;inline&quot;, &quot;json&quot;, &quot;layout&quot;, &quot;namespace&quot;, &quot;path&quot;, &quot;status&quot;, &quot;template&quot;, &quot;text&quot; and &quot;variant&quot;. Note that all stash values with a &quot;mojo.*&quot; prefix are reserved for internal use.</p>

<pre>  # Remove value
  my $foo = delete $c-&gt;stash-&gt;{foo};
  # Assign multiple values at once
  $c-&gt;stash(foo =&gt; 'test', bar =&gt; 23);
</pre> <h3>url_for</h3>
<pre>  my $url = $c-&gt;url_for;
  my $url = $c-&gt;url_for(name =&gt; 'sebastian');
  my $url = $c-&gt;url_for({name =&gt; 'sebastian'});
  my $url = $c-&gt;url_for('test', name =&gt; 'sebastian');
  my $url = $c-&gt;url_for('test', {name =&gt; 'sebastian'});
  my $url = $c-&gt;url_for('/index.html');
  my $url = $c-&gt;url_for('//example.com/index.html');
  my $url = $c-&gt;url_for('http://example.com/index.html');
  my $url = $c-&gt;url_for('mailto:sri@example.com');
  my $url = $c-&gt;url_for('#whatever');
</pre>
<p>Generate a portable Mojo::URL object with base for a path, URL or route.</p>

<pre>  # Rebuild URL for the current route
  $c-&gt;url_for;
  # Rebuild URL for the current route, but replace the &quot;name&quot; placeholder value
  $c-&gt;url_for(name =&gt; 'sebastian');
  # Absolute URL for the current route
  $c-&gt;url_for-&gt;to_abs;
  # Build URL for route &quot;test&quot; with two placeholder values
  $c-&gt;url_for('test', name =&gt; 'sebastian', foo =&gt; 'bar');
  # &quot;http://127.0.0.1:3000/index.html&quot; if application was started with Morbo
  $c-&gt;url_for('/index.html')-&gt;to_abs;
  # &quot;https://127.0.0.1:443/index.html&quot; if application was started with Morbo
  $c-&gt;url_for('/index.html')-&gt;to_abs-&gt;scheme('https')-&gt;port(443);
  # &quot;/index.html?foo=bar&quot; if application is deployed under &quot;/&quot;
  $c-&gt;url_for('/index.html')-&gt;query(foo =&gt; 'bar');
  # &quot;/myapp/index.html?foo=bar&quot; if application is deployed under &quot;/myapp&quot;
  $c-&gt;url_for('/index.html')-&gt;query(foo =&gt; 'bar');
</pre>
<p>You can also use the helper &quot;url_with&quot; in Mojolicious::Plugin::DefaultHelpers to inherit query parameters from the current request.</p>

<pre>  # &quot;/list?q=mojo&amp;page=2&quot; if current request was for &quot;/list?q=mojo&amp;page=1&quot;
  $c-&gt;url_with-&gt;query({page =&gt; 2});
</pre> <h3>url_for_asset</h3>
<pre>  my $url = $c-&gt;url_for_asset('/app.js');
</pre>
<p>Generate a portable Mojo::URL object with base for a static asset.</p> <h3>url_for_file</h3>
<pre>  my $url = $c-&gt;url_for_file('/index.html');
</pre>
<p>Generate a portable Mojo::URL object with base for a static file.</p> <h3>write</h3>
<pre>  $c = $c-&gt;write;
  $c = $c-&gt;write('');
  $c = $c-&gt;write($bytes);
  $c = $c-&gt;write($bytes =&gt; sub ($c) {...});
</pre>
<p>Write dynamic content non-blocking, the optional drain callback will be executed once all data has been written. Calling this method without a chunk of data will finalize the response headers and allow for dynamic content to be written later.</p>

<pre>  # Keep connection alive (with Content-Length header)
  $c-&gt;res-&gt;headers-&gt;content_length(6);
  $c-&gt;write('Hel' =&gt; sub ($c) { $c-&gt;write('lo!') });
  # Close connection when finished (without Content-Length header)
  $c-&gt;write('Hel' =&gt; sub ($c) {
    $c-&gt;write('lo!' =&gt; sub ($c) { $c-&gt;finish });
  });
</pre>
<p>You can call &quot;finish&quot; or write an empty chunk of data at any time to end the stream.</p>

<pre>  HTTP/1.1 200 OK
  Date: Sat, 13 Sep 2014 16:48:29 GMT
  Content-Length: 6
  Server: Mojolicious (Perl)
  Hello!
  HTTP/1.1 200 OK
  Connection: close
  Date: Sat, 13 Sep 2014 16:48:29 GMT
  Server: Mojolicious (Perl)
  Hello!
</pre>
<p>For Comet (long polling) you might also want to increase the inactivity timeout with &quot;inactivity_timeout&quot; in Mojolicious::Plugin::DefaultHelpers, which usually defaults to 30 seconds.</p>

<pre>  # Increase inactivity timeout for connection to 300 seconds
  $c-&gt;inactivity_timeout(300);
</pre> <h3>write_chunk</h3>
<pre>  $c = $c-&gt;write_chunk;
  $c = $c-&gt;write_chunk('');
  $c = $c-&gt;write_chunk($bytes);
  $c = $c-&gt;write_chunk($bytes =&gt; sub ($c) {...});
</pre>
<p>Write dynamic content non-blocking with chunked transfer encoding, the optional drain callback will be executed once all data has been written. Calling this method without a chunk of data will finalize the response headers and allow for dynamic content to be written later.</p>

<pre>  # Make sure previous chunk has been written before continuing
  $c-&gt;write_chunk('H' =&gt; sub ($c) {
    $c-&gt;write_chunk('ell' =&gt; sub ($c) { $c-&gt;finish('o!') });
  });
</pre>
<p>You can call &quot;finish&quot; or write an empty chunk of data at any time to end the stream.</p>

<pre>  HTTP/1.1 200 OK
  Date: Sat, 13 Sep 2014 16:48:29 GMT
  Transfer-Encoding: chunked
  Server: Mojolicious (Perl)
  1
  H
  3
  ell
  2
  o!
  0
</pre> <h3>write_sse</h3>
<pre>  $c = $c-&gt;write_sse;
  $c = $c-&gt;write_sse($event);
  $c = $c-&gt;write_sse($event =&gt; sub ($c) {...});
</pre>
<p>Write Server-Sent Event (SSE) non-blocking, the optional drain callback will be executed once all data has been written. Calling this method without an event will finalize the response headers and allow for events to be written later. Note that this method is <b>EXPERIMENTAL</b> and might change without warning!</p>

<pre>  # Send event with default &quot;message&quot; type
  $c-&gt;write_sse({text =&gt; 'Hello World!'});
  # You can send comments in regular intervals to keep the connection alive
  $c-&gt;write_sse({comment =&gt; 'Keep connection alive!'});
  # Make sure previous event has been written before continuing (id and type are optional)
  $c-&gt;write_sse({id =&gt; 23, type =&gt; 'greeting', text =&gt; 'Hello World!'} =&gt; sub ($c) {
    $c-&gt;write_sse({id =&gt; 24, type =&gt; 'farewell', text =&gt; 'Goodbye World!'} =&gt; sub ($c) { $c-&gt;finish });
  });
</pre> <h2>HELPERS</h2>
<p>In addition to the &quot;ATTRIBUTES&quot; and &quot;METHODS&quot; above you can also call helpers provided by &quot;app&quot; on Mojolicious::Controller objects. This includes all helpers from Mojolicious::Plugin::DefaultHelpers and Mojolicious::Plugin::TagHelpers.</p>

<pre>  # Call helpers
  $c-&gt;layout('green');
  $c-&gt;title('Welcome!');
  # Longer version
  $c-&gt;helpers-&gt;layout('green');
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
