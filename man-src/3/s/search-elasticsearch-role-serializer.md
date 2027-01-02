---
title: "Search::Elasticsearch::Role::Serializer(3)"
name: "search-elasticsearch-role-serializer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-role-serializer/"
description: "Search::Elasticsearch::Role::Serializer – An interface for Serializer modules"
---

<p>Search::Elasticsearch::Role::Serializer – An interface for Serializer modules</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>There is no code in this module. It defines an interface for Serializer implementations, and requires the following methods:</p>
<ul> <li>encode()</li> <li>encode_pretty()</li> <li>encode_bulk()</li> <li>decode()</li> <li>mime_type()</li>
</ul>
<p>See Search::Elasticsearch::Serializer::JSON for more.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
