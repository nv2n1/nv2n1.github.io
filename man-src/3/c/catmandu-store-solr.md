---
title: "Catmandu::Store::Solr(3)"
name: "catmandu-store-solr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-solr/"
description: "Catmandu::Store::Solr – A searchable store backed by Solr"
---

<p>Catmandu::Store::Solr – A searchable store backed by Solr</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Import data into Solr
    $ catmandu import JSON to Solr  &lt; data.json
    # Export data from ElasticSearch
    $ catmandu export Solr to JSON &gt; data.json
    # Export only one record
    $ catmandu export Solr --id 1234
    # Export using an Solr query
    $ catmandu export Solr --query "name:Recruitment OR name:college"
    # Export using a CQL query (needs a CQL mapping)
    $ catmandu export Solr --q "name any college"
    # From Perl
    use Catmandu::Store::Solr;
    my $store = Catmandu::Store::Solr-&gt;new(url =&gt; 'http://localhost:8983/solr' );
    my $obj1 = $store-&gt;bag-&gt;add({ name =&gt; 'Patrick' });
    printf "obj1 stored as %s\n" , $obj1-&gt;{_id};
    # Force an id in the store
    my $obj2 = $store-&gt;bag-&gt;add({ _id =&gt; 'test123' , name =&gt; 'Nicolas' });
    # send all changes to solr (committed automatically)
    $store-&gt;bag-&gt;commit;
    #transaction: rollback issued after 'die'
    $store-&gt;transaction(sub{
        $bag-&gt;delete_all();
        die("oops, didn't want to do that!");
    });
    my $obj3 = $store-&gt;bag-&gt;get('test123');
    $store-&gt;bag-&gt;delete('test123');
    $store-&gt;bag-&gt;delete_all;
    # All bags are iterators
    $store-&gt;bag-&gt;each(sub { ... });
    $store-&gt;bag-&gt;take(10)-&gt;each(sub { ... });
    # Search
    # Any extra arguments will be passed on as is to Solr
    my $hits = $store-&gt;bag-&gt;search(query =&gt; 'name:Patrick');</code></pre><h2>SOLR SCHEMA</h2>
<p>The Solr schema needs to support at least the identifier field (&quot;_id&quot; by default) and a bag field (&quot;_bag&quot; by default) to be able to store Catmandu items:</p>

<pre>    # In schema.xml
    &lt;field name=&quot;_id&quot;  type=&quot;string&quot; indexed=&quot;true&quot; stored=&quot;true&quot; required=&quot;true&quot; /&gt;
    &lt;field name=&quot;_bag&quot; type=&quot;string&quot; indexed=&quot;true&quot; stored=&quot;true&quot; required=&quot;true&quot; /&gt;
</pre>
<p>The names of these fields can optionally be changed using the &quot;id_field&quot; and &quot;_bag&quot; configuration parameters of Catmandu::Store::Solr.</p>
<p>The &quot;_id&quot; will contain the record identifier. The &quot;_bag&quot; field will contain a string to support Catmandu::Bag-s in Solr.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>url</dt> 
<dd>URL of Solr core <p>Default: &quot;http://localhost:8983/solr&quot;</p> </dd> 
<dt>id_field</dt> 
<dd>Name of unique field in Solr core. <p>Default: &quot;_id&quot;</p> <p>This Solr field is mapped to &quot;_id&quot; when retrieved</p> </dd> 
<dt>bag_field</dt> 
<dd>Name of field in Solr we can use to split the core into 'bags'. <p>Default: &quot;_bag&quot;</p> <p>This Solr field is mapped to &quot;_bag&quot; when retrieved</p> </dd> 
<dt>on_error</dt> 
<dd>Action to take when records cannot be saved to Solr. Default: throw. Available: ignore.</dd>
</dl> <h2>METHODS</h2> <h3>new( url =&gt; $url )</h3> <h3>new( url =&gt; $url, id_field =&gt; '_id', bag_field =&gt; '_bag' )</h3> <h3>new( url =&gt; $url, bags =&gt; { data =&gt; { cql_mapping =&gt; \%mapping } } )</h3>
<p>Creates a new Catmandu::Store::Solr store connected to a Solr core, specificied by $url.</p>
<p>The store supports CQL searches when a cql_mapping is provided. This hash contains a translation of CQL fields into Solr searchable fields.</p>

<pre> # Example mapping
 $cql_mapping = {
      title =&gt; {
        op =&gt; {
          'any'   =&gt; 1 ,
          'all'   =&gt; 1 ,
          '='     =&gt; 1 ,
          '&lt;&gt;'    =&gt; 1 ,
          'exact' =&gt; {field =&gt; 'mytitle.exact' }
        } ,
        sort  =&gt; 1,
        field =&gt; 'mytitle',
        cb    =&gt; ['Biblio::Search', 'normalize_title']
      }
 }
</pre>
<p>The CQL mapping above will support for the 'title' field the CQL operators: any, all, =, &lt;&gt; and exact.</p>
<p>For all the operators the 'title' field will be mapping into the Solr field 'mytitle', except for the 'exact' operator. In case of 'exact' we will search the field 'mytitle.exact'.</p>
<p>The CQL has an optional callback field 'cb' which contains a reference to subroutines to rewrite or augment the search query. In this case, in the Biblio::Search package there is a normalize_title subroutine which returns a string or an ARRAY of string with augmented title(s). E.g.</p>

<pre>    package Biblio::Search;
    sub normalize_title {
       my ($self,$title) = @_;
       my $new_title =~ s{[^A-Z0-9]+}{}g;
       $new_title;
    }
    1;
</pre> <h3>transaction</h3>
<p>When you issue $bag-&gt;commit, all changes made in the buffer are sent to solr, along with a commit. So committing in Catmandu merely means flushing changes;-).</p>
<p>When you wrap your subroutine within 'transaction', this behaviour is disabled temporarily. When you call 'die' within the subroutine, a rollback is sent to solr.</p>
<p>Remember that transactions happen at store level: after the transaction, all buffers of all bags are flushed to solr, and a commit is issued in solr.</p>

<pre>    # Record 'test' added
    $bag-&gt;add({ _id =&gt; &quot;test&quot; });
    # Buffer flushed, and 'commit' sent to solr
    $bag-&gt;commit();
    $bag-&gt;store-&gt;transaction(sub{
        $bag-&gt;add({ _id =&gt; &quot;test&quot;,title =&gt; &quot;test&quot; });
        # Call to die: rollback sent to solr
        die(&quot;oops, didn't want to do that!&quot;);
    });
    # Record is still { _id =&gt; &quot;test&quot; }
</pre> <h2>INHERITED METHODS</h2>
<p>This Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Store</dt> 
 
<dt>Catmandu::Transactional</dt> 

</dl>
<p>Each Catmandu::Bag in this Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 
 
<dt>Catmandu::Searchable</dt> 
 
<dt>Catmandu::CQLSearchable</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Store, WebService::Solr</p> <h2>AUTHOR</h2>
<p>Nicolas Steenlant, &quot;nicolas.steenlant at ugent.be&quot;</p>
<p>Patrick Hochstenbach, &quot;patrick.hochstenbach at ugent.be&quot;</p>
<p>Nicolas Franck, &quot;nicolas.franck at ugent.be&quot;</p>
<p>Pieter De Praetere</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
