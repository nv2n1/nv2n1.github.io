---
title: "Catmandu::Store::ElasticSearch(3)"
name: "catmandu-store-elasticsearch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-elasticsearch/"
description: "Catmandu::Store::ElasticSearch – A searchable store backed by Elasticsearch"
---

<p>Catmandu::Store::ElasticSearch – A searchable store backed by Elasticsearch</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Import data into ElasticSearch
    $ catmandu import JSON to ElasticSearch --bag catmandu &lt; data.json
    # Export data from ElasticSearch
    $ catmandu export ElasticSearch --bag catmandu to JSON &gt; data.json
    # Export only one record
    $ catmandu export ElasticSearch --bag catmandu --id 1234
    # Export using an ElasticSearch query
    $ catmandu export ElasticSearch --bag catmandu --query "name:Recruitment OR name:college"
    # Export using a CQL query (needs a CQL mapping)
    $ catmandu export ElasticSearch --bag catmandu --cql-query "name any college"
    # You need to specify the client version if your Elasticsearch server version is
    # not the same as your default Search::Elasticsearch client version
    $ catmandu import JSON to ElasticSearch --bag catmandu --client '5_0::Direct' &lt; data.json
    # From Perl
    use Catmandu;
    my $store = Catmandu-&gt;store('ElasticSearch');
    # options will be passed to the underlying Search::Elasticsearch client
    my $store = Catmandu-&gt;store('ElasticSearch', nodes =&gt; ['server.example.com:9200']);
    my $obj1 = $store-&gt;bag('catmandu')-&gt;add({ name =&gt; 'Patrick' });
    printf "obj1 stored as %s\n" , $obj1-&gt;{_id};
    # Force an id in the store
    my $obj2 = $store-&gt;bag('catmandu')-&gt;add({ _id =&gt; 'test123' , name =&gt; 'Nicolas' });
    # Commit all changes
    $store-&gt;bag('catmandu')-&gt;commit;
    $store-&gt;bag('catmandu')-&gt;delete('test123');
    $store-&gt;bag('catmandu')-&gt;delete_all;
    # All bags are iterators
    $store-&gt;bag-&gt;each(sub { ... });
    $store-&gt;bag-&gt;take(10)-&gt;each(sub { ... });
    # Query the store using a simple ElasticSearch query
    my $hits = $store-&gt;bag-&gt;search(query =&gt; '(content:this OR name:this) AND (content:that OR name:that)');
    # Native queries are also supported by providing a hash of terms
    # See the ElasticSearch manual for more examples
    my $hits = $store-&gt;bag-&gt;search(
        query =&gt; {
            # All name.exact fields that start with 'test'
            prefix =&gt; {
                'name.exact' =&gt; 'test'
            }
        } ,
        limit =&gt; 1000);
    # Catmandu::Store::ElasticSearch supports CQL...
    my $hits = $store-&gt;bag-&gt;search(cql_query =&gt; 'name any "Patrick"');</code></pre><h2>METHODS</h2> <h3>new(%params)</h3> <h3>new(%params, bags =&gt; { mybag =&gt; { index =&gt; 'myindex', mapping =&gt; \%map cql_mapping =&gt; \%map } })</h3>
<p>Create a new Catmandu::Store::ElasticSearch store. ElasticSearch connection parameters will be passed on to the underlying client.</p>
<p>Optionally provide for each bag a &quot;index&quot; to indicate which index to use. This defaults to the bag's name.</p>
<p>Optionally provide for each bag a &quot;type&quot; to indicate the name of the mapping. This defaults to the bag's name.</p>
<p>Optionally provide for each bag a &quot;mapping&quot; which contains a ElasticSearch schema for each field in the index (See below).</p>
<p>Optionally provide for each bag a &quot;cql_mapping&quot; to map fields to CQL indexes.</p>
<p>Optionally provide for each bag an &quot;on_error&quot; error handler (See below).</p> <h2>INHERITED METHODS</h2>
<p>This Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Store</dt> 

</dl>
<p>Each Catmandu::Bag in this Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 
 
<dt>Catmandu::Droppable</dt> 
 
<dt>Catmandu::Searchable</dt> 
 
<dt>Catmandu::CQLSearchable</dt> 

</dl> <h2>INDEX MAPPING</h2>
<p>The mapping contains a Elasticsearch schema mappings for each bag defined in the index. E.g.</p>

<pre>    {
        properties =&gt; {
            title =&gt; {
                type =&gt; 'text'
            }
        }
    }
</pre>
<p>See &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/mapping.html&gt; for more information on mappings.</p>
<p>These mappings can be passed inside a Perl program, or be written into a Catmandu 'catmandu.yml' configuration file. E.g.</p>

<pre>   # catmandu.yml
   store:
       search:
          package: ElasticSearch
          options:
            bags:
              mybag:
                mapping:
                  properties:
                    title:
                      type: text
</pre>
<p>Via the command line these configuration parameters can be read in by using the name of the store, &quot;search&quot; in this case:</p>

<pre>   $ catmandu import JSON to search --bag mybag &lt; data.json
   $ catmandu export search --bag mybag to JSON &gt; data.json
