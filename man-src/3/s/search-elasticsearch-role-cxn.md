---
title: "Search::Elasticsearch::Role::Cxn(3)"
name: "search-elasticsearch-role-cxn"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-role-cxn/"
description: "Search::Elasticsearch::Role::Cxn – Provides common functionality to HTTP Cxn implementations"
---

<p>Search::Elasticsearch::Role::Cxn – Provides common functionality to HTTP Cxn implementations</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>Search::Elasticsearch::Role::Cxn provides common functionality to Cxn implementations. Cxn instances are created by a Search::Elasticsearch::Role::CxnPool implementation, using the Search::Elasticsearch::Cxn::Factory class.</p> <h2>CONFIGURATION</h2>
<p>The configuration options are as follows:</p> <h3>&quot;node&quot;</h3>
<p>A single &quot;node&quot; is passed to new() by the Search::Elasticsearch::Cxn::Factory class. It can either be a URI or a hash containing each part. For instance:</p>

<pre>    node =&gt; 'localhost';                    # equiv of 'http://localhost:80'
    node =&gt; 'localhost:9200';               # equiv of 'http://localhost:9200'
    node =&gt; 'http://localhost:9200';
    node =&gt; 'https://localhost';            # equiv of 'https://localhost:443'
    node =&gt; 'localhost/path';               # equiv of 'http://localhost:80/path'
    node =&gt; 'http://user:pass@localhost';   # equiv of 'http://localhost:80'
                                            # with userinfo =&gt; 'user:pass'
</pre>
<p>Alternatively, a &quot;node&quot; can be specified as a hash:</p>

<pre>    {
        scheme      =&gt; 'http',
        host        =&gt; 'search.domain.com',
        port        =&gt; '9200',
        path        =&gt; '/path',
        userinfo    =&gt; 'user:pass'
    }
</pre>
<p>Similarly, default values can be specified with &quot;port&quot;, &quot;path_prefix&quot;, &quot;userinfo&quot; and &quot;use_https&quot;:</p>

<pre>    $e = Search::Elasticsearch-&gt;new(
        port        =&gt; 9201,
        path_prefix =&gt; '/path',
        userinfo    =&gt; 'user:pass',
        use_https   =&gt; 1,
        nodes       =&gt; [ 'search1', 'search2' ]
    )
</pre> <h3>&quot;ssl_options&quot;</h3>
<p>By default, all backends that support HTTPS disable verification of the host they are connecting to. Use &quot;ssl_options&quot; to configure the type of verification that you would like the client to perform, or to configure the client to present its own certificate.</p>
<p>The values accepted by &quot;ssl_options&quot; depend on the &quot;Cxn&quot; class. See the documentation for the &quot;Cxn&quot; class that you are using.</p> <h3>&quot;max_content_length&quot;</h3>
<p>By default, Elasticsearch nodes accept a maximum post body of 100MB or &quot;104_857_600&quot; bytes. This client enforces that limit. The limit can be customised with the &quot;max_content_length&quot; parameter (specified in bytes).</p>
<p>If you're using the Search::Elasticsearch::CxnPool::Sniff module, then the &quot;max_content_length&quot; will be automatically retrieved from the live cluster, unless you specify a custom &quot;max_content_length&quot;:</p>

<pre>    # max_content_length retrieved from cluster
    $e = Search::Elasticsearch-&gt;new(
        cxn_pool =&gt; 'Sniff'
    );
    # max_content_length fixed at 10,000 bytes
    $e = Search::Elasticsearch-&gt;new(
        cxn_pool           =&gt; 'Sniff',
        max_content_length =&gt; 10_000
    );
</pre> <h3>&quot;gzip&quot;</h3>
<p>Enable Gzip compression of requests to and responses from Elasticsearch as follows:</p>

<pre>    $e = Search::Elasticsearch-&gt;new(
        gzip =&gt; 1
    );
</pre> <h3>&quot;deflate&quot;</h3>
<p>Enable Inflate/Deflate compression of requests to and responses from Elasticsearch as follows:</p>

<pre>    $e = Search::Elasticsearch-&gt;new(
        deflate =&gt; 1
    );
</pre>
<p><b>IMPORTANT:</b> The &quot;request_timeout&quot;, &quot;ping_timeout&quot;, &quot;sniff_timeout&quot;, and &quot;sniff_request_timeout&quot; parameters default to values that allow this module to function with low powered hardware and slow networks. When you use Elasticsearch in production, you will probably want to reduce these timeout parameters to values that suit your environment.</p>
<p>The configuration parameters are as follows:</p> <h3>&quot;request_timeout&quot;</h3>
<pre>    $e = Search::Elasticsearch-&gt;new(
        request_timeout =&gt; 30
    );
