---
title: "Search::Elasticsearch::Client::1_0::Role::API(3)"
name: "search-elasticsearch-client-1_0-role-api"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-1_0-role-api/"
description: "Search::Elasticsearch::Client::1_0::Role::API – This class contains the spec for the Elasticsearch APIs"
---

<p>Search::Elasticsearch::Client::1_0::Role::API – This class contains the spec for the Elasticsearch APIs</p> <h2>VERSION</h2>
<p>version 6.81</p> <h2>DESCRIPTION</h2>
<p>All of the Elasticsearch APIs are defined in this role. The example given below is the definition for the &quot;<b>index()</b>&quot; in Search::Elasticsearch::Client::1_0::Direct method:</p>

<pre>    'index' =&gt; {
        body   =&gt; { required =&gt; 1 },
        doc    =&gt; &quot;docs-index_&quot;,
        method =&gt; &quot;POST&quot;,
        parts  =&gt; {
            id    =&gt; {},
            index =&gt; { required =&gt; 1 },
            type  =&gt; { required =&gt; 1 }
        },
        paths =&gt; [
            [   { id =&gt; 2, index =&gt; 0, type =&gt; 1 }, &quot;{index}&quot;,
                &quot;{type}&quot;, &quot;{id}&quot;
            ],
            [ { index =&gt; 0, type =&gt; 1 }, &quot;{index}&quot;, &quot;{type}&quot; ],
        ],
        qs =&gt; {
            filter_path            =&gt; &quot;list&quot;,
            op_type                =&gt; &quot;enum&quot;,
            parent                 =&gt; &quot;string&quot;,
            pipeline               =&gt; &quot;string&quot;,
            refresh                =&gt; &quot;enum&quot;,
            routing                =&gt; &quot;string&quot;,
            timeout                =&gt; &quot;time&quot;,
            timestamp              =&gt; &quot;time&quot;,
            ttl                    =&gt; &quot;time&quot;,
            version                =&gt; &quot;number&quot;,
            version_type           =&gt; &quot;enum&quot;,
            wait_for_active_shards =&gt; &quot;string&quot;,
        },
    },
</pre>
<p>These definitions can be used by different Search::Elasticsearch::Role::Client implementations to provide distinct user interfaces.</p> <h2>METHODS</h2> <h3>&quot;api()&quot;</h3>
<pre>    $defn = $api-&gt;api($name);
</pre>
<p>The only method in this class is the &quot;api()&quot; method which takes the name of the <i>action</i> and returns its definition. Actions in the &quot;indices&quot; or &quot;cluster&quot; namespace use the namespace as a prefix, eg:</p>

<pre>    $defn = $e-&gt;api('indices.create');
    $defn = $e-&gt;api('cluster.node_stats');
</pre> <h2>SEE ALSO</h2>
<ul> <li>Search::Elasticsearch::Role::API</li> <li>Search::Elasticsearch::Client::1_0::Direct</li>
</ul> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
