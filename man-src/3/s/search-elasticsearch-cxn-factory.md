---
title: "Search::Elasticsearch::Cxn::Factory(3)"
name: "search-elasticsearch-cxn-factory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-cxn-factory/"
description: "Search::Elasticsearch::Cxn::Factory – Used by CxnPools to create new Cxn instances."
---

<p>Search::Elasticsearch::Cxn::Factory – Used by CxnPools to create new Cxn instances.</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>This class is used by the Search::Elasticsearch::Role::CxnPool implementations to create new Search::Elasticsearch::Role::Cxn-based instances. It holds on to all the configuration options passed to &quot;<b>new()</b>&quot; in Elasticsearch so that new Cxns can use them.</p>
<p>It contains no user serviceable parts.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
