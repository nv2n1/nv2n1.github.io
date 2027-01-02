---
title: "Search::Elasticsearch::Role::Client(3)"
name: "search-elasticsearch-role-client"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-role-client/"
description: "Search::Elasticsearch::Role::Client – Provides common functionality for Client implementations"
---

<p>Search::Elasticsearch::Role::Client – Provides common functionality for Client implementations</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>This role provides a common perform_request() method for Client implementations.</p> <h2>METHODS</h2> <h3>perform_request()</h3>
<p>This method takes whatever arguments it is passed and passes them directly to a parse_request() method (which should be provided by Client implementations). The parse_request() method should return a request suitable for passing to &quot;<b>perform_request()</b>&quot; in Search::Elasticsearch::Transport.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