</pre>
<p>How long a normal request (ie not a ping or sniff request) should wait before throwing a &quot;Timeout&quot; error. Defaults to 30 seconds.</p>
<p><b>Note:</b> In production, no CRUD or search request should take 30 seconds to run, although admin tasks like upgrade(), optimize(), or snapshot create() may take much longer. A more reasonable value for production would be 10 seconds or lower.</p> <h3>&quot;ping_timeout&quot;</h3>
<pre>    $e = Search::Elasticsearch-&gt;new(
        ping_timeout =&gt; 2
    );
</pre>
<p>How long a ping request should wait before throwing a &quot;Timeout&quot; error. Defaults to 2 seconds. The Search::Elasticsearch::CxnPool::Static module pings nodes on first use, after any failure, and periodically to ensure that nodes are healthy. The &quot;ping_timeout&quot; should be long enough to allow nodes respond in time, but not so long that sick nodes cause delays. A reasonable value for use in production on reasonable hardware would be 0.3-1 seconds.</p> <h3>&quot;dead_timeout&quot;</h3>
<pre>    $e = Search::Elasticsearch-&gt;new(
        dead_timeout =&gt; 60
    );
</pre>
<p>How long a Cxn should be considered to be <i>dead</i> (not used to serve requests), before it is retried. The default is 60 seconds. This value is increased by powers of 2 for each time a request fails. In other words, the delay after each failure is as follows:</p>

<pre>    Failure     Delay
    1           60 * 1  = 60 seconds
    2           60 * 2  = 120 seconds
    3           60 * 4  = 240 seconds
    4           60 * 8  = 480 seconds
    5           60 * 16 = 960 seconds
</pre> <h3>&quot;max_dead_timeout&quot;</h3>
<pre>    $e = Search::Elasticsearch-&gt;new(
        max_dead_timeout =&gt; 3600
    );
</pre>
<p>The maximum delay that should be applied to a failed node. If the &quot;dead_timeout&quot; calculation results in a delay greater than &quot;max_dead_timeout&quot; (default &quot;3,600&quot; seconds) then the &quot;max_dead_timeout&quot; is used instead. In other words, dead nodes will be retried at least once every hour by default.</p> <h3>&quot;sniff_request_timeout&quot;</h3>
<pre>    $e = Search::Elasticsearch-&gt;new(
        sniff_request_timeout =&gt; 2
    );
</pre>
<p>How long a sniff request should wait before throwing a &quot;Timeout&quot; error. Defaults to 2 seconds. A reasonable value for production would be 0.5-2 seconds.</p> <h3>&quot;sniff_timeout&quot;</h3>
<pre>    $e = Search::Elasticsearch-&gt;new(
        sniff_timeout =&gt; 1
    );
</pre>
<p>How long the node being sniffed should wait for responses from other nodes before responding to the client. Defaults to 1 second. A reasonable value in production would be 0.3-1 seconds.</p>
<p><b>Note:</b> The &quot;sniff_timeout&quot; is distinct from the &quot;sniff_request_timeout&quot;. For example, let's say you have a cluster with 5 nodes, 2 of which are unhealthy (taking a long time to respond):</p>
<ul> <li>If you sniff an unhealthy node, the request will throw a &quot;Timeout&quot; error after &quot;sniff_request_timeout&quot; seconds.</li> <li>If you sniff a healthy node, it will gather responses from the other nodes, and give up after &quot;sniff_timeout&quot; seconds, returning just the information it has managed to gather from the healthy nodes.</li>
</ul>
<p><b>NOTE:</b> The &quot;sniff_request_timeout&quot; must be longer than the &quot;sniff_timeout&quot; to ensure that you get information about healthy nodes from the cluster.</p> <h3>&quot;handle_args&quot;</h3>
<p>Any default arguments which should be passed when creating a new instance of the class which handles the network transport, eg HTTP::Tiny.</p> <h3>&quot;default_qs_params&quot;</h3>
<pre>    $e = Search::Elasticsearch-&gt;new(
        default_qs_params =&gt; {
            session_key =&gt; 'my_session_key'
        }
    );
