---
title: "Catmandu::Cmd::import(3)"
name: "catmandu-cmd-import"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-import/"
description: "Catmandu::Cmd::import – import items into a store"
---

<p>Catmandu::Cmd::import – import items into a store</p> <h2>EXAMPLES</h2>
<pre>  catmandu import &lt;IMPORTER&gt; &lt;OPTIONS&gt; to &lt;STORE&gt; &lt;OPTIONS&gt;
  catmandu import YAML to MongoDB --database-name items --bag book &lt; books.yml
  catmandu help importer YAML
  catmandu help importer MongoDB
</pre>
