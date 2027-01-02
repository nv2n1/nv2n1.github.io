---
title: "Search::Elasticsearch::Client::8_0::Direct::XPack(3)"
name: "search-elasticsearch-client-8_0-direct-xpack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-xpack/"
description: "Search::Elasticsearch::Client::8_0::Direct::XPack – Plugin providing XPack APIs for Search::Elasticsearch v8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::XPack – Plugin providing XPack APIs for Search::Elasticsearch v8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;xpack-&gt;info();</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with a "xpack" namespace.</p><h2>METHODS</h2> <h3>info()</h3>
<pre>    my $response = $es-&gt;xpack-&gt;info();
</pre>
<p>Provides general information about the installed X-Pack features.</p>
<p>See the info &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/info-api.html&gt; for more information.</p> <h3>usage()</h3>
<pre>    my $response = $es-&gt;xpack-&gt;usage();
</pre>
<p>Provides usage information about the installed X-Pack features.</p>
<p>See the usage &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/usage-api.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
