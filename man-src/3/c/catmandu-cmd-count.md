---
title: "Catmandu::Cmd::count(3)"
name: "catmandu-cmd-count"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-count/"
description: "Catmandu::Cmd::count – count the number of items in a bag"
---

<p>Catmandu::Cmd::count – count the number of items in a bag</p> <h2>EXAMPLES</h2>
<pre>  catmandu count &lt;STORE&gt; &lt;OPTIONS&gt;
  catmandu count ElasticSearch --index-name shop --bag products \
                               --query 'brand:Acme'
  catmandu help store ElasticSearch
</pre> <h2>SEE ALSO</h2>
<p>To count the number of items from an importer, use Catmandu::Exporter::Count.</p>
