---
title: "Search::Elasticsearch(3)"
name: "search-elasticsearch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch/"
description: "Search::Elasticsearch – The official client for Elasticsearch"
---

<p>Search::Elasticsearch – The official client for Elasticsearch</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    use Search::Elasticsearch;
    # Connect to localhost:9200:
    my $e = Search::Elasticsearch-&gt;new();
    # Round-robin between two nodes:
    my $e = Search::Elasticsearch-&gt;new(
        nodes =&gt; [
            'search1:9200',
            'search2:9200'
        ]
    );
    # Connect to cluster at search1:9200, sniff all nodes and round-robin between them:
    my $e = Search::Elasticsearch-&gt;new(
        nodes    =&gt; 'search1:9200',
        cxn_pool =&gt; 'Sniff'
    );
    # Index a document:
    $e-&gt;index(
        index   =&gt; 'my_app',
        type    =&gt; 'blog_post',
        id      =&gt; 1,
        body    =&gt; {
            title   =&gt; 'Elasticsearch clients',
            content =&gt; 'Interesting content...',
            date    =&gt; '2013-09-24'
        }
    );
    # Get the document:
    my $doc = $e-&gt;get(
        index   =&gt; 'my_app',
        type    =&gt; 'blog_post',
        id      =&gt; 1
    );
    # Search:
    my $results = $e-&gt;search(
        index =&gt; 'my_app',
        body  =&gt; {
            query =&gt; {
                match =&gt; { title =&gt; 'elasticsearch' }
            }
        }
    );
    # Cluster requests:
    $info        = $e-&gt;cluster-&gt;info;
    $health      = $e-&gt;cluster-&gt;health;
    $node_stats  = $e-&gt;cluster-&gt;node_stats;
    # Index requests:
    $e-&gt;indices-&gt;create(index=&gt;'my_index');
    $e-&gt;indices-&gt;delete(index=&gt;'my_index');</code></pre><h2>DESCRIPTION</h2>
<p>Search::Elasticsearch is the official Perl client for Elasticsearch, supported by elastic.co &lt;http://elastic.co&gt;. Elasticsearch itself is a flexible and powerful open source, distributed real-time search and analytics engine for the cloud. You can read more about it on elastic.co &lt;http://www.elastic.co&gt;.</p> <h2>PREVIOUS VERSIONS OF ELASTICSEARCH</h2>
<p>This version of the client supports the Elasticsearch 7.0 branch, which is not backwards compatible with earlier branches.</p>
<p>If you need to talk to a version of Elasticsearch before 7.0.0, please install one of the following packages:</p>
<ul> <li>Search::Elasticsearch::Client::6_0</li> <li>Search::Elasticsearch::Client::5_0</li> <li>Search::Elasticsearch::Client::2_0</li> <li>Search::Elasticsearch::Client::1_0</li> <li>Search::Elasticsearch::Client::0_90</li>
</ul> <h3>Motivation</h3>
<p><i>The greatest deception men suffer is from their own opinions.</i></p><p>Leonardo da Vinci</p> <p>All of us have opinions, especially when it comes to designing APIs. Unfortunately, the opinions of programmers seldom coincide. The intention of this client, and of the officially supported clients available for other languages, is to provide robust support for the full native Elasticsearch API with as few opinions as possible: you should be able to read the Elasticsearch reference documentation &lt;http://www.elastic.co/guide&gt; and understand how to use this client, or any of the other official clients.</p>
<p>Should you decide that you want to customize the API, then this client provides the basis for your code. It does the hard stuff for you, allowing you to build on top of it.</p> <h3>Features</h3>
<p>This client provides:</p>
<ul> <li>Full support for all Elasticsearch APIs</li> <li>HTTP backend (for an async backend using Promises, see Search::Elasticsearch::Async)</li> <li>Robust networking support which handles load balancing, failure detection and failover</li> <li>Good defaults</li> <li>Helper utilities for more complex operations, such as bulk indexing, and scrolled searches</li> <li>Logging support via Log::Any</li> <li>Compatibility with the official clients for Python, Ruby, PHP, and Javascript</li> <li>Easy extensibility</li>
</ul> <h2>INSTALLING ELASTICSEARCH</h2>
<p>You can download the latest version of Elasticsearch from &lt;http://www.elastic.co/download&gt;. See the installation instructions &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/setup.html&gt; for details. You will need to have a recent version of Java installed, preferably the Java v8 from Sun.</p> <h2>CREATING A NEW INSTANCE</h2>
<p>The &quot;<b>new()</b>&quot; method returns a new client which can be used to run requests against the Elasticsearch cluster.</p>

<pre>    use Search::Elasticsearch;
    my $e = Search::Elasticsearch-&gt;new( %params );
