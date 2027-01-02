---
title: "Search::Elasticsearch::Cxn::HTTPTiny(3)"
name: "search-elasticsearch-cxn-httptiny"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-cxn-httptiny/"
description: "Search::Elasticsearch::Cxn::HTTPTiny – A Cxn implementation which uses HTTP::Tiny"
---

<p>Search::Elasticsearch::Cxn::HTTPTiny – A Cxn implementation which uses HTTP::Tiny</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>Provides the default HTTP Cxn class and is based on HTTP::Tiny. The HTTP::Tiny backend is fast, uses pure Perl, support proxies and https and provides persistent connections.</p>
<p>This class does Search::Elasticsearch::Role::Cxn, whose documentation provides more information, and Search::Elasticsearch::Role::Is_Sync.</p> <h2>CONFIGURATION</h2> <h3>Inherited configuration</h3>
<p>From Search::Elasticsearch::Role::Cxn</p>
<ul> <li>node</li> <li>max_content_length</li> <li>deflate</li> <li>deflate</li> <li>request_timeout</li> <li>ping_timeout</li> <li>dead_timeout</li> <li>max_dead_timeout</li> <li>sniff_request_timeout</li> <li>sniff_timeout</li> <li>handle_args</li> <li>handle_args</li>
</ul> <h2>SSL/TLS</h2>
<p>Search::Elasticsearch::Cxn::HTTPTiny uses IO::Socket::SSL to support HTTPS. By default, no validation of the remote host is performed.</p>
<p>This behaviour can be changed by passing the &quot;ssl_options&quot; parameter with any options accepted by IO::Socket::SSL. For instance, to check that the remote host has a trusted certificate, and to avoid man-in-the-middle attacks, you could do the following:</p>

<pre>    use Search::Elasticsearch;
    use IO::Socket::SSL;
    my $es = Search::Elasticsearch-&gt;new(
        nodes =&gt; [
            &quot;https://node1.mydomain.com:9200&quot;,
            &quot;https://node2.mydomain.com:9200&quot;,
        ],
        ssl_options =&gt; {
            SSL_verify_mode     =&gt; SSL_VERIFY_PEER,
            SSL_ca_file         =&gt; '/path/to/cacert.pem'
        }
    );
</pre>
<p>If the remote server cannot be verified, an Search::Elasticsearch::Error will be thrown.</p>
<p>If you want your client to present its own certificate to the remote server, then use:</p>

<pre>    use Search::Elasticsearch;
    use IO::Socket::SSL;
    my $es = Search::Elasticsearch-&gt;new(
        nodes =&gt; [
            &quot;https://node1.mydomain.com:9200&quot;,
            &quot;https://node2.mydomain.com:9200&quot;,
        ],
        ssl_options =&gt; {
            SSL_verify_mode     =&gt; SSL_VERIFY_PEER,
            SSL_use_cert        =&gt; 1,
            SSL_ca_file         =&gt; '/path/to/cacert.pem',
            SSL_cert_file       =&gt; '/path/to/client.pem',
            SSL_key_file        =&gt; '/path/to/client.pem',
        }
    );
</pre> <h2>METHODS</h2> <h3>perform_request()</h3>
<pre>    ($status,$body) = $self-&gt;perform_request({
        # required
        method      =&gt; 'GET|HEAD|POST|PUT|DELETE',
        path        =&gt; '/path/of/request',
        qs          =&gt; \%query_string_params,
        # optional
        data        =&gt; $body_as_string,
        mime_type   =&gt; 'application/json',
        timeout     =&gt; $timeout
    });
</pre>
<p>Sends the request to the associated Elasticsearch node and returns a $status code and the decoded response $body, or throws an error if the request failed.</p> <h3>Inherited methods</h3>
<p>From Search::Elasticsearch::Role::Cxn</p>
<ul> <li><b>scheme()</b></li> <li><b>is_https()</b></li> <li><b>userinfo()</b></li> <li><b>default_headers()</b></li> <li><b>max_content_length()</b></li> <li><b>build_uri()</b></li> <li><b>host()</b></li> <li><b>port()</b></li> <li><b>uri()</b></li> <li><b>is_dead()</b></li> <li><b>is_live()</b></li> <li><b>next_ping()</b></li> <li><b>ping_failures()</b></li> <li><b>mark_dead()</b></li> <li><b>mark_live()</b></li> <li><b>force_ping()</b></li> <li><b>pings_ok()</b></li> <li><b>sniff()</b></li> <li><b>process_response()</b></li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Search::Elasticsearch::Role::Cxn</li> <li>Search::Elasticsearch::Cxn::LWP</li> <li>Search::Elasticsearch::Cxn::NetCurl</li>
</ul> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
