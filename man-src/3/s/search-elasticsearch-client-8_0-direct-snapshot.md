---
title: "Search::Elasticsearch::Client::8_0::Direct::Snapshot(3)"
name: "search-elasticsearch-client-8_0-direct-snapshot"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-snapshot/"
description: "Search::Elasticsearch::Client::8_0::Direct::Snapshot – A client for managing snapshot/restore"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Snapshot – A client for managing snapshot/restore</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>This module provides methods to manage snapshot/restore, or backups. It can create, get and delete configured backup repositories, and create, get, delete and restore snapshots of your cluster or indices.</p>
<p>It does Search::Elasticsearch::Role::Client::Direct.</p> <h2>METHODS</h2> <h3>create_repository()</h3>
<pre>    $e-&gt;snapshot-&gt;create_repository(
        repository  =&gt; 'repository',        # required
        body        =&gt; { defn }             # required
    );
</pre>
<p>Create a repository for backups.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;verify&quot;</p>
<p>See the &quot;snapshot/restore docs&quot; &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-snapshot.html&gt; for more information.</p> <h3>get_repository()</h3>
<pre>    $e-&gt;snapshot-&gt;get_repository(
        repository  =&gt; 'repository' | \@repositories    # optional
    );
</pre>
<p>Retrieve existing repositories.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the &quot;snapshot/restore docs&quot; &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-snapshot.html&gt; for more information.</p> <h3>verify_repository()</h3>
<pre>    $e-&gt;snapshot-&gt;verify_repository(
        repository  =&gt; 'repository' # required
    );
</pre>
<p>Verify existing repository.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the &quot;snapshot/restore docs&quot; &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-snapshot.html&gt; for more information.</p> <h3>delete_repository()</h3>
<pre>    $e-&gt;snapshot-&gt;delete_repository(
        repository  =&gt; 'repository' | \@repositories    # required
    );
</pre>
<p>Delete repositories by name.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the &quot;snapshot/restore docs&quot; &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-snapshot.html&gt; for more information.</p> <h3>create()</h3>
<pre>    $e-&gt;snapshot-&gt;create(
        repository  =&gt; 'repository',     # required
        snapshot    =&gt; 'snapshot',       # required,
        body        =&gt; { snapshot defn } # optional
    );
</pre>
<p>Create a snapshot of the whole cluster or individual indices in the named repository.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;wait_for_completion&quot;</p> <h3>get()</h3>
<pre>    $e-&gt;snapshot-&gt;get(
        repository  =&gt; 'repository'                   # required
        snapshot    =&gt; 'snapshot'   | \@snapshots     # required
    );
</pre>
<p>Retrieve snapshots in the named repository.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;verbose&quot;</p>
<p>See the &quot;snapshot/restore docs&quot; &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-snapshot.html&gt; for more information.</p> <h3>delete()</h3>
<pre>    $e-&gt;snapshot-&gt;delete(
        repository  =&gt; 'repository',              # required
        snapshot    =&gt; 'snapshot'                 # required
    );
</pre>
<p>Delete snapshot in the named repository.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the &quot;snapshot/restore docs&quot; &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-snapshot.html&gt; for more information.</p> <h3>restore()</h3>
<pre>    $e-&gt;snapshot-&gt;restore(
        repository  =&gt; 'repository',              # required
        snapshot    =&gt; 'snapshot'                 # required
        body        =&gt; { what to restore }        # optional
    );
</pre>
<p>Restore a named snapshot.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;wait_for_completion&quot;</p>
<p>See the &quot;snapshot/restore docs&quot; &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-snapshot.html&gt; for more information.</p> <h3>status()</h3>
<pre>    $result = $e-&gt;snapshot-&gt;status(
        repository  =&gt; 'repository',              # optional
        snapshot    =&gt; 'snapshot' | \@snapshots   # optional
    );
</pre>
<p>Returns status information about the specified snapshots.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the &quot;snapshot/restore docs&quot; &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-snapshot.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