</pre>
<p>The most important arguments to &quot;<b>new()</b>&quot; are the following:</p> <h3>&quot;nodes&quot;</h3>
<p>The &quot;nodes&quot; parameter tells the client which Elasticsearch nodes it should talk to. It can be a single node, multiples nodes or, if not specified, will default to &quot;localhost:9200&quot;:</p>

<pre>    # default: localhost:9200
    $e = Search::Elasticsearch-&gt;new();
    # single
    $e = Search::Elasticsearch-&gt;new( nodes =&gt; 'search_1:9200');
    # multiple
    $e = Search::Elasticsearch-&gt;new(
        nodes =&gt; [
            'search_1:9200',
            'search_2:9200'
        ]
    );
</pre>
<p>Each &quot;node&quot; can be a URL including a scheme, host, port, path and userinfo (for authentication). For instance, this would be a valid node:</p>

<pre>    https://username:password@search.domain.com:443/prefix/path
</pre>
<p>See &quot;node&quot; in Search::Elasticsearch::Role::Cxn for more on node specification.</p> <h3>&quot;cxn_pool&quot;</h3>
<p>The CxnPool modules manage connections to nodes in the Elasticsearch cluster. They handle the load balancing between nodes and failover when nodes fail. Which &quot;CxnPool&quot; you should use depends on where your cluster is. There are three choices:</p>
<ul> <li>&quot;Static&quot;  <pre>    $e = Search::Elasticsearch-&gt;new(
        cxn_pool =&gt; 'Static'     # default
        nodes    =&gt; [
            'search1.domain.com:9200',
            'search2.domain.com:9200'
        ],
    );
    </pre> <p>The Static connection pool, which is the default, should be used when you don't have direct access to the Elasticsearch cluster, eg when you are accessing the cluster through a proxy. See Search::Elasticsearch::CxnPool::Static for more.</p> </li> <li>&quot;Sniff&quot;  <pre>    $e = Search::Elasticsearch-&gt;new(
        cxn_pool =&gt; 'Sniff',
        nodes    =&gt; [
            'search1:9200',
            'search2:9200'
        ],
    );
    </pre> <p>The Sniff connection pool should be used when you <b>do</b> have direct access to the Elasticsearch cluster, eg when your web servers and Elasticsearch servers are on the same network. The nodes that you specify are used to <i>discover</i> the cluster, which is then <i>sniffed</i> to find the current list of live nodes that the cluster knows about. See Search::Elasticsearch::CxnPool::Sniff.</p> </li> <li>&quot;Static::NoPing&quot;  <pre>    $e = Search::Elasticsearch-&gt;new(
        cxn_pool =&gt; 'Static::NoPing'
        nodes    =&gt; [
            'proxy1.domain.com:80',
            'proxy2.domain.com:80'
        ],
    );
    </pre> <p>The Static::NoPing connection pool should be used when your access to a remote cluster is so limited that you cannot ping individual nodes with a &quot;HEAD /&quot; request.</p> <p>See Search::Elasticsearch::CxnPool::Static::NoPing for more.</p> </li>
</ul> <h3>&quot;trace_to&quot;</h3>
<p>For debugging purposes, it is useful to be able to dump the actual HTTP requests which are sent to the cluster, and the response that is received. This can be enabled with the &quot;trace_to&quot; parameter, as follows:</p>

<pre>    # To STDERR
    $e = Search::Elasticsearch-&gt;new(
        trace_to =&gt; 'Stderr'
    );
    # To a file
    $e = Search::Elasticsearch-&gt;new(
        trace_to =&gt; ['File','/path/to/filename']
    );
</pre>
<p>Logging is handled by Log::Any. See Search::Elasticsearch::Logger::LogAny for more information.</p> <h3>Other</h3>
<p>Other arguments are explained in the respective module docs.</p> <h2>RUNNING REQUESTS</h2>
<p>When you create a new instance of Search::Elasticsearch, it returns a client object, which can be used for running requests.</p>

<pre>    use Search::Elasticsearch;
    my $e = Search::Elasticsearch-&gt;new( %params );
    # create an index
    $e-&gt;indices-&gt;create( index =&gt; 'my_index' );
    # index a document
    $e-&gt;index(
        index   =&gt; 'my_index',
        type    =&gt; 'blog_post',
        id      =&gt; 1,
        body    =&gt; {
            title   =&gt; 'Elasticsearch clients',
            content =&gt; 'Interesting content...',
            date    =&gt; '2013-09-24'
        }
    );
</pre>
<p>See Search::Elasticsearch::Client::6_0::Direct for more details about the requests that can be run.</p> <h2>MODULES</h2>
<p>Each chunk of functionality is handled by a different module, which can be specified in the call to <b>new()</b> as shown in cxn_pool above. For instance, the following will use the Search::Elasticsearch::CxnPool::Sniff module for the connection pool.</p>

