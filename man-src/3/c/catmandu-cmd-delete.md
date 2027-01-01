---
title: "Catmandu::Cmd::delete(3)"
name: "catmandu-cmd-delete"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-delete/"
description: "Catmandu::Cmd::delete – delete items from a store"
---

<p>Catmandu::Cmd::delete – delete items from a store</p> <h2>EXAMPLES</h2>
<pre>  catmandu delete &lt;STORE&gt; &lt;OPTIONS&gt;
  
  # delete items with matching _id
  catmandu delete ElasticSearch --index-name items --bag book \
                                --id 1234 --id 2345
  # delete items matching the query
  catmandu delete ElasticSearch --index-name items --bag book \
                                --query 'title:&quot;My Rabbit&quot;'
  # delete all items
  catmandu delete ElasticSearch --index-name items --bag book
  catmandu help store ElasticSearch
</pre>
