---
title: "Catmandu::Hits(3)"
name: "catmandu-hits"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-hits/"
description: "Catmandu::Hits – Iterable object that wraps Catmandu::Store search hits"
---

<p>Catmandu::Hits – Iterable object that wraps Catmandu::Store search hits</p> <h2>SYNOPSIS</h2>
<pre><code>    my $store = Catmandu::Store::Solr-&gt;new;
    my $hits  = $store-&gt;bag-&gt;search(
           query =&gt; 'dna' ,
           start =&gt; 0 ,
           limit =&gt; 100 ,
           sort  =&gt; 'title desc',
                );
    # Every hits is an iterator...
    $hits-&gt;each(sub { ... });
    printf "Found %s $hits\n" , $hits-&gt;total;
    my $start = $hits-&gt;start;
    my $limit = $hits-&gt;limit;
    my $prev = $hits-&gt;previous_page;
    my $next = $hits-&gt;next_page;</code></pre><h2>METHODS</h2>
<p>A Catmandu::Hits object provides the following methods in addition to methods of Catmandu::Iterable and Catmandu::Paged.</p> <h3>total</h3>
<p>Returns the total number of hits matching the query.</p> <h3>start</h3>
<p>Returns the start index for the search results.</p> <h3>limit</h3>
<p>Returns the maximum number of search results returned.</p> <h3>more</h3>
<p>Return true if there are more search results.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Bag, Catmandu::Searchable, Catmandu::Store</p>
