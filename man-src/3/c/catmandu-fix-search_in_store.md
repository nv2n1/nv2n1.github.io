---
title: "Catmandu::Fix::search_in_store(3)"
name: "catmandu-fix-search_in_store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-search_in_store/"
description: "Catmandu::Fix::search_in_store – use the value as query, and replace it by a search object"
---

<p>Catmandu::Fix::search_in_store – use the value as query, and replace it by a search object</p> <h2>SYNTAX</h2>
<p>search_in_store(path)</p>
<p>search_in_store(path,store: 'store', bag: 'bag', limit: 0, start: 0, sort: 'title desc')</p> <h2>RETURN VALUE</h2>
<pre>    {
        start: 0,
        limit: 0,
        hits: [],
        total: 1000
    }
</pre>
<p>cf. Catmandu::Hits</p> <h2>PARAMETERS</h2> <h3>path</h3>
<p>The location in the perl hash where the query is stored.</p>
<p>See &quot;PATHS&quot; in Catmandu::Fix for more information about paths.</p> <h3>store</h3>
<p>The name of the store.</p>
<p>This store MUST be an implementation of Catmandu::Searchable.</p>
<p>There are several ways to refer to a store:</p>

<pre>    * by full package name ( e.g. 'Catmandu::Store::Solr' )
    * by short package name ( e.g. 'Solr' )
    * by name defined in the Catmandu configuration
</pre>
<p>See &quot;store-NAME&quot; in Catmandu for more information.</p>
<p>Default is 'default'.</p> <h3>bag</h3>
<p>Name of bag.</p>
<p>Default is 'data'.</p> <h3>limit</h3>
<p>only return $limit number of records.</p> <h3>start</h3>
<p>offset of records to return</p> <h3>sort</h3>
<p>sort records before slicing them.</p>
<p>This parameter is store specific.</p> <h2>OTHER PARAMETERS</h2>
<p>other parameters are given to the contructor of the Catmandu::Store</p>
<p>e.g. catmandu.yml:</p>

<pre>    store:
        catalog:
            package: &quot;Catmandu::Store::Solr&quot;
</pre>
<p>e.g. fix:</p>

<pre>    search_in_store('foo.query', store:'catalog', bag: 'data', url: 'http://localhost:8983/solr/catalog')
</pre> <h2>EXAMPLES</h2>
<pre>    #search in Catmandu-&gt;store-&gt;bag, and store first 20 results in the foo.query.hits
    search_in_store('foo.query')
    #search in Catmandu-&gt;store-&gt;bag, and store first 20 results in the foo.query.hits
    search_in_store('foo.query', store:'default')
    #search in Catmandu-&gt;store-&gt;bag; limit number of results to 10
    search_in_store('foo.query', store:'default', limit: 10)
    #search in Catmandu-&gt;store-&gt;bag; limit number of result to 10, starting from 15
    search_in_store('foo.query', store:'default', limit: 10, start: 15)
    #search in Catmandu-&gt;store-&gt;bag('persons'); sort by year descending, and by title ascending
    search_in_store('foo.query', store:'default', bag:'persons', sort: 'year desc,title asc')
</pre> <h2>AUTHORS</h2>
<p>Nicolas Franck &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
<p>Catmandu::Store</p>
