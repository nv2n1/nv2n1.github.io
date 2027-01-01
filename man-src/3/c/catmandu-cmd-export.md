---
title: "Catmandu::Cmd::export(3)"
name: "catmandu-cmd-export"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-export/"
description: "Catmandu::Cmd::export – export items from a store"
---

<p>Catmandu::Cmd::export – export items from a store</p> <h2>EXAMPLES</h2>
<pre>  catmandu export &lt;STORE&gt; &lt;OPTIONS&gt; to &lt;EXPORTER&gt; &lt;OPTIONS&gt;
  catmandu export MongoDB --database-name items --bag book to YAML
  catmandu export ElasticSearch --bag book --sru-sortkeys 'title,,1' --cql-query '(title = &quot;test&quot;)'
  catmandu help store MongoDB
  catmandu help exporter YAML
</pre>
