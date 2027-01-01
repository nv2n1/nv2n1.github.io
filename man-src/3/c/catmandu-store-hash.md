---
title: "Catmandu::Store::Hash(3)"
name: "catmandu-store-hash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-hash/"
description: "Catmandu::Store::Hash – An in-memory store"
---

<p>Catmandu::Store::Hash – An in-memory store</p> <h2>SYNOPSIS</h2>
<pre><code>   use Catmandu;
   my $store = Catmandu-&gt;store('Hash');
   my $obj1 = $store-&gt;bag-&gt;add({ name =&gt; 'Patrick' });
   printf "obj1 stored as %s\n" , $obj1-&gt;{_id};
   # Force an id in the store
   my $obj2 = $store-&gt;bag-&gt;add({ _id =&gt; 'test123' , name =&gt; 'Nicolas' });
   my $obj3 = $store-&gt;bag-&gt;get('test123');
   $store-&gt;bag-&gt;delete('test123');
   $store-&gt;bag-&gt;delete_all;
   # All bags are iterators
   $store-&gt;bag-&gt;each(sub { ... });
   $store-&gt;bag-&gt;take(10)-&gt;each(sub { ... });</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::Store::Hash is an in-memory Catmandu::Store backed by a hash for fast retrieval combined with a doubly linked list for fast traversal.</p> <h2>METHODS</h2> <h3>new([init_data =&gt; [...] ])</h3>
<p>Create a new Catmandu::Store::Hash. Optionally provide as init_data an array ref of data:</p>

<pre>    my $store = Catmandu-&gt;store('Hash', init_data =&gt; [
           { _id =&gt; 1, data =&gt; foo } ,
           { _id =&gt; 2, data =&gt; bar }
    ]);
    # or in a catmandu.yml configuration file:
    ---
    store:
       hash:
         package: Hash
         options:
            init_data:
               - _id: 1
                 data: foo
               - _id: 2
                 data: bar
</pre> <h2>INHERITED METHODS</h2>
<p>This Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Store</dt> 
 
<dt>Catmandu::Droppable</dt> 
 
<dt>Catmandu::Transactional</dt> 

</dl>
<p>Each Catmandu::Bag in this Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl>
