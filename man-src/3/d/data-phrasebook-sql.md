---
title: "Data::Phrasebook::SQL(3)"
name: "data-phrasebook-sql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-phrasebook-sql/"
description: "Data::Phrasebook::SQL – The SQL/DBI Phrasebook Model."
---

<p>Data::Phrasebook::SQL – The SQL/DBI Phrasebook Model.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Phrasebook;
    use DBI;
    my $dbh = DBI-&gt;connect(...);
    my $book = Data::Phrasebook-&gt;new(
        class =&gt; 'SQL',
        dbh   =&gt; $dbh,
        file  =&gt; 'queries.txt',
    );
    my $q = $book-&gt;query( 'find_author', {
            author =&gt; "Lance Parkin"
        });
    while ( my $row = $q-&gt;fetchrow_hashref ) {
        print "He wrote $row-&gt;{title}\n";
    }
    $q-&gt;finish;</code></pre><p>queries.txt:</p><pre><code>    find_author=select title,author from books where author = :author</code></pre><h2>DESCRIPTION</h2>
<p>In order to make use of features like placeholders in DBI in conjunction with phrasebooks, it's helpful to have a phrasebook be somewhat more aware of how DBI operates. Thus, you get &quot;Data::Phrasebook::SQL&quot;.</p>
<p>&quot;Data::Phrasebook::SQL&quot; has knowledge of how DBI works and creates and executes your queries appropriately.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Not to be accessed directly, but via the parent Data::Phrasebook, by specifying the class as SQL.</p>
<p>Additional arguments to those described in Data::Phrasebook::Generic are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;dbh&quot; - a DBI database handle.</dd>
</dl> <h2>METHODS</h2> <h3>dbh</h3>
<p>Set, or get, the current DBI handle.</p> <h3>query</h3>
<p>Constructs a Data::Phrasebook::SQL::Query object from a template. Takes at least one argument, this being the identifier for the query. The identifier is used as a key into the phrasebook &quot;file&quot;. A second argument can be provided, which is an optional hashref of key to value mappings.</p>
<p>If phrasebook has a YAML source looking much like the following:</p>

<pre>    ---
    find_author:
        sql: select class,title,author from books where author = :author
</pre>
<p>You could write:</p>

<pre>    my $q = $book-&gt;query( 'find_author' );
    OR
    my $q = $book-&gt;query( 'find_author', {
        author =&gt; 'Lance Parkin'
    } );
    OR
    my $author = 'Lance Parkin';
    my $q = $book-&gt;query( 'find_author', {
        author =&gt; \$author,
    } );
    # sql  = select class,title,author from books where author = ?
    # args = 'Lance Parkin'
</pre>
<p>In the above examples, the parameters are bound to the SQL using the bind parameters functionality. This is more efficient in most cases where the same SQL is reused with different values for fields.</p>
<p>However, not all SQL statements just need to bind parameters, some may require the ability to replace parameters, such as a field list.</p>

<pre>    ---
    find_author:
        sql: select :fields from books where author = :author
    my $q = $book-&gt;query( 'find_author',
        replace =&gt; { fields =&gt; 'class,title,author' },
        bind    =&gt; { author =&gt; 'Lance Parkin' }
        );
    # sql  = select class,title,author from books where author = ?
    # args = 'Lance Parkin'
</pre>
<p>In all instances, if the SQL template requested does not exist or has no definition, then an error will be thrown.</p>
<p>Consult Data::Phrasebook::SQL::Query for what you can then do with your returned object.</p>
<p>For reference: the bind hashref argument, if it is given, is given to the query object's &quot;order_args&quot; and then &quot;args&quot; methods.</p> <h2>SEE ALSO</h2>
<p>Data::Phrasebook, Data::Phrasebook::Generic, Data::Phrasebook::SQL::Query.</p> <h2>SUPPORT</h2>
<p>Please see the README file.</p> <h2>AUTHOR</h2>
<pre>  Original author: Iain Campbell Truskett (16.07.1979 - 29.12.2003)
  Maintainer: Barbie &lt;barbie@cpan.org&gt; since January 2004.
  for Miss Barbell Productions &lt;http://www.missbarbell.co.uk&gt;.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2003 Iain Truskett.
  Copyright (C) 2004-2013 Barbie for Miss Barbell Productions.
  This distribution is free software; you can redistribute it and/or
  modify it under the Artistic License v2.
</pre>
