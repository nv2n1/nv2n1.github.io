---
title: "Search::Elasticsearch::Client::8_0::Role::API(3)"
name: "search-elasticsearch-client-8_0-role-api"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-role-api/"
description: "Search::Elasticsearch::Client::8_0::Role::API – This class contains the spec for the Elasticsearch APIs"
---

<p>Search::Elasticsearch::Client::8_0::Role::API – This class contains the spec for the Elasticsearch APIs</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>All of the Elasticsearch APIs are defined in this role. The example given below is the definition for the &quot;<b>index()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct method:</p>

<pre>    'index' =&gt; {
        body   =&gt; { required =&gt; 1 },
        doc    =&gt; &quot;docs-index_&quot;,
        method =&gt; &quot;POST&quot;,
        parts  =&gt; { id =&gt; {}, index =&gt; {}, type =&gt; {} },
        paths  =&gt; [
            [   { id =&gt; 2, index =&gt; 0, type =&gt; 1 }, &quot;{index}&quot;,
                &quot;{type}&quot;,                           &quot;{id}&quot;
            ],
            [ { id    =&gt; 2, index =&gt; 0 }, &quot;{index}&quot;, &quot;_doc&quot;, &quot;{id}&quot; ],
            [ { index =&gt; 0, type  =&gt; 1 }, &quot;{index}&quot;, &quot;{type}&quot; ],
            [ { index =&gt; 0 }, &quot;{index}&quot;, &quot;_doc&quot; ],
        ],
        qs =&gt; {
            error_trace            =&gt; &quot;boolean&quot;,
            filter_path            =&gt; &quot;list&quot;,
            human                  =&gt; &quot;boolean&quot;,
            if_primary_term        =&gt; &quot;number&quot;,
            if_seq_no              =&gt; &quot;number&quot;,
            op_type                =&gt; &quot;enum&quot;,
            pipeline               =&gt; &quot;string&quot;,
            refresh                =&gt; &quot;enum&quot;,
            require_alias          =&gt; &quot;boolean&quot;,
            routing                =&gt; &quot;string&quot;,
            timeout                =&gt; &quot;time&quot;,
            version                =&gt; &quot;number&quot;,
            version_type           =&gt; &quot;enum&quot;,
            wait_for_active_shards =&gt; &quot;string&quot;,
        },
    }
</pre>
<p>These definitions can be used by different Search::Elasticsearch::Role::Client implementations to provide distinct user interfaces.</p> <h2>METHODS</h2> <h3>api()</h3>
<pre>    $defn = $api-&gt;api($name);
</pre>
<p>The only method in this class is the api() method which takes the name of the <i>action</i> and returns its definition. Actions in the &quot;indices&quot; or &quot;cluster&quot; namespace use the namespace as a prefix, eg:</p>

<pre>    $defn = $e-&gt;api('indices.create');
    $defn = $e-&gt;api('cluster.node_stats');
</pre> <h2>SEE ALSO</h2>
<ul> <li>Search::Elasticsearch::Role::API</li> <li>Search::Elasticsearch::Client::8_0::Direct</li>
</ul> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