</pre>
<p>Any values passed to &quot;default_qs_params&quot; will be added to the query string of every request. Also see &quot;<b>default_headers()</b>&quot; in Search::Elasticsearch::Role::Cxn::HTTP.</p> <h2>METHODS</h2>
<p>None of the methods listed below are useful to the user. They are documented for those who are writing alternative implementations only.</p> <h3>scheme()</h3>
<pre>    $scheme = $cxn-&gt;scheme;
</pre>
<p>Returns the scheme of the connection, ie &quot;http&quot; or &quot;https&quot;.</p> <h3>is_https()</h3>
<pre>    $bool = $cxn-&gt;is_https;
</pre>
<p>Returns &quot;true&quot; or &quot;false&quot; depending on whether the &quot;/scheme()&quot; is &quot;https&quot; or not.</p> <h3>userinfo()</h3>
<pre>    $userinfo = $cxn-&gt;userinfo
</pre>
<p>Returns the username and password of the cxn, if any, eg &quot;user:pass&quot;. If &quot;userinfo&quot; is provided, then a Basic Authorization header is added to each request.</p> <h3>default_headers()</h3>
<pre>    $headers = $cxn-&gt;default_headers
</pre>
<p>The default headers that are passed with each request. This includes the &quot;Accept-Encoding&quot; header if &quot;/deflate&quot; is true, and the &quot;Authorization&quot; header if &quot;/userinfo&quot; has a value. Also see &quot;default_qs_params&quot; in Search::Elasticsearch::Role::Cxn.</p> <h3>max_content_length()</h3>
<pre>    $int = $cxn-&gt;max_content_length;
</pre>
<p>Returns the maximum length in bytes that the HTTP body can have.</p> <h3>build_uri()</h3>
<pre>    $uri = $cxn-&gt;build_uri({ path =&gt; '/_search', qs =&gt; { size =&gt; 10 }});
</pre>
<p>Returns the HTTP URI to use for a particular request, combining the passed in &quot;path&quot; parameter with any defined &quot;path_prefix&quot;, and adding the query-string parameters.</p> <h2>METHODS</h2>
<p>None of the methods listed below are useful to the user. They are documented for those who are writing alternative implementations only.</p> <h3>host()</h3>
<pre>    $host = $cxn-&gt;host;
</pre>
<p>The value of the &quot;host&quot; parameter, eg &quot;search.domain.com&quot;.</p> <h3>port()</h3>
<pre>    $port = $cxn-&gt;port;
</pre>
<p>The value of the &quot;port&quot; parameter, eg 9200.</p> <h3>uri()</h3>
<pre>    $uri = $cxn-&gt;uri;
</pre>
<p>A URI object representing the node, eg &quot;https://search.domain.com:9200/path&quot;.</p> <h3>is_dead()</h3>
<pre>    $bool = $cxn-&gt;is_dead
</pre>
<p>Is the current node marked as <i>dead</i>.</p> <h3>is_live()</h3>
<pre>    $bool = $cxn-&gt;is_live
</pre>
<p>Is the current node marked as <i>live</i>.</p> <h3>next_ping()</h3>
<pre>    $time = $cxn-&gt;next_ping($time)
</pre>
<p>Get/set the time for the next scheduled ping. If zero, no ping is scheduled and the cxn is considered to be alive. If -1, a ping is scheduled before the next use.</p> <h3>ping_failures()</h3>
<pre>    $num = $cxn-&gt;ping_failures($num)
</pre>
<p>The number of times that a cxn has been marked as dead.</p> <h3>mark_dead()</h3>
<pre>    $cxn-&gt;mark_dead
</pre>
<p>Mark the cxn as <i>dead</i>, set &quot;<b>next_ping()</b>&quot; and increment &quot;<b>ping_failures()</b>&quot;.</p> <h3>mark_live()</h3>
<p>Mark the cxn as <i>live</i>, set &quot;<b>next_ping()</b>&quot; and &quot;<b>ping_failures()</b>&quot; to zero.</p> <h3>force_ping()</h3>
<p>Set &quot;<b>next_ping()</b>&quot; to -1 (ie before next use) and &quot;<b>ping_failures()</b>&quot; to zero.</p> <h3>pings_ok()</h3>
<pre>    $bool = $cxn-&gt;pings_ok
</pre>
<p>Try to ping the node and call &quot;<b>mark_live()</b>&quot; or &quot;<b>mark_dead()</b>&quot; depending on the success or failure of the ping.</p> <h3>sniff()</h3>
<pre>    $response = $cxn-&gt;sniff;
</pre>
<p>Send a sniff request to the node and return the response.</p> <h3>process_response()</h3>
<pre>    ($code,$result) = $cxn-&gt;process_response($params, $code, $msg, $body );
</pre>
<p>Processes the response received from an Elasticsearch node and either returns the HTTP status code and the response body (deserialized from JSON) or throws an error of the appropriate type.</p>
<p>The $params are the original params passed to &quot;<b>perform_request()</b>&quot; in Search::Elasticsearch::Transport, the $code is the HTTP status code, the $msg is the error message returned by the backend library and the $body is the HTTP response body returned by Elasticsearch.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
