---
title: "Search::Elasticsearch::TestServer(3)"
name: "search-elasticsearch-testserver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-testserver/"
description: "Search::Elasticsearch::TestServer – A helper class to launch Elasticsearch nodes"
---

<p>Search::Elasticsearch::TestServer – A helper class to launch Elasticsearch nodes</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    use Search::Elasticsearch;
    use Search::Elasticsearch::TestServer;
    my $server = Search::Elasticsearch::TestServer-&gt;new(
        es_home    =&gt; '/path/to/elasticsearch',  # defaults to $ENV{ES_HOME}
        es_version =&gt; '6_0'                      # defaults to $ENV{ES_VERSION}
    );
    my $nodes = $server-&gt;start;
    my $es    = Search::Elasticsearch-&gt;new( nodes =&gt; $nodes );
    # run tests
    $server-&gt;shutdown;</code></pre><h2>DESCRIPTION</h2>
<p>The Search::Elasticsearch::TestServer class can be used to launch one or more instances of Elasticsearch for testing purposes. The nodes will be shutdown automatically.</p> <h2>METHODS</h2> <h3>new()</h3>
<pre>    my $server = Search::Elasticsearch::TestServer-&gt;new(
        es_home    =&gt; '/path/to/elasticsearch',
        es_version =&gt; '6_0',
        instances =&gt; 1,
        http_port =&gt; 9600,
        es_port   =&gt; 9700,
        conf      =&gt; ['attr.foo=bar'],
    );
</pre>
<p>Params:</p>
<ul> <li>&quot;es_home&quot; <p>Required. Must point to the Elasticsearch home directory, which contains &quot;./bin/elasticsearch&quot;. Defaults to $ENV{ES_HOME}</p> </li> <li>&quot;es_version&quot; <p>Required. Accepts a version of the client, eg `6_0`, `5_0`, `2_0`, `1_0`, `0_90`. Defaults to $ENV{ES_VERSION}.</p> </li> <li>&quot;instances&quot; <p>The number of nodes to start. Defaults to 1</p> </li> <li>&quot;http_port&quot; <p>The port to use for HTTP. If multiple instances are started, the &quot;http_port&quot; will be incremented for each subsequent instance. Defaults to 9600.</p> </li> <li>&quot;es_port&quot; <p>The port to use for Elasticsearch's internal transport. If multiple instances are started, the &quot;es_port&quot; will be incremented for each subsequent instance. Defaults to 9700</p> </li> <li>&quot;conf&quot; <p>An array containing any extra startup options that should be passed to Elasticsearch.</p> </li>
</ul> <h2>start()</h2>
<pre>    $nodes = $server-&gt;start;
</pre>
<p>Starts the required instances and returns an array ref containing the IP and port of each node, suitable for passing to &quot;<b>new()</b>&quot; in Search::Elasticsearch:</p>

<pre>    $es = Search::Elasticsearch-&gt;new( nodes =&gt; $nodes );
</pre> <h2>shutdown()</h2>
<pre>    $server-&gt;shutdown;
</pre>
<p>Kills the running instances. This will be called automatically when $server goes out of scope or if the program receives a &quot;SIGINT&quot;.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
