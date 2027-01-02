---
title: "Future::HTTP::Tiny::Paranoid(3)"
name: "future-http-tiny-paranoid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-http-tiny-paranoid/"
description: "Future::HTTP::Tiny::Paranoid – synchronous HTTP client with a Future interface"
---

<p>Future::HTTP::Tiny::Paranoid – synchronous HTTP client with a Future interface</p> <h2>DESCRIPTION</h2>
<p>This is the default backend. It is chosen if no supported event loop could be detected. It will execute the requests synchronously as they are made in &quot;-&gt;http_request&quot; .</p> <h2>Whitelist / Blacklist</h2>
<p>You can set up the whitelist and blacklist through the global accessors:</p>

<pre>  # Allow access to localhost
  HTTP::Tiny::Paranoid-&gt;whitelisted_hosts([ 'localhost', '127.0.0.1' ]);
  # Deny access to localhost
  HTTP::Tiny::Paranoid-&gt;blacklisted_hosts([ 'localhost', '127.0.0.1' ]);
</pre> <h2>METHODS</h2> <h3>&quot;Future::HTTP::Tiny::Paranoid-&gt;new()&quot;</h3>
<pre>    my $ua = Future::HTTP::Tiny::Paranoid-&gt;new();
</pre>
<p>Creates a new instance of the HTTP client.</p> <h3>&quot;$ua-&gt;is_async()&quot;</h3>
<p>Returns false, because this backend is synchronous.</p> <h3>&quot;$ua-&gt;http_get($url, %options)&quot;</h3>
<pre>    $ua-&gt;http_get('http://example.com/',
        headers =&gt; {
            'Accept' =&gt; 'text/json',
        },
    )-&gt;then(sub {
        my( $body, $headers ) = @_;
        ...
    });
</pre>
<p>Retrieves the URL and returns the body and headers, like the function in AnyEvent::HTTP.</p> <h3>&quot;$ua-&gt;http_head($url, %options)&quot;</h3>
<pre>    $ua-&gt;http_head('http://example.com/',
        headers =&gt; {
            'Accept' =&gt; 'text/json',
        },
    )-&gt;then(sub {
        my( $body, $headers ) = @_;
        ...
    });
</pre>
<p>Retrieves the header of the URL and returns the headers, like the function in AnyEvent::HTTP.</p> <h3>&quot;$ua-&gt;http_post($url, $body, %options)&quot;</h3>
<pre>    $ua-&gt;http_post('http://example.com/api',
        '{token:&quot;my_json_token&quot;}',
        headers =&gt; {
            'Accept' =&gt; 'text/json',
        },
    )-&gt;then(sub {
        my( $body, $headers ) = @_;
        ...
    });
</pre>
<p>Posts the content to the URL and returns the body and headers, like the function in AnyEvent::HTTP.</p> <h3>&quot;$ua-&gt;http_request($method, $url, %options)&quot;</h3>
<pre>    $ua-&gt;http_request('PUT' =&gt; 'http://example.com/api',
        headers =&gt; {
            'Accept' =&gt; 'text/json',
        },
        body    =&gt; '{token:&quot;my_json_token&quot;}',
    )-&gt;then(sub {
        my( $body, $headers ) = @_;
        ...
    });
</pre>
<p>Posts the content to the URL and returns the body and headers, like the function in AnyEvent::HTTP.</p> <h2>COMPATIBILITY</h2>
<p>HTTP::Tiny is a good backend because it is distributed with many versions of Perl. The drawback is that not all versions of HTTP::Tiny support all features. The following features are unsupported on older versions of HTTP::Tiny:</p>
<dl> 
<dt>&quot;-&gt;{URL}&quot;</dt> 
<dd>HTTP::Tiny versions before 0.018 didn't tell about 30x redirections.</dd> 
<dt>&quot;-&gt;{redirects}&quot;</dt> 
<dd>HTTP::Tiny versions before 0.058 didn't record the chain of redirects.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Future</p>
<p>AnyEvent::HTTP for the details of the API</p> <h2>REPOSITORY</h2>
<p>The public repository of this module is &lt;https://github.com/Corion/future-http&gt;.</p> <h2>SUPPORT</h2>
<p>The public support forum of this module is &lt;https://perlmonks.org/&gt;.</p> <h2>BUG TRACKER</h2>
<p>Please report bugs in this module via the RT CPAN bug queue at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Future-HTTP&gt; or via mail to future-http-Bugs@rt.cpan.org.</p> <h2>AUTHOR</h2>
<p>Max Maischein &quot;corion@cpan.org&quot;</p> <h2>COPYRIGHT (c)</h2>
<p>Copyright 2016-2024 by Max Maischein &quot;corion@cpan.org&quot;.</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
