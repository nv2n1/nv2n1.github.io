---
title: "Data::Phrasebook::SQL::Query(3)"
name: "data-phrasebook-sql-query"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-phrasebook-sql-query/"
description: "Data::Phrasebook::SQL::Query – Query Extension to the SQL/DBI Phrasebook Model."
---

<p>Data::Phrasebook::SQL::Query – Query Extension to the SQL/DBI Phrasebook Model.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $q = $book-&gt;query( 'find_author' );
    my $q = $book-&gt;query( 'find_author', 'Dictionary' );</code></pre><h2>DESCRIPTION</h2>
<p>An extension to the SQL class to specifically handle the DBI interface for each query requested.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Not to be accessed directly, but via the parent Data::Phrasebook, by specifying the class as SQL.</p> <h2>METHODS</h2> <h3>sql</h3>
<p>Get/set the current &quot;sql&quot; statement, in a form suitable for passing straight to DBI.</p> <h3>sth</h3>
<p>Get/set the current statement handle.</p> <h3>args</h3>
<p>Return list of arguments that will be used as bind parameters to any placeholders. Any given arguments will replace the whole list.</p>
<p>Returns list in list context, arrayref in scalar.</p> <h3>order</h3>
<p>As for &quot;args&quot;, but regarding the corresponding list of argument <b>names</b>.</p>
<p>The assorted &quot;order_XXX&quot; methods are supported as for &quot;args_XXX&quot;.</p> <h3>dbh</h3>
<p>Get/set the database handle.</p> <h2>PREPARATION / EXECUTING METHODS</h2> <h3>execute</h3>
<p>Executes the query. Returns the result of &quot;DBI::execute&quot;.</p>
<p>Any arguments are given to &quot;order_args&quot; with the return of that method being used as arguments to &quot;DBI::execute&quot;. If no arguments, uses those already specified.</p>
<p>Calls &quot;prepare&quot; if necessary.</p> <h3>order_args</h3>
<p>Given a hash or hashref of keyword to value mappings, organises an array of arguments suitable for use as bind parameters in the order needed by the query itself.</p> <h3>prepare</h3>
<p>Prepares the query for execution. This method is called implicitly in most cases so you generally don't need to know about it.</p> <h3>rebind</h3>
<p>Rebinds any bound values. Lets one pass a scalar reference in the arguments to &quot;order_args&quot; and have the bound value update if the original scalar changes.</p>
<p>This method is not needed externally to this class.</p> <h2>DELEGATED METHODS</h2>
<p>Any method not mentioned above is given to the statement handle.</p>
<p>All these delegations will implicitly call &quot;prepare&quot;.</p> <h2>SEE ALSO</h2>
<p>Data::Phrasebook, Data::Phrasebook::SQL.</p> <h2>SUPPORT</h2>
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
