---
title: "Catmandu::Cmd::copy(3)"
name: "catmandu-cmd-copy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-copy/"
description: "Catmandu::Cmd::copy – copy items from one store to another"
---

<p>Catmandu::Cmd::copy – copy items from one store to another</p> <h2>EXAMPLES</h2>
<pre>  catmandu copy &lt;STORE&gt; &lt;OPTIONS&gt; to &lt;STORE&gt; &lt;OPTIONS&gt;
  catmandu copy MongoDB --database_name items --bag book to \
                ElasticSearch --index_name items --bag book
  catmandu help store MongoDB
  catmandu help store ElasticSearch
</pre>
