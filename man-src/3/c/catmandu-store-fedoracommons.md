---
title: "Catmandu::Store::FedoraCommons(3)"
name: "catmandu-store-fedoracommons"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-fedoracommons/"
description: "Catmandu::Store::FedoraCommons – A Catmandu::Store plugin for the Fedora Commons repository"
---

<p>Catmandu::Store::FedoraCommons – A Catmandu::Store plugin for the Fedora Commons repository</p> <h2>SYNOPSIS</h2>
<pre><code> use Catmandu::Store::FedoraCommons;
 my $store = Catmandu::Store::FedoraCommons-&gt;new(
         baseurl  =&gt; 'http://localhost:8080/fedora',
         username =&gt; 'fedoraAdmin',
         password =&gt; 'fedoraAdmin',
         model    =&gt; 'Catmandu::Store::FedoraCommons::DC' # default
 );
 # We use the DC model, lets store some DC
 my $obj1 = $store-&gt;bag-&gt;add({
                    title =&gt; ['The Master and Margarita'] ,
                    creator =&gt; ['Bulgakov, Mikhail'] }
            );
 printf "obj1 stored as %s\n" , $obj1-&gt;{_id};
 # Force an id in the store
 my $obj2 = $store-&gt;bag-&gt;add({ _id =&gt; 'demo:120812' , title =&gt; ['The Master and Margarita']  });
 my $obj3 = $store-&gt;bag-&gt;get('demo:120812');
 $store-&gt;bag-&gt;delete('demo:120812');
 $store-&gt;bag-&gt;delete_all;
 # All bags are iterators
 $store-&gt;bag-&gt;each(sub {
     my $obj = $_[0];
     my $pid = $obj-&gt;{_id};
     my $ds  = $store-&gt;fedora-&gt;listDatastreams(pid =&gt; $pid)-&gt;parse_content;
 });
 $store-&gt;bag-&gt;take(10)-&gt;each(sub { ... });</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::Store::FedoraCommons is a Perl package that can store data into FedoraCommons backed databases. The database as a whole is called a 'store'. Databases also have compartments (e.g. tables) called Catmandu::Bag-s. In Fedora we have namespaces. A bag corresponds to a namespace. The default bag corresponds to the default namespace in Fedora.</p>
<p>By default Catmandu::Store::FedoraCommons works with a Dublin Core data model. You can use the add,get and delete methods of the store to retrieve and insert Perl HASH-es that mimic Dublin Core records. Optionally other models can be provided by creating a model package that implements a 'get' and 'update' method.</p> <h2>METHODS</h2> <h3>new(baseurl =&gt; $fedora_baseurl , username =&gt; $username , password =&gt; $password , model =&gt; $model )</h3>
<p>Create a new Catmandu::Store::FedoraCommons store at $fedora_baseurl. Optionally provide a name of a $model to serialize your Perl hashes into a Fedora Commons model.</p> <h3>bag('$namespace')</h3>
<p>Create or retrieve a bag. Returns a Catmandu::Bag. Use this for storing or retrieving records from a fedora namespace.</p> <h3>fedora</h3>
<p>Returns a low level Catmandu::FedoraCommons reference.</p> <h2>INHERITED METHODS</h2>
<p>This Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Store</dt> 

</dl>
<p>Each Catmandu::Bag in this Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</dd>
</dl>
