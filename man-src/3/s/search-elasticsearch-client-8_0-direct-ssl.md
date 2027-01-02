---
title: "Search::Elasticsearch::Client::8_0::Direct::SSL(3)"
name: "search-elasticsearch-client-8_0-direct-ssl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-ssl/"
description: "Search::Elasticsearch::Client::8_0::Direct::SSL – Plugin providing SSL for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::SSL – Plugin providing SSL for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;ssl-&gt;certificates()</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with an "ssl" namespace, to support the SSL APIs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-ssl.html&gt;.</p><h2>GENERAL METHODS</h2> <h3>certificates()</h3>
<pre>    $response = $es-&gt;ssl-&gt;certificates()
</pre>
<p>The certificates() method returns all the certificate information on a single node of Elasticsearch.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
