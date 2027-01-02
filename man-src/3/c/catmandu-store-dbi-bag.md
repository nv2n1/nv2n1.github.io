---
title: "Catmandu::Store::DBI::Bag(3)"
name: "catmandu-store-dbi-bag"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-dbi-bag/"
description: "Catmandu::Store::DBI::Bag – implementation of a Catmandu::Bag for DBI"
---

<p>Catmandu::Store::DBI::Bag – implementation of a Catmandu::Bag for DBI</p> <h2>SYNOPSIS</h2>
<pre><code>    my $store = Catmandu::Store::DBI-&gt;new(
        data_source =&gt; "dbi:SQLite:dbname=/tmp/test.db",
        bags =&gt; {
            data =&gt; {
                mapping =&gt; {
                    _id =&gt; {
                        column =&gt; 'id',
                        type =&gt; 'string',
                        index =&gt; 1,
                        unique =&gt; 1
                    },
                    author =&gt; {
                        type =&gt; 'string'
                    },
                    subject =&gt; {
                        type =&gt; 'string',
                    },
                    _data =&gt; {
                        column =&gt; 'data',
                        type =&gt; 'binary',
                        serialize =&gt; 'all'
                    }
                }
            }
        }
    );
    my $bag = $store-&gt;bag('data');
    #SELECT
    {
        #SELECT * FROM DATA WHERE author = 'Nicolas'
        my $iterator = $bag-&gt;select( author =&gt; 'Nicolas' );
    }
    #CHAINED SELECT
    {
        #SELECT * FROM DATA WHERE author = 'Nicolas' AND subject = 'ICT'
        my $iterator = $bag-&gt;select( author =&gt; 'Nicolas' )-&gt;select( subject =&gt; 'ICT' );
    }
    #COUNT
    {
        #SELECT * FROM DATA WHERE author = 'Nicolas'
        my $iterator = $bag-&gt;select( author =&gt; 'Nicolas' );
        #SELECT COUNT(*) FROM ( SELECT * FROM DATA WHERE author = 'Nicolas' )
        my $count = $iterator-&gt;count();
    }
    #DETECT
    {
        #SELECT * FROM DATA WHERE author = 'Nicolas' AND subject = 'ICT' LIMIT 1
        my $record = $bag-&gt;select( author =&gt; 'Nicolas' )-&gt;detect( subject =&gt; 'ICT' );
    }
    #NOTES
    {
        #This creates an iterator with a specialized SQL query:
        #SELECT * FROM DATA WHERE author = 'Nicolas'
        my $iterator = $bag-&gt;select( author =&gt; 'Nicolas' );
        #But this does not
        my $iterator2 = $iterator-&gt;select( title =&gt; "Hello world" );
        #'title' does not have a corresponding table column, so it falls back to the default implementation,
        #and loops over every record.
    }
    {
        #this is faster..
        my $iterator = $bag-&gt;select( author =&gt; 'Nicolas' )-&gt;select( title =&gt; 'Hello world');
        #..than
        my $iterator2 = $bag-&gt;select( title =&gt; 'Hello world' )-&gt;select( author =&gt; 'Nicolas' );
        #reason:
        #   the select statement of $iterator creates a specialized query, and so reduces the amount of records to loop over.
        #   $iterator is a L&lt;Catmandu::Store::DBI::Iterator&gt;.
        #   the select statement of $iterator2 does not have a specialized query, so it's a generic L&lt;Catmandu::Iterator&gt;.
        #   the second select statement of $iterator2 receives this generic object as its source, and can only loop over its records.
    }</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::Store::DBI::Bag provides some method overrides specific for DBI interfaces, to make querying more efficient.</p> <h2>METHODS</h2> <h3>store_with_table</h3>
<p>Equivalent to the &quot;store&quot; accessor, but ensures that the table for this bag exists.</p> <h3>select($key =&gt; $val)</h3>
<p>Overrides equivalent method in Catmandu::Bag.</p>
<p>Either returns a generic Catmandu::Iterator or a more efficient Catmandu::Store::DBI::Iterator.</p>
<p>Expect the following behaviour:</p>
<ul> <li>the key has a corresponding table column configured <p>a SQL where clause is created in the background:</p> <p>.. WHERE $key = $val</p> <p>Chained select statements with existing table columns result in a combined where clause:</p>  <pre>    .. WHERE $key1 = $val1 AND $key2 = $val2 ..
    </pre> <p>The returned object is a Catmandu::Store::DBI::Iterator, instead of the generic Catmandu::Iterator.</p> </li> <li>the key does not have a corresponding table column configured <p>The returned object is a generic Catmandu::Iterator.</p> <p>This iterator can only loop over the records provided by the previous Catmandu::Iterable.</p> </li>
</ul>
<p>A few important notes:</p>
<ul> <li>A select statement only results in a Catmandu::Store::DBI::Iterator, when it has a mapped key, and the previous iterator is either a Catmandu::Store::DBI::Bag or a Catmandu::Store::DBI::Iterator.</li> <li>As soon as the returned object is a generic Catmandu::Iterator, any following select statement with mapped columns will not make a more efficient Catmandu::Store::DBI::Iterator.</li>
</ul>
<p>In order to make your chained statements efficient, do the following:</p>
<ul> <li>create indexes on the table columns</li> <li>put select statements with mapped keys in front, and those with non mapped keys at the end.</li>
</ul>
<p>To configure table columns, see Catmandu::Store::DBI.</p> <h3>detect($key =&gt; $val)</h3>
<p>Overrides equivalent method in Catmandu::Bag.</p>
<p>Also returns first record where $key matches $val.</p>
<p>Works like the select method above, but adds the SQL statement 'LIMIT 1' to the current SQL query in the background.</p> <h3><b>first()</b></h3>
<p>Overrides equivalent method in Catmandu::Bag.</p>
<p>Also returns first record using the current iterator.</p>
<p>The parent method uses a generator, but fetches only one record.</p>
<p>This method adds the SQL statement 'LIMIT 1' to the current SQL query.</p> <h3><b>count()</b></h3>
<p>Overrides equivalent method in Catmandu::Bag.</p>
<p>When the source is a Catmandu::Store::DBI::Bag, or a Catmandu::Store::DBI::Iterator, a specialized SQL query is created:</p>

<pre>    SELECT COUNT(*) FROM TABLE WHERE (..)
</pre>
<p>The select statement of the source is between the parenthesises.</p>
