---
title: "Search::Elasticsearch::Role::Client::Direct(3)"
name: "search-elasticsearch-role-client-direct"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-role-client-direct/"
description: "Search::Elasticsearch::Role::Client::Direct – Request parsing for Direct clients"
---

<p>Search::Elasticsearch::Role::Client::Direct – Request parsing for Direct clients</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>This role provides the single parse_request() method for classes which need to parse an API definition from Search::Elasticsearch::Role::API and convert it into a request which can be passed to &quot;<b>perform_request()</b>&quot; in Search::Elasticsearch::Transport.</p> <h2>METHODS</h2> <h3>perform_request()</h3>
<pre>    $request = $client-&gt;parse_request(\%defn,\%params);
</pre>
<p>The %defn is a definition returned by &quot;<b>api()</b>&quot; in Search::Elasticsearch::Role::API with an extra key &quot;name&quot; which should be the name of the method that was called on the client. For instance if the user calls &quot;$client-&gt;search&quot;, then the &quot;name&quot; should be &quot;search&quot;.</p>
<p>parse_request() will turn the parameters that have been passed in into a &quot;path&quot; (via &quot;<b>path_init()</b>&quot; in Search::Elasticsearch::Util::API::Path), a query-string hash (via &quot;qs_init&quot; in Search::Elasticsearch::Util::API::QS) and will through a &quot;body&quot; value directly.</p>
<p><b>NOTE:</b> If a &quot;path&quot; key is specified in the %params then it will be used directly, instead of trying to build path from the path template. Similarly, if a &quot;params&quot; key is specified in the %params, then it will be used as a basis for the query string hash. For instance:</p>

<pre>    $client-&gt;perform_request(
        {
            method =&gt; 'GET',
            name   =&gt; 'new_method'
        },
        {
            path   =&gt; '/new/method',
            params =&gt; { foo =&gt; 'bar' },
            body   =&gt; \%body
        }
    );
</pre>
<p>This makes it easy to add support for custom plugins or new functionality not yet supported by the released client.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
