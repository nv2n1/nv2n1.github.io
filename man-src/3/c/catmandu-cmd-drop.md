---
title: "Catmandu::Cmd::drop(3)"
name: "catmandu-cmd-drop"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-drop/"
description: "Catmandu::Cmd::drop – drop a store or one of its bags"
---

<p>Catmandu::Cmd::drop – drop a store or one of its bags</p> <h2>EXAMPLES</h2>
<pre>  catmandu drop &lt;STORE&gt; &lt;OPTIONS&gt;
  # drop the whole store
  catmandu drop ElasticSearch --index-name items
  # drop a single bag
  catmandu drop ElasticSearch --index-name items --bag thingies
</pre>
