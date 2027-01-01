---
title: "Mojo::UserAgent::Transactor(3)"
name: "mojo-useragent-transactor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-useragent-transactor/"
description: "Mojo::UserAgent::Transactor – User agent transactor"
---

<p>Mojo::UserAgent::Transactor – User agent transactor</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::UserAgent::Transactor;
  # GET request with Accept header
  my $t = Mojo::UserAgent::Transactor-&gt;new;
  say $t-&gt;tx(GET =&gt; 'http://example.com' =&gt; {Accept =&gt; '*/*'})-&gt;req-&gt;to_string;
  # POST request with form-data
  say $t-&gt;tx(POST =&gt; 'example.com' =&gt; form =&gt; {a =&gt; 'b'})-&gt;req-&gt;to_string;
  # PUT request with JSON data
  say $t-&gt;tx(PUT =&gt; 'example.com' =&gt; json =&gt; {a =&gt; 'b'})-&gt;req-&gt;to_string;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::UserAgent::Transactor is the transaction building and manipulation framework used by Mojo::UserAgent.</p> <h2>GENERATORS</h2>
<p>These content generators are available by default.</p> <h3>form</h3>
<pre>  $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; form =&gt; {a =&gt; 'b'});
</pre>
<p>Generate query string, &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; content. See &quot;tx&quot; for more.</p> <h3>json</h3>
<pre>  $t-&gt;tx(PATCH =&gt; 'http://example.com' =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Generate JSON content with Mojo::JSON. See &quot;tx&quot; for more.</p> <h3>multipart</h3>
<pre>  $t-&gt;tx(PUT =&gt; 'http://example.com' =&gt; multipart =&gt; ['Hello', 'World!']);
</pre>
<p>Generate multipart content. See &quot;tx&quot; for more.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::UserAgent::Transactor implements the following attributes.</p> <h3>compressed</h3>
<pre>  my $bool = $t-&gt;compressed;
  $t       = $t-&gt;compressed($bool);
</pre>
<p>Try to negotiate compression for the response content and decompress it automatically, defaults to the value of the &quot;MOJO_GZIP&quot; environment variable or true.</p> <h3>generators</h3>
<pre>  my $generators = $t-&gt;generators;
  $t             = $t-&gt;generators({foo =&gt; sub {...}});
</pre>
<p>Registered content generators, by default only &quot;form&quot;, &quot;json&quot; and &quot;multipart&quot; are already defined.</p> <h3>name</h3>
<pre>  my $name = $t-&gt;name;
  $t       = $t-&gt;name('Mojolicious');
</pre>
<p>Value for &quot;User-Agent&quot; request header of generated transactions, defaults to &quot;Mojolicious (Perl)&quot;.</p> <h2>METHODS</h2>
<p>Mojo::UserAgent::Transactor inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>add_generator</h3>
<pre>  $t = $t-&gt;add_generator(foo =&gt; sub {...});
</pre>
<p>Register a content generator.</p>

<pre>  $t-&gt;add_generator(foo =&gt; sub ($t, $tx, @args) {...});
</pre> <h3>download</h3>
<pre>  my $tx = $t-&gt;download(Mojo::Transaction::HTTP-&gt;new, '/home/sri/test.tar.gz');
</pre>
<p>Build Mojo::Transaction::HTTP resumable file download request as follow-up to a &quot;HEAD&quot; request. Note that this method is <b>EXPERIMENTAL</b> and might change without warning!</p> <h3>endpoint</h3>
<pre>  my ($proto, $host, $port) = $t-&gt;endpoint(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Actual endpoint for transaction.</p> <h3>peer</h3>
<pre>  my ($proto, $host, $port) = $t-&gt;peer(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Actual peer for transaction.</p> <h3>promisify</h3>
<pre>  $t-&gt;promisify(Mojo::Promise-&gt;new, Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Resolve or reject Mojo::Promise object with Mojo::Transaction::HTTP object.</p> <h3>proxy_connect</h3>
<pre>  my $tx = $t-&gt;proxy_connect(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Build Mojo::Transaction::HTTP proxy &quot;CONNECT&quot; request for transaction if possible.</p> <h3>redirect</h3>
<pre>  my $tx = $t-&gt;redirect(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Build Mojo::Transaction::HTTP follow-up request for 301, 302, 303, 307 or 308 redirect response if possible. Since &quot;QUERY&quot; requests are safe and idempotent, they are never redirected as &quot;GET&quot; requests and keep their content, except for 303 responses.</p> <h3>tx</h3>
<pre>  my $tx = $t-&gt;tx(GET  =&gt; 'example.com');
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com');
  my $tx = $t-&gt;tx(GET  =&gt; 'http://example.com' =&gt; {Accept =&gt; '*/*'});
  my $tx = $t-&gt;tx(PUT  =&gt; 'http://example.com' =&gt; 'Content!');
  my $tx = $t-&gt;tx(PUT  =&gt; 'http://example.com' =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $t-&gt;tx(PUT  =&gt; 'http://example.com' =&gt; json =&gt; {a =&gt; 'b'});
  my $tx = $t-&gt;tx(PUT  =&gt; 'https://example.com' =&gt; multipart =&gt; ['a', 'b']);
  my $tx = $t-&gt;tx(POST =&gt; 'example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Content!');
  my $tx = $t-&gt;tx(PUT =&gt; 'example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $tx = $t-&gt;tx(PUT =&gt; 'example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
  my $tx = $t-&gt;tx(PUT =&gt; 'example.com' =&gt; {Accept =&gt; '*/*'} =&gt; multipart =&gt; ['a', 'b']);
</pre>
<p>Versatile general purpose Mojo::Transaction::HTTP transaction builder for requests, with support for &quot;GENERATORS&quot;.</p>

<pre>  # Generate and inspect custom GET request with DNT header and content
  say $t-&gt;tx(GET =&gt; 'example.com' =&gt; {DNT =&gt; 1} =&gt; 'Bye!')-&gt;req-&gt;to_string;
  # Stream response content to STDOUT
  my $tx = $t-&gt;tx(GET =&gt; 'http://example.com');
  $tx-&gt;res-&gt;content-&gt;unsubscribe('read')-&gt;on(read =&gt; sub { say $_[1] });
  # PUT request with content streamed from file
  my $tx = $t-&gt;tx(PUT =&gt; 'http://example.com');
  $tx-&gt;req-&gt;content-&gt;asset(Mojo::Asset::File-&gt;new(path =&gt; '/foo.txt'));
</pre>
<p>The &quot;json&quot; content generator uses Mojo::JSON for encoding and sets the content type to &quot;application/json&quot;.</p>

<pre>  # POST request with &quot;application/json&quot; content
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; json =&gt; {a =&gt; 'b', c =&gt; [1, 2, 3]});
</pre>
<p>The &quot;form&quot; content generator will automatically use query parameters for &quot;GET&quot; and &quot;HEAD&quot; requests.</p>

<pre>  # GET request with query parameters
  my $tx = $t-&gt;tx(GET =&gt; 'http://example.com' =&gt; form =&gt; {a =&gt; 'b'});
</pre>
<p>For all other request methods the &quot;application/x-www-form-urlencoded&quot; content type is used.</p>

<pre>  # POST request with &quot;application/x-www-form-urlencoded&quot; content
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; form =&gt; {a =&gt; 'b', c =&gt; 'd'});
</pre>
<p>Parameters may be encoded with the &quot;charset&quot; option.</p>

<pre>  # PUT request with Shift_JIS encoded form values
  my $tx = $t-&gt;tx(PUT =&gt; 'example.com' =&gt; form =&gt; {a =&gt; 'b'} =&gt; charset =&gt; 'Shift_JIS');
</pre>
<p>An array reference can be used for multiple form values sharing the same name.</p>

<pre>  # POST request with form values sharing the same name
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; form =&gt; {a =&gt; ['b', 'c', 'd']});
</pre>
<p>A hash reference with a &quot;content&quot; or &quot;file&quot; value can be used to switch to the &quot;multipart/form-data&quot; content type for file uploads.</p>

<pre>  # POST request with &quot;multipart/form-data&quot; content
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; form =&gt; {mytext =&gt; {content =&gt; 'lala'}});
  # POST request with multiple files sharing the same name
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; form =&gt; {mytext =&gt; [{content =&gt; 'first'}, {content =&gt; 'second'}]});
</pre>
<p>The &quot;file&quot; value should contain the path to the file you want to upload or an asset object, like Mojo::Asset::File or Mojo::Asset::Memory.</p>

<pre>  # POST request with upload streamed from file
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; form =&gt; {mytext =&gt; {file =&gt; '/foo.txt'}});
  # POST request with upload streamed from asset
  my $asset = Mojo::Asset::Memory-&gt;new-&gt;add_chunk('lalala');
  my $tx    = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; form =&gt; {mytext =&gt; {file =&gt; $asset}});
</pre>
<p>A &quot;filename&quot; value will be generated automatically, but can also be set manually if necessary. All remaining values in the hash reference get merged into the &quot;multipart/form-data&quot; content as headers.</p>

<pre>  # POST request with form values and customized upload (filename and header)
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; form =&gt; {
    a      =&gt; 'b',
    c      =&gt; 'd',
    mytext =&gt; {
      content        =&gt; 'lalala',
      filename       =&gt; 'foo.txt',
      'Content-Type' =&gt; 'text/plain'
    }
  });
