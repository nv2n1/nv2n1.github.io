---
title: "Search::Elasticsearch::Role::CxnPool::Static(3)"
name: "search-elasticsearch-role-cxnpool-static"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-role-cxnpool-static/"
description: "Search::Elasticsearch::Role::CxnPool::Static – A CxnPool role for connecting to a remote cluster with a static list of nodes."
---

<p>Search::Elasticsearch::Role::CxnPool::Static – A CxnPool role for connecting to a remote cluster with a static list of nodes.</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>METHODS</h2> <h3>schedule_check()</h3>
<pre>    $cxn_pool-&gt;schedule_check
</pre>
<p>Forces a ping on each cxn in <b>cxns()</b> before the next time that cxn is used for a request.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
