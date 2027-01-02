---
title: "Future::HTTP(3)"
name: "future-http"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-http/"
description: "Future::HTTP – provide the most appropriate HTTP client with a Future API"
---

<p>Future::HTTP – provide the most appropriate HTTP client with a Future API</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ua = Future::HTTP-&gt;new();
    my $res = $ua-&gt;http_get('http://www.nethype.de/')-&gt;then(sub {
        my( $body, $data ) = @_;
        # ... handle the response
        return $body
    })-&gt;get();</code></pre><p>This module is a wrapper combining Future with the API provided by AnyEvent::HTTP. The backend used for the HTTP protocols depends on whether one of the event loops is loaded.</p><h3>Supported event loops</h3><p>Currently, the following backends are supported:</p><ul> <li>HTTP::Tiny</li> <li>HTTP::Tiny::Paranoid</li> <li>Mojolicious</li> <li>AnyEvent</li> <li>IO::Async</li>
</ul><p>Support is planned for LWP::UserAgent and POE but has not materialized yet.</p><h2>METHODS</h2> <h3>&quot;Future::HTTP-&gt;new()&quot;</h3>
<pre>    my $ua = Future::HTTP-&gt;new();
</pre>
<p>Creates a new instance of the HTTP client.</p> <h3>&quot;$ua-&gt;is_async()&quot;</h3>
<p>Returns true if the selected backend is asynchronous, false if it is synchronous.</p> <h3>&quot;$ua-&gt;http_get($url, %options)&quot;</h3>
<pre>    my $res = $ua-&gt;http_get('http://example.com/',
        headers =&gt; {
            'Accept' =&gt; 'text/json',
        },
    )-&gt;then(sub {
        my( $body, $headers ) = @_;
        # ... handle the response
    })-&gt;get;
</pre>
<p>Retrieves the URL and returns the body and headers, like the function in AnyEvent::HTTP.</p> <h3>&quot;$ua-&gt;http_head($url, %options)&quot;</h3>
<pre>    my $res = $ua-&gt;http_head('http://example.com/',
        headers =&gt; {
            'Accept' =&gt; 'text/json',
        },
    )-&gt;then(sub {
        my( $body, $headers ) = @_;
        ...
    })-&gt;get;
</pre>
<p>Retrieves the header of the URL and returns the headers, like the function in AnyEvent::HTTP.</p> <h3>&quot;$ua-&gt;http_post($url, $body, %options)&quot;</h3>
<pre>    my $res = $ua-&gt;http_post('http://example.com/api',
        '{token:&quot;my_json_token&quot;}',
        headers =&gt; {
            'Accept' =&gt; 'text/json',
        },
    )-&gt;then(sub {
        my( $body, $headers ) = @_;
        ...
    })-&gt;get;
</pre>
<p>Posts the content to the URL and returns the body and headers, like the function in AnyEvent::HTTP.</p> <h3>&quot;$ua-&gt;http_request($method, $url, %options)&quot;</h3>
<pre>    my $res = $ua-&gt;http_request('PUT' =&gt; 'http://example.com/api',
        headers =&gt; {
            'Accept' =&gt; 'text/json',
        },
        body    =&gt; '{token:&quot;my_json_token&quot;}',
    )-&gt;then(sub {
        my( $body, $headers ) = @_;
        ...
    })-&gt;get;
</pre>
<p>Posts the content to the URL and returns the body and headers, like the function in AnyEvent::HTTP.</p> <h2>SEE ALSO</h2>
<p>Future</p>
<p>AnyEvent::HTTP for the details of the API</p> <h2>REPOSITORY</h2>
<p>The public repository of this module is &lt;https://github.com/Corion/future-http&gt;.</p> <h2>SUPPORT</h2>
<p>The public support forum of this module is &lt;https://perlmonks.org/&gt;.</p> <h2>BUG TRACKER</h2>
<p>Please report bugs in this module via the RT CPAN bug queue at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Future-HTTP&gt; or via mail to future-http-Bugs@rt.cpan.org.</p> <h2>AUTHOR</h2>
<p>Max Maischein &quot;corion@cpan.org&quot;</p> <h2>COPYRIGHT (c)</h2>
<p>Copyright 2016-2024 by Max Maischein &quot;corion@cpan.org&quot;.</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
