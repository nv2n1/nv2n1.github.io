---
title: "Search::Elasticsearch::Client::8_0::Direct::Tasks(3)"
name: "search-elasticsearch-client-8_0-direct-tasks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-tasks/"
description: "Search::Elasticsearch::Client::8_0::Direct::Tasks – A client for accessing the Task Management API"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Tasks – A client for accessing the Task Management API</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>This module provides methods to access the Task Management API, such as listing tasks and cancelling tasks.</p>
<p>It does Search::Elasticsearch::Role::Client::Direct.</p> <h2>METHODS</h2> <h3>list()</h3>
<pre>    $response = $e-&gt;tasks-&gt;list(
        task_id =&gt; $task_id  # optional
    );
</pre>
<p>The list() method returns all running tasks or, if a &quot;task_id&quot; is specified, info about that task.</p>
<p>Query string parameters: <br/> &quot;actions&quot;, <br/> &quot;detailed&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;group_by&quot;, <br/> &quot;human&quot;, <br/> &quot;nodes&quot;, <br/> &quot;parent_task_id&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_completion&quot;</p>
<p>See the task management docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/tasks.html&gt; for more information.</p> <h3>get()</h3>
<pre>    $response = $e-&gt;tasks-&gt;get(
        task_id =&gt; $task_id  # required
    );
</pre>
<p>The get() method returns the task with the specified ID.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;wait_for_completion&quot;</p>
<p>See the task management docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/tasks.html&gt; for more information.</p> <h3>cancel()</h3>
<pre>    $response = $e-&gt;tasks-&gt;cancel(
        task_id =&gt; $task_id  # required
    );
</pre>
<p>The cancel() method attempts to cancel the specified &quot;task_id&quot; or multiple tasks.</p>
<p>Query string parameters: <br/> &quot;actions&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;nodes&quot;, <br/> &quot;parent_task_id&quot;, <br/> &quot;timeout&quot;</p>
<p>See the task management docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/tasks.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
