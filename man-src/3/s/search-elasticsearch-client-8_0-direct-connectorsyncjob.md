---
title: "Search::Elasticsearch::Client::8_0::Direct::ConnectorSyncJob(3)"
name: "search-elasticsearch-client-8_0-direct-connectorsyncjob"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-connectorsyncjob/"
description: "Search::Elasticsearch::Client::8_0::Direct::ConnectorSyncJob – A client for create and manage Elastic sync jobs"
---

<p>Search::Elasticsearch::Client::8_0::Direct::ConnectorSyncJob – A client for create and manage Elastic sync jobs</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>The sync jobs API provides a convenient way to create and manage Elastic sync jobs in an internal index.</p>
<p>This API provides an alternative to relying solely on Kibana UI for sync job management.</p>
<p>The full documentation for Sync job feature is available here: &lt;https://www.elastic.co/guide/en/elasticsearch/reference/8.12/connector-apis.html#sync-job-apis&gt;</p>
<p>It does Search::Elasticsearch::Role::Client::Direct.</p> <h2>METHODS</h2> <h3>put()</h3>
<pre>    $response = $e-&gt;connector_sync_job-&gt;post(
        body =&gt; {
            id =&gt; &quot;connector-id&quot;,
            job_type =&gt; &quot;full&quot;,
            trigger_method =&gt; 'on_demand'
        }
    );
</pre>
<p>The post() method create a connector sync job.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