</pre> <h2>CQL MAPPING</h2>
<p>Catmandu::Store::ElasticSearch supports CQL searches when a cql_mapping is provided for each bag. This hash contains a translation of CQL fields into Elasticsearch searchable fields.</p>

<pre> # Example mapping
  {
    indexes =&gt; {
      title =&gt; {
        op =&gt; {
          'any'   =&gt; 1 ,
          'all'   =&gt; 1 ,
          '='     =&gt; 1 ,
          '&lt;&gt;'    =&gt; 1 ,
          'exact' =&gt; {field =&gt; [qw(mytitle.exact myalttitle.exact)]}
        } ,
        field =&gt; 'mytitle',
        sort  =&gt; 1,
        cb    =&gt; ['Biblio::Search', 'normalize_title']
      }
    }
 }
</pre>
<p>The CQL mapping above will support for the 'title' field the CQL operators: any, all, =, &lt;&gt; and exact.</p>
<p>The 'title' field will be mapping into the Elasticsearch field 'mytitle', except for the 'exact' operator. In case of 'exact' we will search both the 'mytitle.exact' and 'myalttitle.exact' fields.</p>
<p>The CQL mapping allows for sorting on the 'title' field. If, for instance, we would like to use a special ElasticSearch field for sorting we could have written &quot;sort =&gt; { field =&gt; 'mytitle.sort' }&quot;.</p>
<p>The callback field &quot;cb&quot; contains a reference to subroutines to rewrite or augment a search query. In this case, the Biblio::Search package contains a normalize_title subroutine which returns a string or an ARRAY of strings with augmented title(s). E.g.</p>

<pre>    package Biblio::Search;
    sub normalize_title {
       my ($self,$title) = @_;
       my $new_title =~ s{[^A-Z0-9]+}{}g;
       $new_title;
    }
    1;
</pre>
<p>Also this configuration can be added to a catmandu.yml configuration file like:</p>

<pre>    # catmandu.yml
    store:
        search:
           package: ElasticSearch
           options:
             client: 6_0::Direct
             bags:
               book:
                 mapping:
                   properties:
                     title:
                       type: text
                 cql_mapping:
                   indexes:
                       title:
                           op:
                               'any': true
                               'all': true
                               '=':   true
                               '&lt;&gt;':  true
                               'exact':
                                   field: [ 'mytitle.exact' , 'myalttitle.exact' ]
                           field: mytitle
                           sort: true
                           cb: [ 'Biblio::Search' , 'normalize_title' ]
</pre>
<p>Via the command line these configuration parameters can be read in by using the name of the store, &quot;search&quot; in this case:</p>

<pre>   $ catmandu export search --bag book -q 'title any blablabla' to JSON &gt; data.json
</pre> <h2>COMPATIBILITY</h2>
<p>The appropriate client should be installed:</p>

<pre>    # Elasticsearch 6.x
    cpanm Search::Elasticsearch::Client::6_0::Direct
    # Elasticsearch 1.x
    cpanm Search::Elasticsearch::Client::1_0::Direct
</pre>
<p>And specified in the options:</p>

<pre>    Catmandu::Store::ElasticSearch-&gt;new(client =&gt; '1_0::Direct')
</pre>
<p>If you want to use the &quot;delete_by_query&quot; method with Elasticsearch 2.0 you have to install the delete by query plugin &lt;https://www.elastic.co/guide/en/elasticsearch/plugins/current/plugins-delete-by-query.html&gt;.</p> <h2>ERROR HANDLING</h2>
<p>Error handling can be activated by specifying an error handling callback for index when creating a store. E.g. to create an error handler for the bag 'data' index use:</p>

<pre>    my $error_handler = sub {
        my ($action, $response, $i) = @_;
        do_something_with_error($response);
    };
    my $store = Catmandu::Store::ElasticSearch-&gt;new(
        bags =&gt; { data =&gt; { on_error =&gt; $error_handler } }
    });
</pre>
<p>Instead of a callback, the following shortcuts are also accepted for on_error:</p>
<p>log: log the response</p>
<p>throw: throw the response as an error</p>
<p>ignore: do nothing</p>

<pre>    my $store = Catmandu::Store::ElasticSearch-&gt;new(
        bags =&gt; { data =&gt; { on_error =&gt; 'log' } }
    });
</pre> <h2>UPGRADING FROM A PRE 1.0 VERSION</h2>
<p>Versions of this store &lt; 1.0 used Elasticsearch types to map bags to a single index. Support for multiple types in one index has since been removed from Elasticsearch and since 1.0 each bag is mapped to an index.</p>
<p>You need to export you data before upgrading, update the configuration and then import you data again.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Store</p> <h2>AUTHOR</h2>
<dl> 
<dt>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</dt> 

</dl> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>Dave Sherohman, &quot;dave.sherohman at ub.lu.se&quot;</dt> 
 
<dt>Robin Sheat, &quot;robin at kallisti.net.nz&quot;</dt> 
 
<dt>Patrick Hochstenbach, &quot;patrick.hochstenbach at ugent.be&quot;</dt> 

</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
