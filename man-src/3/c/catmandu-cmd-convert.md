---
title: "Catmandu::Cmd::convert(3)"
name: "catmandu-cmd-convert"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-convert/"
description: "Catmandu::Cmd::convert – convert items"
---

<p>Catmandu::Cmd::convert – convert items</p> <h2>EXAMPLES</h2>
<pre>  catmandu convert &lt;IMPORTER&gt; &lt;OPTIONS&gt; to &lt;EXPORTER&gt; &lt;OPTIONS&gt;
  cat books.json | catmandu convert JSON to CSV --fields id,title
  catmandu help importer JSON
  catmandu help exporter YAML
</pre>
