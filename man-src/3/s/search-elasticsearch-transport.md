---
title: "Search::Elasticsearch::Transport(3)"
name: "search-elasticsearch-transport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-transport/"
description: "Search::Elasticsearch::Transport – Provides interface between the client class and the Elasticsearch cluster"
---

<p>Search::Elasticsearch::Transport – Provides interface between the client class and the Elasticsearch cluster</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>The Transport class manages the request cycle. It receives parsed requests from the (user-facing) client class, and tries to execute the request on a node in the cluster, retrying a request if necessary.</p>
<p>This class does Search::Elasticsearch::Role::Transport and Search::Elasticsearch::Role::Is_Sync.</p> <h2>CONFIGURATION</h2> <h3>&quot;send_get_body_as&quot;</h3>
<pre>    $e = Search::Elasticsearch-&gt;new(
        send_get_body_as =&gt; 'POST'
    );
</pre>
<p>Certain endpoints like &quot;<b>search()</b>&quot; in Search::Elasticsearch::Client::6_0::Direct default to using a &quot;GET&quot; method, even when they include a request body. Some proxy servers do not support &quot;GET&quot; requests with a body. To work around this, the &quot;send_get_body_as&quot; parameter accepts the following:</p>
<ul> <li>&quot;GET&quot; <p>The default. Request bodies are sent as &quot;GET&quot; requests.</p> </li> <li>&quot;POST&quot; <p>The method is changed to &quot;POST&quot; when a body is present.</p> </li> <li>&quot;source&quot; <p>The body is encoded as JSON and added to the query string as the &quot;source&quot; parameter. This has the advantage of still being a &quot;GET&quot; request (for those filtering on request method) but has the disadvantage of being restricted in size. The limit depends on the proxies between the client and Elasticsearch, but usually is around 4kB.</p> </li>
</ul> <h2>METHODS</h2> <h3>perform_request()</h3>
<p>Raw requests can be executed using the transport class as follows:</p>

<pre>    $result = $e-&gt;transport-&gt;perform_request(
        method =&gt; 'POST',
        path   =&gt; '/_search',
        qs     =&gt; { from =&gt; 0, size =&gt; 10 },
        body   =&gt; {
            query =&gt; {
                match =&gt; {
                    title =&gt; &quot;Elasticsearch clients&quot;
                }
            }
        }
    );
</pre>
<p>Other than the &quot;method&quot;, &quot;path&quot;, &quot;qs&quot; and &quot;body&quot; parameters, which should be self-explanatory, it also accepts:</p>
<dl> 
<dt>&quot;ignore&quot;</dt> 
<dd>The HTTP error codes which should be ignored instead of throwing an error, eg &quot;404 NOT FOUND&quot;:  <pre>    $result = $e-&gt;transport-&gt;perform_request(
        method =&gt; 'GET',
        path   =&gt; '/index/type/id'
        ignore =&gt; [404],
    );
    </pre> </dd> 
<dt>&quot;serialize&quot;</dt> 
<dd>Whether the &quot;body&quot; should be serialized in the standard way (as plain JSON) or using the special <i>bulk</i> format: &quot;std&quot; or &quot;bulk&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
