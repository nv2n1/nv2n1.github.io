---
title: "Catmandu::Store::Multi(3)"
name: "catmandu-store-multi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-multi/"
description: "Catmandu::Store::Multi – A store that adds data to multiple stores"
---

<p>Catmandu::Store::Multi – A store that adds data to multiple stores</p> <h2>SYNOPSIS</h2>
<pre><code>    # On the Command line
    # Configure the Multi store with a catmandu.yml file
    $ cat catmandu.yml
    ---
    store:
      metadata1:
       package: DBI
       options:
          data_source: "DBI:mysql:database=catmandu"
      metadata2:
       package: ElasticSearch
       options:
           client: '1_0::Direct'
           index_name: catmandu
      multi:
       package: Multi
       options:
           stores:
               - metadata1
               - metadata2
    ...
    # Add a YAML record to the multi store
    $ catmandu import YAML to multi &lt; data.yml
    # Extract all the records from the multi store as YAML
    $ catmandu export multi to YAML &gt; data.yml
    # In Perl
    use Catmandu;
    my $store = Catmandu-&gt;store('Multi' , stores [
        Catmandu-&gt;store('DBI', data_source =&gt; 'DBI:mysql:database=catmandu') ,
        Catmandu-&gt;store('ElasticSearch', client =&gt; '1_0::Direct', index_name =&gt; 'catmandu') ,
    ]);
    $store-&gt;bag-&gt;each(sub {
        my $item = shift;
        printf "%s\n" , $item-&gt;{_id};
    });
    $store-&gt;bag-&gt;add({ _id =&gt; 1234 , foo =&gt; 'bar' , test =&gt; [qw(1 2 3 4)]});
    my $item = $store-&gt;bag-&gt;get('1234');
    $store-&gt;bag-&gt;delete('1234');</code></pre><h2>DESCRIPTION</h2>
<p>The Catmandu::Store::Multi is a combination of many Catmandu::Store-s as one access point. The Multi store inherits all the methods from Catmandu::Store.</p>
<p>By default, the Multi store tries to update records in all configured backend stores. Importing, exporting, delete and drop will be executed against all backend stores when possible.</p> <h2>METHODS</h2> <h3>new(stores =&gt; [...])</h3>
<p>Create a new Catmandu::Store::Multi.The &quot;store&quot; configuration parameter contains an array of references to Catmandu::Store-s based on their name in a configuration file or instances.</p> <h2>INHERITED METHODS</h2>
<p>This Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Store</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl>
<p>Each Catmandu::Bag in this Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl>
