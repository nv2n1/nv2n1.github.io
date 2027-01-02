---
title: "Catmandu::Store::MongoDB(3)"
name: "catmandu-store-mongodb"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-mongodb/"
description: "Catmandu::Store::MongoDB – A searchable store backed by MongoDB"
---

<p>Catmandu::Store::MongoDB – A searchable store backed by MongoDB</p> <h2>SYNOPSIS</h2>
<pre><code>    # On the command line
    $ catmandu import -v JSON --multiline 1 to MongoDB --database_name bibliography --bag books &lt; books.json
    $ catmandu export MongoDB --database_name bibliography --bag books to YAML
    $ catmandu count MongoDB --database_name bibliography --bag books --query '{"PublicationYear": "1937"}'
    $ catmandu count MongoDB --database_name bibliography --bag books --query '{"Author": "Jones"}' --sort '{"PublicationYear":1}'
    # In perl
    use Catmandu::Store::MongoDB;
    my $store = Catmandu::Store::MongoDB-&gt;new(database_name =&gt; 'test');
    my $obj1 = $store-&gt;bag-&gt;add({ name =&gt; 'Patrick' });
    printf "obj1 stored as %s\n" , $obj1-&gt;{_id};
    # Force an id in the store
    my $obj2 = $store-&gt;bag-&gt;add({ _id =&gt; 'test123' , name =&gt; 'Nicolas' });
    my $obj3 = $store-&gt;bag-&gt;get('test123');
    $store-&gt;bag-&gt;delete('test123');
    $store-&gt;bag-&gt;delete_all;
    # All bags are iterators
    $store-&gt;bag-&gt;each(sub { ... });
    $store-&gt;bag-&gt;take(10)-&gt;each(sub { ... });
    # Search
    my $hits = $store-&gt;bag-&gt;search(query =&gt; '{"name":"Patrick"}');
    my $hits = $store-&gt;bag-&gt;search(query =&gt; '{"name":"Patrick"}' , sort =&gt; { age =&gt; -1} );
    my $hits = $store-&gt;bag-&gt;search(query =&gt; {name =&gt; "Patrick"} , start =&gt; 0 , limit =&gt; 100);
    my $hits = $store-&gt;bag-&gt;search(query =&gt; {name =&gt; "Patrick"} , fields =&gt; {_id =&gt; 0, name =&gt; 1});
    my $next_page = $hits-&gt;next_page;
    my $hits = $store-&gt;bag-&gt;search(query =&gt; '{"name":"Patrick"}' , page =&gt; $next_page);
    my $iterator = $store-&gt;bag-&gt;searcher(query =&gt; {name =&gt; "Patrick"});
    my $iterator = $store-&gt;bag-&gt;searcher(query =&gt; {name =&gt; "Patrick"}, fields =&gt; {_id =&gt; 0, name =&gt; 1});
    # Catmandu::Store::MongoDB supports CQL...
    my $hits = $store-&gt;bag-&gt;search(cql_query =&gt; 'name any "Patrick"');</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::Store::MongoDB is a Perl package that can store data into MongoDB databases. The database as a whole is called a 'store'. Databases also have compartments (e.g. tables) called Catmandu::Bag-s.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>database_name</dt> 
<dd>MongoDB database name.</dd> 
<dt>estimate_count</dt> 
<dd>Use a faster estimated collection document count if true.</dd>
</dl>
<p>All other options are passed on to the MongoDB client.</p> <h2>METHODS</h2> <h3>new(database_name =&gt; $name, %connection_opts)</h3> <h3>new(database_name =&gt; $name , bags =&gt; { data =&gt; { cql_mapping =&gt; $cql_mapping } })</h3>
<p>Create a new Catmandu::Store::MongoDB store with name $name. Optionally provide connection parameters (see MongoDB::MongoClient for possible options).</p>
<p>The store supports CQL searches when a cql_mapping is provided. This hash contains a translation of CQL fields into MongoDB searchable fields.</p>

<pre> # Example mapping
 $cql_mapping = {
     indexes =&gt; {
          title =&gt; {
            op =&gt; {
              'any'   =&gt; 1 ,
              'all'   =&gt; 1 ,
              '='     =&gt; 1 ,
              '&lt;&gt;'    =&gt; 1 ,
              'exact' =&gt; {field =&gt; [qw(mytitle.exact myalttitle.exact)]}
            } ,
            sort  =&gt; 1,
            field =&gt; 'mytitle',
            cb    =&gt; ['Biblio::Search', 'normalize_title']
          }
    }
 }
</pre>
<p>The CQL mapping above will support for the 'title' field the CQL operators: <br/> any, all, =, &lt;&gt; and exact.</p>
<p>The 'title' field will be mapped into the MongoDB field 'mytitle', except for the 'exact' operator. In case of 'exact' both the 'mytitle.exact' and 'myalttitle.exact' fields will be searched.</p>
<p>The CQL mapping allows for sorting on the 'title' field. If, for instance, we would like to use a special MongoDB field for sorting we could have written &quot;sort =&gt; { field =&gt; 'mytitle.sort' }&quot;.</p>
<p>The CQL has an optional callback field 'cb' which contains a reference to subroutines to rewrite or augment the search query. In this case, in the Biblio::Search package contains a normalize_title subroutine which returns a string or an ARRAY of string with augmented title(s). E.g.</p>

<pre>    package Biblio::Search;
    sub normalize_title {
       my ($self,$title) = @_;
       # delete all bad characters
       my $new_title =~ s{[^A-Z0-9]+}{}g;
       $new_title;
    }
    1;
</pre> <h3>bag($name)</h3>
<p>Create or retieve a bag with name $name. Returns a Catmandu::Bag.</p> <h3>client</h3>
<p>Return the MongoDB::MongoClient instance.</p> <h3>database</h3>
<p>Return a MongoDB::Database instance.</p> <h3>drop</h3>
<p>Delete the store and all it's bags.</p> <h3>transaction(\&amp;sub)</h3>
<p>Execute $sub within a transaction. See Catmandu::Transactional.</p>
<p>Note that only MongoDB databases with feature compatibility &gt;= 4.0 and in a replica set have support for transactions. See &lt;https://docs.mongodb.com/manual/reference/command/setFeatureCompatibilityVersion/#view-fcv&gt; and &lt;https://docs.mongodb.com/manual/tutorial/convert-standalone-to-replica-set/&gt; for more info.</p> <h2>Search</h2>
<p>Search the database: see Catmandu::Searchable and Catmandu::CQLSearchable. This module supports an additional search parameter:</p>

<pre>    - fields =&gt; { &lt;field&gt; =&gt; &lt;0|1&gt; } : limit fields to return from a query (see L&lt;MongoDB Tutorial|https://docs.mongodb.org/manual/tutorial/project-fields-from-query-results/&gt;)
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Bag, Catmandu::CQLSearchable, Catmandu::Droppable, Catmandu::Transactional, MongoDB::MongoClient</p> <h2>AUTHOR</h2>
<p>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Johann Rolschewski, &quot;&lt;jorol at cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
