---
title: "Mojo::UserAgent(3)"
name: "mojo-useragent"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-useragent/"
description: "Mojo::UserAgent – Non-blocking I/O HTTP and WebSocket user agent"
---

<p>Mojo::UserAgent – Non-blocking I/O HTTP and WebSocket user agent</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::UserAgent;
  # Fine grained response handling (dies on connection errors)
  my $ua  = Mojo::UserAgent-&gt;new;
  my $res = $ua-&gt;get('docs.mojolicious.org')-&gt;result;
  if    ($res-&gt;is_success)  { say $res-&gt;body }
  elsif ($res-&gt;is_error)    { say $res-&gt;message }
  elsif ($res-&gt;code == 301) { say $res-&gt;headers-&gt;location }
  else                      { say 'Whatever...' }
  # Say hello to the Unicode snowman and include an Accept header
  say $ua-&gt;get('www.☃.net?hello=there' =&gt; {Accept =&gt; '*/*'})-&gt;result-&gt;body;
  # Extract data from HTML and XML resources with CSS selectors
  say $ua-&gt;get('www.perl.org')-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
  # Scrape the latest headlines from a news site
  say $ua-&gt;get('blogs.perl.org')-&gt;result-&gt;dom-&gt;find('h2 &gt; a')-&gt;map('text')-&gt;join("\n");
  # IPv6 PUT request with Content-Type header and content
  my $tx = $ua-&gt;put('[::1]:3000' =&gt; {'Content-Type' =&gt; 'text/plain'} =&gt; 'Hi!');
  # Quick JSON API request with Basic authentication
  my $url = Mojo::URL-&gt;new('https://example.com/test.json')-&gt;userinfo('sri:☃');
  my $value = $ua-&gt;get($url)-&gt;result-&gt;json;
  # JSON POST (application/json) with TLS certificate authentication
  my $tx = $ua-&gt;cert('tls.crt')-&gt;key('tls.key')-&gt;post('https://example.com' =&gt; json =&gt; {top =&gt; 'secret'});
  # Form POST (application/x-www-form-urlencoded)
  my $tx = $ua-&gt;post('https://metacpan.org/search' =&gt; form =&gt; {q =&gt; 'mojo'});
  # Search DuckDuckGo anonymously through Tor
  $ua-&gt;proxy-&gt;http('socks://127.0.0.1:9050');
  say $ua-&gt;get('api.3g2upl4pq6kufc4m.onion/?q=mojolicious&amp;format=json')-&gt;result-&gt;json('/Abstract');
  # GET request via UNIX domain socket "/tmp/myapp.sock" (percent encoded slash)
  say $ua-&gt;get('http+unix://%2Ftmp%2Fmyapp.sock/test')-&gt;result-&gt;body;
  # Follow redirects to download Mojolicious from GitHub
  $ua-&gt;max_redirects(5)
    -&gt;get('https://www.github.com/mojolicious/mojo/tarball/main')
    -&gt;result-&gt;save_to('/home/sri/mojo.tar.gz');
  # Non-blocking request
  $ua-&gt;get('mojolicious.org' =&gt; sub ($ua, $tx) { say $tx-&gt;result-&gt;dom-&gt;at('title')-&gt;text });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
  # Concurrent non-blocking requests (synchronized with promises)
  my $mojo_promise = $ua-&gt;get_p('mojolicious.org');
  my $cpan_promise = $ua-&gt;get_p('cpan.org');
  Mojo::Promise-&gt;all($mojo_promise, $cpan_promise)-&gt;then(sub ($mojo, $cpan) {
    say $mojo-&gt;[0]-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
    say $cpan-&gt;[0]-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
  })-&gt;wait;
  # WebSocket connection sending and receiving JSON via UNIX domain socket
  $ua-&gt;websocket('ws+unix://%2Ftmp%2Fmyapp.sock/echo.json' =&gt; sub ($ua, $tx) {
    say 'WebSocket handshake failed!' and return unless $tx-&gt;is_websocket;
    $tx-&gt;on(json =&gt; sub ($tx, $hash) {
      say "WebSocket message via JSON: $hash-&gt;{msg}";
      $tx-&gt;finish;
    });
    $tx-&gt;send({json =&gt; {msg =&gt; 'Hello World!'}});
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::UserAgent is a full featured non-blocking I/O HTTP and WebSocket user agent, with IPv6, TLS, SNI, IDNA, HTTP/SOCKS5 proxy, UNIX domain socket, Comet (long polling), Promises/A+, keep-alive, connection pooling, timeout, cookie, multipart, gzip compression and multiple event loop support.</p>
<p>All connections will be reset automatically if a new process has been forked, this allows multiple processes to share the same Mojo::UserAgent object safely.</p>
<p>For better scalability (epoll, kqueue) and to provide non-blocking name resolution, SOCKS5 as well as TLS support, the optional modules EV (4.32+), Net::DNS::Native (0.15+), IO::Socket::Socks (0.64+) and IO::Socket::SSL (2.009+) will be used automatically if possible. Individual features can also be disabled with the &quot;MOJO_NO_NNR&quot;, &quot;MOJO_NO_SOCKS&quot; and &quot;MOJO_NO_TLS&quot; environment variables.</p>
<p>See &quot;USER AGENT&quot; in Mojolicious::Guides::Cookbook for more.</p> <h2>EVENTS</h2>
<p>Mojo::UserAgent inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>prepare</h3>
<pre>  $ua-&gt;on(prepare =&gt; sub ($ua, $tx) {...});
</pre>
<p>Emitted whenever a new transaction is being prepared, before relative URLs are rewritten and cookies added. This includes automatically prepared proxy &quot;CONNECT&quot; requests and followed redirects.</p>

<pre>  $ua-&gt;on(prepare =&gt; sub ($ua, $tx) {
    $tx-&gt;req-&gt;url(Mojo::URL-&gt;new('/mock-mojolicious')) if $tx-&gt;req-&gt;url-&gt;host eq 'mojolicious.org';
  });
</pre> <h3>start</h3>
<pre>  $ua-&gt;on(start =&gt; sub ($ua, $tx) {...});
</pre>
<p>Emitted whenever a new transaction is about to start. This includes automatically prepared proxy &quot;CONNECT&quot; requests and followed redirects.</p>

<pre>  $ua-&gt;on(start =&gt; sub ($ua, $tx) {
    $tx-&gt;req-&gt;headers-&gt;header('X-Bender' =&gt; 'Bite my shiny metal ass!');
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::UserAgent implements the following attributes.</p> <h3>ca</h3>
<pre>  my $ca = $ua-&gt;ca;
  $ua    = $ua-&gt;ca('/etc/tls/ca.crt');
</pre>
<p>Path to TLS certificate authority file used to verify the peer certificate, defaults to the value of the &quot;MOJO_CA_FILE&quot; environment variable.</p>

<pre>  # Show certificate authorities for debugging
  IO::Socket::SSL::set_defaults(SSL_verify_callback =&gt; sub { say &quot;Authority: $_[2]&quot; and return $_[0] });
</pre> <h3>cert</h3>
<pre>  my $cert = $ua-&gt;cert;
  $ua      = $ua-&gt;cert('/etc/tls/client.crt');
</pre>
<p>Path to TLS certificate file, defaults to the value of the &quot;MOJO_CERT_FILE&quot; environment variable.</p> <h3>connect_timeout</h3>
<pre>  my $timeout = $ua-&gt;connect_timeout;
  $ua         = $ua-&gt;connect_timeout(5);
</pre>
<p>Maximum amount of time in seconds establishing a connection may take before getting canceled, defaults to the value of the &quot;MOJO_CONNECT_TIMEOUT&quot; environment variable or 10.</p> <h3>cookie_jar</h3>
<pre>  my $cookie_jar = $ua-&gt;cookie_jar;
  $ua            = $ua-&gt;cookie_jar(Mojo::UserAgent::CookieJar-&gt;new);
</pre>
<p>Cookie jar to use for requests performed by this user agent, defaults to a Mojo::UserAgent::CookieJar object.</p>

<pre>  # Ignore all cookies
  $ua-&gt;cookie_jar-&gt;ignore(sub { 1 });
  # Ignore cookies for public suffixes
  my $ps = IO::Socket::SSL::PublicSuffix-&gt;default;
  $ua-&gt;cookie_jar-&gt;ignore(sub ($cookie) {
    return undef unless my $domain = $cookie-&gt;domain;
    return ($ps-&gt;public_suffix($domain))[0] eq '';
  });
  # Add custom cookie to the jar
  $ua-&gt;cookie_jar-&gt;add(
    Mojo::Cookie::Response-&gt;new(
      name   =&gt; 'foo',
      value  =&gt; 'bar',
      domain =&gt; 'docs.mojolicious.org',
      path   =&gt; '/Mojolicious'
    )
  );
</pre> <h3>inactivity_timeout</h3>
<pre>  my $timeout = $ua-&gt;inactivity_timeout;
  $ua         = $ua-&gt;inactivity_timeout(15);
</pre>
<p>Maximum amount of time in seconds a connection can be inactive before getting closed, defaults to the value of the &quot;MOJO_INACTIVITY_TIMEOUT&quot; environment variable or 40. Setting the value to 0 will allow connections to be inactive indefinitely.</p> <h3>insecure</h3>
<pre>  my $bool = $ua-&gt;insecure;
  $ua      = $ua-&gt;insecure($bool);
</pre>
<p>Do not require a valid TLS certificate to access HTTPS/WSS sites, defaults to the value of the &quot;MOJO_INSECURE&quot; environment variable.</p>

<pre>  # Disable TLS certificate verification for testing
  say $ua-&gt;insecure(1)-&gt;get('https://127.0.0.1:3000')-&gt;result-&gt;code;
</pre> <h3>ioloop</h3>
<pre>  my $loop = $ua-&gt;ioloop;
  $ua      = $ua-&gt;ioloop(Mojo::IOLoop-&gt;new);
</pre>
<p>Event loop object to use for blocking I/O operations, defaults to a Mojo::IOLoop object.</p> <h3>key</h3>
<pre>  my $key = $ua-&gt;key;
  $ua     = $ua-&gt;key('/etc/tls/client.crt');
</pre>
<p>Path to TLS key file, defaults to the value of the &quot;MOJO_KEY_FILE&quot; environment variable.</p> <h3>max_connections</h3>
<pre>  my $max = $ua-&gt;max_connections;
  $ua     = $ua-&gt;max_connections(5);
</pre>
<p>Maximum number of keep-alive connections that the user agent will retain before it starts closing the oldest ones, defaults to 5. Setting the value to 0 will prevent any connections from being kept alive.</p> <h3>max_redirects</h3>
<pre>  my $max = $ua-&gt;max_redirects;
  $ua     = $ua-&gt;max_redirects(3);
</pre>
<p>Maximum number of redirects the user agent will follow before it fails, defaults to the value of the &quot;MOJO_MAX_REDIRECTS&quot; environment variable or 0.</p> <h3>max_response_size</h3>
<pre>  my $max = $ua-&gt;max_response_size;
  $ua     = $ua-&gt;max_response_size(16777216);
</pre>
<p>Maximum response size in bytes, defaults to the value of &quot;max_message_size&quot; in Mojo::Message::Response. Setting the value to 0 will allow responses of indefinite size. Note that increasing this value can also drastically increase memory usage, should you for example attempt to parse an excessively large response body with the methods &quot;dom&quot; in Mojo::Message or &quot;json&quot; in Mojo::Message.</p> <h3>proxy</h3>
<pre>  my $proxy = $ua-&gt;proxy;
  $ua       = $ua-&gt;proxy(Mojo::UserAgent::Proxy-&gt;new);
</pre>
<p>Proxy manager, defaults to a Mojo::UserAgent::Proxy object.</p>

<pre>  # Detect proxy servers from environment
  $ua-&gt;proxy-&gt;detect;
  # Manually configure HTTP proxy (using CONNECT for HTTPS/WebSockets)
  $ua-&gt;proxy-&gt;http('http://127.0.0.1:8080')-&gt;https('http://127.0.0.1:8080');
  # Manually configure Tor (SOCKS5)
  $ua-&gt;proxy-&gt;http('socks://127.0.0.1:9050')-&gt;https('socks://127.0.0.1:9050');
  # Manually configure UNIX domain socket (using CONNECT for HTTPS/WebSockets)
  $ua-&gt;proxy-&gt;http('http+unix://%2Ftmp%2Fproxy.sock') -&gt;https('http+unix://%2Ftmp%2Fproxy.sock');
</pre> <h3>request_timeout</h3>
<pre>  my $timeout = $ua-&gt;request_timeout;
  $ua         = $ua-&gt;request_timeout(5);
</pre>
<p>Maximum amount of time in seconds establishing a connection, sending the request and receiving a whole response may take before getting canceled, defaults to the value of the &quot;MOJO_REQUEST_TIMEOUT&quot; environment variable or 0. Setting the value to 0 will allow the user agent to wait indefinitely. The timeout will reset for every followed redirect.</p>

<pre>  # Total limit of 5 seconds, of which 3 seconds may be spent connecting
  $ua-&gt;max_redirects(0)-&gt;connect_timeout(3)-&gt;request_timeout(5);
</pre> <h3>server</h3>
<pre>  my $server = $ua-&gt;server;
  $ua        = $ua-&gt;server(Mojo::UserAgent::Server-&gt;new);
</pre>
<p>Application server relative URLs will be processed with, defaults to a Mojo::UserAgent::Server object.</p>

<pre>  # Mock web service
  $ua-&gt;server-&gt;app(Mojolicious-&gt;new);
  $ua-&gt;server-&gt;app-&gt;routes-&gt;get('/time' =&gt; sub ($c) {
    $c-&gt;render(json =&gt; {now =&gt; time});
  });
  my $time = $ua-&gt;get('/time')-&gt;result-&gt;json-&gt;{now};
  # Change log level
  $ua-&gt;server-&gt;app-&gt;log-&gt;level('fatal');
  # Port currently used for processing relative URLs blocking
  say $ua-&gt;server-&gt;url-&gt;port;
  # Port currently used for processing relative URLs non-blocking
  say $ua-&gt;server-&gt;nb_url-&gt;port;
</pre> <h3>socket_options</h3>
<pre>  my $options = $ua-&gt;socket_options;
  $ua         = $ua-&gt;socket_options({LocalAddr =&gt; '127.0.0.1'});
</pre>
<p>Additional options for IO::Socket::IP when opening new connections.</p> <h3>tls_options</h3>
<pre>  my $options = $ua-&gt;tls_options;
  $ua         = $ua-&gt;tls_options({SSL_cipher_list =&gt; 'DEFAULT:!DH@SECLEVEL=1'});
</pre>
<p>Additional options for IO::Socket::SSL when opening new connections.</p> <h3>transactor</h3>
<pre>  my $t = $ua-&gt;transactor;
  $ua   = $ua-&gt;transactor(Mojo::UserAgent::Transactor-&gt;new);
</pre>
<p>Transaction builder, defaults to a Mojo::UserAgent::Transactor object.</p>

<pre>  # Change name of user agent
  $ua-&gt;transactor-&gt;name('MyUA 1.0');
  # Disable compression
  $ua-&gt;transactor-&gt;compressed(0);
</pre> <h2>METHODS</h2>
<p>Mojo::UserAgent inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>build_tx</h3>
<pre>  my $tx = $ua-&gt;build_tx(GET =&gt; 'example.com');
  my $tx = $ua-&gt;build_tx(PUT =&gt; 'http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  my $tx = $ua-&gt;build_tx(PUT =&gt; 'http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $ua-&gt;build_tx(PUT =&gt; 'http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Generate Mojo::Transaction::HTTP object with &quot;tx&quot; in Mojo::UserAgent::Transactor.</p>

<pre>  # Request with custom cookie
  my $tx = $ua-&gt;build_tx(GET =&gt; 'https://example.com/account');
  $tx-&gt;req-&gt;cookies({name =&gt; 'user', value =&gt; 'sri'});
  $tx = $ua-&gt;start($tx);
  # Deactivate gzip compression
  my $tx = $ua-&gt;build_tx(GET =&gt; 'example.com');
  $tx-&gt;req-&gt;headers-&gt;remove('Accept-Encoding');
  $tx = $ua-&gt;start($tx);
  # Interrupt response by raising an error
  my $tx = $ua-&gt;build_tx(GET =&gt; 'http://example.com');
  $tx-&gt;res-&gt;on(progress =&gt; sub ($res) {
    return unless my $server = $res-&gt;headers-&gt;server;
    $res-&gt;error({message =&gt; 'Oh noes, it is IIS!'}) if $server =~ /IIS/;
  });
  $tx = $ua-&gt;start($tx);
</pre> <h3>build_websocket_tx</h3>
<pre>  my $tx = $ua-&gt;build_websocket_tx('ws://example.com');
  my $tx = $ua-&gt;build_websocket_tx( 'ws://example.com' =&gt; {DNT =&gt; 1} =&gt; ['v1.proto']);
</pre>
<p>Generate Mojo::Transaction::HTTP object with &quot;websocket&quot; in Mojo::UserAgent::Transactor.</p>

<pre>  # Custom WebSocket handshake with cookie
  my $tx = $ua-&gt;build_websocket_tx('wss://example.com/echo');
  $tx-&gt;req-&gt;cookies({name =&gt; 'user', value =&gt; 'sri'});
  $ua-&gt;start($tx =&gt; sub ($ua, $tx) {
    say 'WebSocket handshake failed!' and return unless $tx-&gt;is_websocket;
    $tx-&gt;on(message =&gt; sub ($tx, $msg) {
      say &quot;WebSocket message: $msg&quot;;
      $tx-&gt;finish;
    });
    $tx-&gt;send('Hi!');
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>delete</h3>
<pre>  my $tx = $ua-&gt;delete('example.com');
  my $tx = $ua-&gt;delete('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  my $tx = $ua-&gt;delete('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $ua-&gt;delete('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform blocking &quot;DELETE&quot; request and return resulting Mojo::Transaction::HTTP object, takes the same arguments as &quot;tx&quot; in Mojo::UserAgent::Transactor (except for the &quot;DELETE&quot; method, which is implied). You can also append a callback to perform requests non-blocking.</p>

<pre>  $ua-&gt;delete('http://example.com' =&gt; json =&gt; {a =&gt; 'b'} =&gt; sub ($ua, $tx) { say $tx-&gt;result-&gt;body });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>delete_p</h3>
<pre>  my $promise = $ua-&gt;delete_p('http://example.com');
</pre>
<p>Same as &quot;delete&quot;, but performs all requests non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $ua-&gt;delete_p('http://example.com' =&gt; json =&gt; {a =&gt; 'b'})-&gt;then(sub ($tx) {
    say $tx-&gt;result-&gt;body;
  })-&gt;catch(sub ($err) {
    warn &quot;Connection error: $err&quot;;
  })-&gt;wait;
</pre> <h3>get</h3>
<pre>  my $tx = $ua-&gt;get('example.com');
  my $tx = $ua-&gt;get('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  my $tx = $ua-&gt;get('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $ua-&gt;get('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform blocking &quot;GET&quot; request and return resulting Mojo::Transaction::HTTP object, takes the same arguments as &quot;tx&quot; in Mojo::UserAgent::Transactor (except for the &quot;GET&quot; method, which is implied). You can also append a callback to perform requests non-blocking.</p>

<pre>  $ua-&gt;get('http://example.com' =&gt; json =&gt; {a =&gt; 'b'} =&gt; sub ($ua, $tx) { say $tx-&gt;result-&gt;body });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>get_p</h3>
<pre>  my $promise = $ua-&gt;get_p('http://example.com');
</pre>
<p>Same as &quot;get&quot;, but performs all requests non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $ua-&gt;get_p('http://example.com' =&gt; json =&gt; {a =&gt; 'b'})-&gt;then(sub ($tx) {
    say $tx-&gt;result-&gt;body;
  })-&gt;catch(sub ($err) {
    warn &quot;Connection error: $err&quot;;
  })-&gt;wait;
</pre> <h3>head</h3>
<pre>  my $tx = $ua-&gt;head('example.com');
  my $tx = $ua-&gt;head('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  my $tx = $ua-&gt;head('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $ua-&gt;head('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform blocking &quot;HEAD&quot; request and return resulting Mojo::Transaction::HTTP object, takes the same arguments as &quot;tx&quot; in Mojo::UserAgent::Transactor (except for the &quot;HEAD&quot; method, which is implied). You can also append a callback to perform requests non-blocking.</p>

<pre>  $ua-&gt;head('http://example.com' =&gt; json =&gt; {a =&gt; 'b'} =&gt; sub ($ua, $tx) { say $tx-&gt;result-&gt;body });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>head_p</h3>
<pre>  my $promise = $ua-&gt;head_p('http://example.com');
</pre>
<p>Same as &quot;head&quot;, but performs all requests non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $ua-&gt;head_p('http://example.com' =&gt; json =&gt; {a =&gt; 'b'})-&gt;then(sub ($tx) {
    say $tx-&gt;result-&gt;body;
  })-&gt;catch(sub ($err) {
    warn &quot;Connection error: $err&quot;;
  })-&gt;wait;
</pre> <h3>options</h3>
<pre>  my $tx = $ua-&gt;options('example.com');
  my $tx = $ua-&gt;options('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  my $tx = $ua-&gt;options('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $ua-&gt;options('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform blocking &quot;OPTIONS&quot; request and return resulting Mojo::Transaction::HTTP object, takes the same arguments as &quot;tx&quot; in Mojo::UserAgent::Transactor (except for the &quot;OPTIONS&quot; method, which is implied). You can also append a callback to perform requests non-blocking.</p>

<pre>  $ua-&gt;options('http://example.com' =&gt; json =&gt; {a =&gt; 'b'} =&gt; sub ($ua, $tx) { say $tx-&gt;result-&gt;body });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>options_p</h3>
<pre>  my $promise = $ua-&gt;options_p('http://example.com');
</pre>
<p>Same as &quot;options&quot;, but performs all requests non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $ua-&gt;options_p('http://example.com' =&gt; json =&gt; {a =&gt; 'b'})-&gt;then(sub ($tx) {
    say $tx-&gt;result-&gt;body;
  })-&gt;catch(sub ($err) {
    warn &quot;Connection error: $err&quot;;
  })-&gt;wait;
</pre> <h3>patch</h3>
<pre>  my $tx = $ua-&gt;patch('example.com');
  my $tx = $ua-&gt;patch('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  my $tx = $ua-&gt;patch('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $ua-&gt;patch('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform blocking &quot;PATCH&quot; request and return resulting Mojo::Transaction::HTTP object, takes the same arguments as &quot;tx&quot; in Mojo::UserAgent::Transactor (except for the &quot;PATCH&quot; method, which is implied). You can also append a callback to perform requests non-blocking.</p>

<pre>  $ua-&gt;patch('http://example.com' =&gt; json =&gt; {a =&gt; 'b'} =&gt; sub ($ua, $tx) { say $tx-&gt;result-&gt;body });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>patch_p</h3>
<pre>  my $promise = $ua-&gt;patch_p('http://example.com');
</pre>
<p>Same as &quot;patch&quot;, but performs all requests non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $ua-&gt;patch_p('http://example.com' =&gt; json =&gt; {a =&gt; 'b'})-&gt;then(sub ($tx) {
    say $tx-&gt;result-&gt;body;
  })-&gt;catch(sub ($err) {
    warn &quot;Connection error: $err&quot;;
  })-&gt;wait;
</pre> <h3>post</h3>
<pre>  my $tx = $ua-&gt;post('example.com');
  my $tx = $ua-&gt;post('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  my $tx = $ua-&gt;post('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $ua-&gt;post('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform blocking &quot;POST&quot; request and return resulting Mojo::Transaction::HTTP object, takes the same arguments as &quot;tx&quot; in Mojo::UserAgent::Transactor (except for the &quot;POST&quot; method, which is implied). You can also append a callback to perform requests non-blocking.</p>

<pre>  $ua-&gt;post('http://example.com' =&gt; json =&gt; {a =&gt; 'b'} =&gt; sub ($ua, $tx) { say $tx-&gt;result-&gt;body });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>post_p</h3>
<pre>  my $promise = $ua-&gt;post_p('http://example.com');
</pre>
<p>Same as &quot;post&quot;, but performs all requests non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $ua-&gt;post_p('http://example.com' =&gt; json =&gt; {a =&gt; 'b'})-&gt;then(sub ($tx) {
    say $tx-&gt;result-&gt;body;
  })-&gt;catch(sub ($err) {
    warn &quot;Connection error: $err&quot;;
  })-&gt;wait;
</pre> <h3>put</h3>
<pre>  my $tx = $ua-&gt;put('example.com');
  my $tx = $ua-&gt;put('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  my $tx = $ua-&gt;put('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $ua-&gt;put('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform blocking &quot;PUT&quot; request and return resulting Mojo::Transaction::HTTP object, takes the same arguments as &quot;tx&quot; in Mojo::UserAgent::Transactor (except for the &quot;PUT&quot; method, which is implied). You can also append a callback to perform requests non-blocking.</p>

<pre>  $ua-&gt;put('http://example.com' =&gt; json =&gt; {a =&gt; 'b'} =&gt; sub ($ua, $tx) { say $tx-&gt;result-&gt;body });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>put_p</h3>
<pre>  my $promise = $ua-&gt;put_p('http://example.com');
</pre>
<p>Same as &quot;put&quot;, but performs all requests non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $ua-&gt;put_p('http://example.com' =&gt; json =&gt; {a =&gt; 'b'})-&gt;then(sub ($tx) {
    say $tx-&gt;result-&gt;body;
  })-&gt;catch(sub ($err) {
    warn &quot;Connection error: $err&quot;;
  })-&gt;wait;
</pre> <h3>query</h3>
<pre>  my $tx = $ua-&gt;query('example.com');
  my $tx = $ua-&gt;query('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  my $tx = $ua-&gt;query('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $ua-&gt;query('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform blocking &quot;QUERY&quot; request and return resulting Mojo::Transaction::HTTP object, takes the same arguments as &quot;tx&quot; in Mojo::UserAgent::Transactor (except for the &quot;QUERY&quot; method, which is implied). You can also append a callback to perform requests non-blocking.</p>

<pre>  $ua-&gt;query('http://example.com' =&gt; json =&gt; {a =&gt; 'b'} =&gt; sub ($ua, $tx) { say $tx-&gt;result-&gt;body });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>query_p</h3>
<pre>  my $promise = $ua-&gt;query_p('http://example.com');
</pre>
<p>Same as &quot;query&quot;, but performs all requests non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $ua-&gt;query_p('http://example.com' =&gt; json =&gt; {a =&gt; 'b'})-&gt;then(sub ($tx) {
    say $tx-&gt;result-&gt;body;
  })-&gt;catch(sub ($err) {
    warn &quot;Connection error: $err&quot;;
  })-&gt;wait;
</pre> <h3>start</h3>
<pre>  my $tx = $ua-&gt;start(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Perform blocking request for a custom Mojo::Transaction::HTTP object, which can be prepared manually or with &quot;build_tx&quot;. You can also append a callback to perform requests non-blocking.</p>

<pre>  my $tx = $ua-&gt;build_tx(GET =&gt; 'http://example.com');
  $ua-&gt;start($tx =&gt; sub ($ua, $tx) { say $tx-&gt;result-&gt;body });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>start_p</h3>
<pre>  my $promise = $ua-&gt;start_p(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Same as &quot;start&quot;, but performs all requests non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  my $tx = $ua-&gt;build_tx(GET =&gt; 'http://example.com');
  $ua-&gt;start_p($tx)-&gt;then(sub ($tx) {
    say $tx-&gt;result-&gt;body;
  })-&gt;catch(sub ($err) {
    warn &quot;Connection error: $err&quot;;
  })-&gt;wait;
</pre> <h3>websocket</h3>
<pre>  $ua-&gt;websocket('ws://example.com' =&gt; sub {...});
  $ua-&gt;websocket('ws://example.com' =&gt; {DNT =&gt; 1} =&gt; ['v1.proto'] =&gt; sub {...});
</pre>
<p>Open a non-blocking WebSocket connection with transparent handshake, takes the same arguments as &quot;websocket&quot; in Mojo::UserAgent::Transactor. The callback will receive either a Mojo::Transaction::WebSocket or Mojo::Transaction::HTTP object, depending on if the handshake was successful.</p>

<pre>  $ua-&gt;websocket('wss://example.com/echo' =&gt; ['v1.proto'] =&gt; sub ($ua, $tx) {
    say 'WebSocket handshake failed!' and return unless $tx-&gt;is_websocket;
    say 'Subprotocol negotiation failed!' and return unless $tx-&gt;protocol;
    $tx-&gt;on(finish =&gt; sub ($tx, $code, $reason) { say &quot;WebSocket closed with status $code.&quot; });
    $tx-&gt;on(message =&gt; sub ($tx, $msg) {
      say &quot;WebSocket message: $msg&quot;;
      $tx-&gt;finish;
    });
    $tx-&gt;send('Hi!');
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>You can activate &quot;permessage-deflate&quot; compression by setting the &quot;Sec-WebSocket-Extensions&quot; header, this can result in much better performance, but also increases memory usage by up to 300KiB per connection.</p>

<pre>  $ua-&gt;websocket('ws://example.com/foo' =&gt; {
    'Sec-WebSocket-Extensions' =&gt; 'permessage-deflate'
  } =&gt; sub {...});
</pre> <h3>websocket_p</h3>
<pre>  my $promise = $ua-&gt;websocket_p('ws://example.com');
</pre>
<p>Same as &quot;websocket&quot;, but returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $ua-&gt;websocket_p('wss://example.com/echo')-&gt;then(sub ($tx) {
    my $promise = Mojo::Promise-&gt;new;
    $tx-&gt;on(finish =&gt; sub { $promise-&gt;resolve });
    $tx-&gt;on(message =&gt; sub ($tx, $msg) {
      say &quot;WebSocket message: $msg&quot;;
      $tx-&gt;finish;
    });
    $tx-&gt;send('Hi!');
    return $promise;
  })-&gt;catch(sub ($err) {
    warn &quot;WebSocket error: $err&quot;;
  })-&gt;wait;
</pre> <h2>DEBUGGING</h2>
<p>You can set the &quot;MOJO_CLIENT_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  MOJO_CLIENT_DEBUG=1
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