</pre>
<p>The &quot;multipart/form-data&quot; content type can also be enforced by setting the &quot;Content-Type&quot; header manually.</p>

<pre>  # Force &quot;multipart/form-data&quot;
  my $headers = {'Content-Type' =&gt; 'multipart/form-data'};
  my $tx = $t-&gt;tx(POST =&gt; 'example.com' =&gt; $headers =&gt; form =&gt; {a =&gt; 'b'});
</pre>
<p>The &quot;multipart&quot; content generator can be used to build custom multipart requests and does not set a content type.</p>

<pre>  # POST request with multipart content (&quot;foo&quot; and &quot;bar&quot;)
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; multipart =&gt; ['foo', 'bar']);
</pre>
<p>Similar to the &quot;form&quot; content generator you can also pass hash references with &quot;content&quot; or &quot;file&quot; values, as well as headers.</p>

<pre>  # POST request with multipart content streamed from file
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; multipart =&gt; [{file =&gt; '/foo.txt'}]);
  # PUT request with multipart content streamed from asset
  my $headers = {'Content-Type' =&gt; 'multipart/custom'};
  my $asset   = Mojo::Asset::Memory-&gt;new-&gt;add_chunk('lalala');
  my $tx      = $t-&gt;tx(PUT =&gt; 'http://example.com' =&gt; $headers =&gt; multipart =&gt; [{file =&gt; $asset}]);
  # POST request with multipart content and custom headers
  my $tx = $t-&gt;tx(POST =&gt; 'http://example.com' =&gt; multipart =&gt; [
    {
      content            =&gt; 'Hello',
      'Content-Type'     =&gt; 'text/plain',
      'Content-Language' =&gt; 'en-US'
    },
    {
      content            =&gt; 'World!',
      'Content-Type'     =&gt; 'text/plain',
      'Content-Language' =&gt; 'en-US'
    }
  ]);
</pre> <h3>upgrade</h3>
<pre>  my $tx = $t-&gt;upgrade(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Build Mojo::Transaction::WebSocket follow-up transaction for WebSocket handshake if possible.</p> <h3>websocket</h3>
<pre>  my $tx = $t-&gt;websocket('ws://example.com');
  my $tx = $t-&gt;websocket('ws://example.com' =&gt; {DNT =&gt; 1} =&gt; ['v1.proto']);
</pre>
<p>Versatile Mojo::Transaction::HTTP transaction builder for WebSocket handshake requests.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
