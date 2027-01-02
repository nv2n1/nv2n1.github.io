---
title: "Future::HTTP::Mojo(3)"
name: "future-http-mojo"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-http-mojo/"
description: "Future::HTTP::Mojo – asynchronous HTTP client with a Future interface"
---

<p>Future::HTTP::Mojo – asynchronous HTTP client with a Future interface</p> <h2>DESCRIPTION</h2>
<p>This is the backend when running with Mojo::IOLoop. It will execute the requests asynchronously.</p> <h2>METHODS</h2> <h3>&quot;Future::HTTP::Mojo-&gt;new()&quot;</h3>
<pre>    my $ua = Future::HTTP::Mojo-&gt;new();
</pre>
<p>Creates a new instance of the HTTP client.</p> <h3>&quot;$ua-&gt;is_async()&quot;</h3>
<p>Returns true, because this backend is asynchronous.</p> <h3>&quot;$ua-&gt;http_get($url, %options)&quot;</h3>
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
<p>Posts the content to the URL and returns the body and headers, like the function in AnyEvent::HTTP.</p>
<p>Note that this subclass will automatically collect cookies. This may or may not be the behaviour you want.</p> <h2>SEE ALSO</h2>
<p>Future</p>
<p>AnyEvent::HTTP for the details of the API</p>
<p>Mojo::UserAgent for the backend</p> <h2>REPOSITORY</h2>
<p>The public repository of this module is &lt;http://github.com/Corion/future-http&gt;.</p> <h2>SUPPORT</h2>
<p>The public support forum of this module is &lt;https://perlmonks.org/&gt;.</p> <h2>BUG TRACKER</h2>
<p>Please report bugs in this module via the RT CPAN bug queue at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Future-HTTP&gt; or via mail to future-http-Bugs@rt.cpan.org.</p> <h2>AUTHOR</h2>
<p>Max Maischein &quot;corion@cpan.org&quot;</p> <h2>COPYRIGHT (c)</h2>
<p>Copyright 2016-2024 by Max Maischein &quot;corion@cpan.org&quot;.</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
