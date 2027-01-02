---
title: "Catmandu::Store::ElasticSearch::Bag(3)"
name: "catmandu-store-elasticsearch-bag"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-elasticsearch-bag/"
description: "Catmandu::Store::ElasticSearch::Bag – Catmandu::Bag implementation for Elasticsearch"
---

<p>Catmandu::Store::ElasticSearch::Bag – Catmandu::Bag implementation for Elasticsearch</p> <h2>DESCRIPTION</h2>
<p>See the main documentation at Catmandu::Store::ElasticSearch.</p> <h2>METHODS</h2>
<p>This class inherits all the methods of Catmandu::Bag, Catmandu::CQLSearchable and Catmandu::Droppable. It also provides the following methods:</p> <h3><b>create_index()</b></h3>
<p>This method is called automatically when the bag is instantiated. You only need to call it manually it after deleting the index with &quot;drop&quot; or the Elasticsearch API.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Bag, Catmandu::Searchable, Catmandu::CQLSearchable, Catmandu::Droppable</p>
