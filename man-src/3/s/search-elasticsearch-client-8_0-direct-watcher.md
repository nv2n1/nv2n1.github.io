---
title: "Search::Elasticsearch::Client::8_0::Direct::Watcher(3)"
name: "search-elasticsearch-client-8_0-direct-watcher"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-watcher/"
description: "Search::Elasticsearch::Client::8_0::Direct::Watcher – Plugin providing Watcher API for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Watcher – Plugin providing Watcher API for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;watcher-&gt;start();</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with a "watcher" namespace, to support the Watcher APIs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api.html&gt;.</p><h2>METHODS</h2>
<p>The full documentation for the Watcher feature is available here: &lt;https://www.elastic.co/guide/en/x-pack/current/xpack-alerting.html&gt;</p> <h3>put_watch()</h3>
<pre>    $response = $es-&gt;watcher-&gt;put_watch(
        id    =&gt; $watch_id,     # required
        body  =&gt; {...}
    );
</pre>
<p>The put_watch() method is used to register a new watcher or to update an existing watcher.</p>
<p>See the put_watch docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-put-watch.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;active&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;if_primary_term&quot;, <br/> &quot;if_seq_no&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;version&quot;</p> <h3>get_watch()</h3>
<pre>    $response = $es-&gt;watcher-&gt;get_watch(
        id    =&gt; $watch_id,     # required
    );
</pre>
<p>The get_watch() method is used to retrieve a watch by ID.</p>
<p>See the get_watch docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-get-watch.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>delete_watch()</h3>
<pre>    $response = $es-&gt;watcher-&gt;delete_watch(
        id    =&gt; $watch_id,     # required
    );
</pre>
<p>The delete_watch() method is used to delete a watch by ID.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;force&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the delete_watch docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-delete-watch.html&gt; for more information.</p> <h3>execute_watch()</h3>
<pre>    $response = $es-&gt;watcher-&gt;execute_watch(
        id    =&gt; $watch_id,     # optional
        body  =&gt; {...}          # optional
    );
</pre>
<p>The execute_watch() method forces the execution of a previously registered watch. Optional parameters may be passed in the &quot;body&quot;.</p>
<p>Query string parameters: <br/> &quot;debug&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the execute_watch docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-execute-watch.html&gt; for more information.</p> <h3>ack_watch()</h3>
<pre>    $response = $es-&gt;watcher-&gt;ack_watch(
        watch_id =&gt; $watch_id,                  # required
        action_id =&gt; $action_id | \@action_ids  # optional
    );
</pre>
<p>The ack_watch() method is used to manually throttle the execution of a watch.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the ack_watch docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-ack-watch.html&gt; for more information.</p> <h3>activate_watch()</h3>
<pre>    $response = $es-&gt;watcher-&gt;activate_watch(
        watch_id =&gt; $watch_id,                  # required
    );
</pre>
<p>The activate_watch() method is used to activate a deactive watch.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the activate_watch docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-activate-watch.html&gt; for more information.</p> <h3>deactivate_watch()</h3>
<pre>    $response = $es-&gt;watcher-&gt;deactivate_watch(
        watch_id =&gt; $watch_id,                  # required
    );
</pre>
<p>The deactivate_watch() method is used to deactivate an active watch.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the deactivate_watch docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-deactivate-watch.html&gt; for more information.</p> <h3>stats()</h3>
<pre>    $response = $es-&gt;watcher-&gt;stats(
        metric =&gt; $metric       # optional
    );
</pre>
<p>The stats() method returns information about the status of the watcher plugin.</p>
<p>See the stats docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-stats.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>stop()</h3>
<pre>    $response = $es-&gt;watcher-&gt;stop();
</pre>
<p>The stop() method stops the watcher service if it is running.</p>
<p>See the stop docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-stop.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>start()</h3>
<pre>    $response = $es-&gt;watcher-&gt;start();
</pre>
<p>The start() method starts the watcher service if it is not already running.</p>
<p>See the start docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-start.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>restart()</h3>
<pre>    $response = $es-&gt;watcher-&gt;restart();
</pre>
<p>The restart() method stops then starts the watcher service.</p>
<p>See the restart docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/watcher-api-restart.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
