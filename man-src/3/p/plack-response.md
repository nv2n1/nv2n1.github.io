---
title: "Plack::Response(3)"
name: "plack-response"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-response/"
description: "Plack::Response – Portable HTTP Response object for PSGI response"
---

<p>Plack::Response – Portable HTTP Response object for PSGI response</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Response;
  sub psgi_handler {
      my $env = shift;
      my $res = Plack::Response-&gt;new(200);
      $res-&gt;content_type('text/html');
      $res-&gt;body("Hello World");
      return $res-&gt;finalize;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Response allows you a way to create PSGI response array ref through a simple API.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>  $res = Plack::Response-&gt;new;
  $res = Plack::Response-&gt;new($status);
  $res = Plack::Response-&gt;new($status, $headers);
  $res = Plack::Response-&gt;new($status, $headers, $body);
    </pre> <p>Creates a new Plack::Response object.</p> </dd> 
<dt>status</dt> 
<dd> <pre>  $res-&gt;status(200);
  $status = $res-&gt;status;
    </pre> <p>Sets and gets HTTP status code. &quot;code&quot; is an alias.</p> </dd> 
<dt>headers</dt> 
<dd> <pre>  $headers = $res-&gt;headers;
  $res-&gt;headers([ 'Content-Type' =&gt; 'text/html' ]);
  $res-&gt;headers({ 'Content-Type' =&gt; 'text/html' });
  $res-&gt;headers( HTTP::Headers::Fast-&gt;new );
    </pre> <p>Sets and gets HTTP headers of the response. Setter can take either an array ref, a hash ref or HTTP::Headers::Fast object containing a list of headers.</p> </dd> 
<dt>body</dt> 
<dd> <pre>  $res-&gt;body($body_str);
  $res-&gt;body([ &quot;Hello&quot;, &quot;World&quot; ]);
  $res-&gt;body($io);
    </pre> <p>Gets and sets HTTP response body. Setter can take either a string, an array ref, or an IO::Handle-like object. &quot;content&quot; is an alias.</p> <p>Note that this method doesn't automatically set <i>Content-Length</i> for the response. You have to set it manually if you want, with the &quot;content_length&quot; method (see below).</p> </dd> 
<dt>header</dt> 
<dd> <pre>  $res-&gt;header('X-Foo' =&gt; 'bar');
  my $val = $res-&gt;header('X-Foo');
    </pre> <p>Shortcut for &quot;$res-&gt;headers-&gt;header&quot;.</p> </dd> 
<dt>content_type, content_length, content_encoding</dt> 
<dd> <pre>  $res-&gt;content_type('text/plain');
  $res-&gt;content_length(123);
  $res-&gt;content_encoding('gzip');
    </pre> <p>Shortcut for the equivalent get/set methods in &quot;$res-&gt;headers&quot;.</p> </dd> 
<dt>redirect</dt> 
<dd> <pre>  $res-&gt;redirect($url);
  $res-&gt;redirect($url, 301);
    </pre> <p>Sets redirect URL with an optional status code, which defaults to 302.</p> <p>Note that this method doesn't normalize the given URI string. Users of this module have to be responsible about properly encoding URI paths and parameters.</p> </dd> 
<dt>location</dt> 
<dd>Gets and sets &quot;Location&quot; header. <p>Note that this method doesn't normalize the given URI string in the setter. See above in &quot;redirect&quot; for details.</p> </dd> 
<dt>cookies</dt> 
<dd> <pre>  $res-&gt;cookies-&gt;{foo} = 123;
  $res-&gt;cookies-&gt;{foo} = { value =&gt; '123' };
    </pre> <p>Returns a hash reference containing cookies to be set in the response. The keys of the hash are the cookies' names, and their corresponding values are a plain string (for &quot;value&quot; with everything else defaults) or a hash reference that can contain keys such as &quot;value&quot;, &quot;domain&quot;, &quot;expires&quot;, &quot;path&quot;, &quot;httponly&quot;, &quot;secure&quot;, &quot;max-age&quot;.</p> <p>&quot;expires&quot; can take a string or an integer (as an epoch time) and <b>does not</b> convert string formats such as &quot;+3M&quot;.</p>  <pre>  $res-&gt;cookies-&gt;{foo} = {
      value =&gt; 'test',
      path  =&gt; &quot;/&quot;,
      domain =&gt; '.example.com',
      expires =&gt; time + 24 * 60 * 60,
  };
    </pre> </dd> 
<dt>finalize</dt> 
<dd> <pre>  $res-&gt;finalize;
    </pre> <p>Returns the status code, headers, and body of this response as a PSGI response array reference.</p> </dd> 
<dt>to_app</dt> 
<dd> <pre>  $app = $res-&gt;to_app;
    </pre> <p>A helper shortcut for &quot;sub { $res-&gt;finalize }&quot;.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno</p>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::Request</p>
