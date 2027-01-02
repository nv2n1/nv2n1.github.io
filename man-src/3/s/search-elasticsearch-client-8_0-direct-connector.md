---
title: "Search::Elasticsearch::Client::8_0::Direct::Connector(3)"
name: "search-elasticsearch-client-8_0-direct-connector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-connector/"
description: "Search::Elasticsearch::Client::8_0::Direct::Connector – A client for create and manage Elastic connectors"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Connector – A client for create and manage Elastic connectors</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>The connector and sync jobs API provides a convenient way to create and manage Elastic connectors and sync jobs in an internal index.</p>
<p>This API provides an alternative to relying solely on Kibana UI for connector and sync job management. The API comes with a set of validations and assertions to ensure that the state representation in the internal index remains valid.</p>
<p>The full documentation for Eql feature is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/master/connector-apis.html&gt;</p>
<p>It does Search::Elasticsearch::Role::Client::Direct.</p> <h2>METHODS</h2> <h3>put()</h3>
<pre>    $response = $e-&gt;connector-&gt;put(
        connector_id =&gt; &quot;my-connector&quot;,
        body =&gt; {
            index_name =&gt; &quot;search-google-drive&quot;,
            name =&gt; &quot;My Connector&quot;,
            service_type =&gt; &quot;google_drive&quot;
        }
    );
</pre>
<p>The put() method create a connector.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