<pre>    $e = Search::Elasticsearch-&gt;new(
        cxn_pool =&gt; 'Sniff'
    );
</pre>
<p>Custom modules can be named with the appropriate prefix, eg &quot;Search::Elasticsearch::CxnPool::&quot;, or by prefixing the full class name with &quot;+&quot;:</p>

<pre>    $e = Search::Elasticsearch-&gt;new(
        cxn_pool =&gt; '+My::Custom::CxnClass'
    );
</pre>
<p>The modules that you can override are specified with the following arguments to &quot;<b>new()</b>&quot;:</p> <h3>&quot;client&quot;</h3>
<p>The class to use for the client functionality, which provides methods that can be called to execute requests, such as search(), index() or delete(). The client parses the user's requests and passes them to the &quot;transport&quot; class to be executed.</p>
<p>The default version of the client is &quot;7_0::Direct&quot;, which can be explicitly specified as follows:</p>

<pre>    $e = Search::Elasticsearch-&gt;new(
        client =&gt; '7_0::Direct'
    );
</pre> <h3>&quot;transport&quot;</h3>
<p>The Transport class accepts a parsed request from the &quot;client&quot; class, fetches a &quot;cxn&quot; from its &quot;cxn_pool&quot; and tries to execute the request, retrying after failure where appropriate. See:</p>
<dl> 
<dt>•</dt> 
<dd>Search::Elasticsearch::Transport</dd>
</dl> <h3>&quot;cxn&quot;</h3>
<p>The class which handles raw requests to Elasticsearch nodes. See:</p>
<ul> <li>Search::Elasticsearch::Cxn::HTTPTiny (default)</li> <li>Search::Elasticsearch::Cxn::LWP</li> <li>Search::Elasticsearch::Cxn::NetCurl</li>
</ul> <h3>&quot;cxn_factory&quot;</h3>
<p>The class which the &quot;cxn_pool&quot; uses to create new &quot;cxn&quot; objects. See:</p>
<dl> 
<dt>•</dt> 
<dd>Search::Elasticsearch::Cxn::Factory</dd>
</dl> <h3>&quot;cxn_pool&quot; (2)</h3>
<p>The class to use for the connection pool functionality. It calls the &quot;cxn_factory&quot; class to create new &quot;cxn&quot; objects when appropriate. See:</p>
<ul> <li>Search::Elasticsearch::CxnPool::Static (default)</li> <li>Search::Elasticsearch::CxnPool::Sniff</li> <li>Search::Elasticsearch::CxnPool::Static::NoPing</li>
</ul> <h3>&quot;logger&quot;</h3>
<p>The class to use for logging events and tracing HTTP requests/responses. See:</p>
<dl> 
<dt>•</dt> 
<dd>Search::Elasticsearch::Logger::LogAny</dd>
</dl> <h3>&quot;serializer&quot;</h3>
<p>The class to use for serializing request bodies and deserializing response bodies. See:</p>
<ul> <li>Search::Elasticsearch::Serializer::JSON (default)</li> <li>Search::Elasticsearch::Serializer::JSON::Cpanel</li> <li>Search::Elasticsearch::Serializer::JSON::XS</li> <li>Search::Elasticsearch::Serializer::JSON::PP</li>
</ul> <h2>BUGS</h2>
<p>This is a stable API but this implementation is new. Watch this space for new releases.</p>
<p>If you have any suggestions for improvements, or find any bugs, please report them to &lt;http://github.com/elasticsearch/elasticsearch-perl/issues&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Search::Elasticsearch
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub <p>&lt;http://github.com/elasticsearch/elasticsearch-perl&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Search::Elasticsearch&gt;</p> </li> <li>Search MetaCPAN <p>&lt;https://metacpan.org/module/Search::Elasticsearch&gt;</p> </li> <li>IRC <p>The #elasticsearch &lt;irc://irc.freenode.net/elasticsearch&gt; channel on &quot;irc.freenode.net&quot;.</p> </li> <li>Mailing list <p>The main Elasticsearch mailing list &lt;http://discuss.elastic.co&gt;.</p> </li>
</ul> <h2>TEST SUITE</h2>
<p>The full test suite requires a live Elasticsearch node to run, and should be run as :</p>

<pre>    perl Makefile.PL
    ES=localhost:9200 make test
</pre>
<p><b>TESTS RUN IN THIS WAY ARE DESTRUCTIVE! DO NOT RUN AGAINST A CLUSTER WITH</b> <b>DATA YOU WANT TO KEEP!</b></p>
<p>You can change the Cxn class which is used by setting the &quot;ES_CXN&quot; environment variable:</p>

<pre>    ES_CXN=NetCurl ES=localhost:9200 make test
</pre> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
