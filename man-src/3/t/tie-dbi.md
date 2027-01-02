---
title: "Tie::DBI(3)"
name: "tie-dbi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-dbi/"
description: "Tie::DBI – Tie hashes to DBI relational databases"
---

<p>Tie::DBI – Tie hashes to DBI relational databases</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tie::DBI;
  tie %h,'Tie::DBI','mysql:test','test','id',{CLOBBER=&gt;1};
  tie %h,'Tie::DBI',{db       =&gt; 'mysql:test',
                   table    =&gt; 'test',
                   key      =&gt; 'id',
                   user     =&gt; 'nobody',
                   password =&gt; 'ghost',
                   CLOBBER  =&gt; 1};
  # fetching keys and values
  @keys = keys %h;
  @fields = keys %{$h{$keys[0]}};
  print $h{'id1'}-&gt;{'field1'};
  while (($key,$value) = each %h) {
    print "Key = $key:\n";
    foreach (sort keys %$value) {
        print "\t$_ =&gt; $value-&gt;{$_}\n";
    }
  }
  # changing data
  $h{'id1'}-&gt;{'field1'} = 'new value';
  $h{'id1'} = { field1 =&gt; 'newer value',
                field2 =&gt; 'even newer value',
                field3 =&gt; "so new it's squeaky clean" };
  # other functions
  tied(%h)-&gt;commit;
  tied(%h)-&gt;rollback;
  tied(%h)-&gt;select_where('price &gt; 1.20');
  @fieldnames = tied(%h)-&gt;fields;
  $dbh = tied(%h)-&gt;dbh;</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to tie Perl associative arrays (hashes) to SQL databases using the DBI interface. The tied hash is associated with a table in a local or networked database. One column becomes the hash key. Each row of the table becomes an associative array, from which individual fields can be set or retrieved.</p> <h2>USING THE MODULE</h2>
<p>To use this module, you must have the DBI interface and at least one DBD (database driver) installed. Make sure that your database is up and running, and that you can connect to it and execute queries using DBI.</p> <h3>Creating the tie</h3>
<pre>   tie %var,'Tie::DBI',[database,table,keycolumn] [,\%options]
</pre>
<p>Tie a variable to a database by providing the variable name, the tie interface (always &quot;Tie::DBI&quot;), the data source name, the table to tie to, and the column to use as the hash key. You may also pass various flags to the interface in an associative array.</p>
<dl> 
<dt>database</dt> 
<dd>The database may either be a valid DBI-style data source string of the form &quot;dbi:driver:database_name[:other information]&quot;, or a database handle that has previously been opened. See the documentation for DBI and your DBD driver for details. Because the initial &quot;dbi&quot; is always present in the data source, Tie::DBI will add it for you if necessary. <p>Note that some drivers (Oracle in particular) have an irritating habit of appending blanks to the end of fixed-length fields. This will screw up Tie::DBI's routines for getting key names. To avoid this you should create the database handle with a <b>ChopBlanks</b> option of TRUE. You should also use a <b>PrintError</b> option of true to avoid complaints during STORE and LISTFIELD calls.</p> </dd> 
<dt>table</dt> 
<dd>The table in the database to bind to. The table must previously have been created with a SQL CREATE statement. This module will not create tables for you or modify the schema of the database.</dd> 
<dt>key</dt> 
<dd>The column to use as the hash key. This column must prevoiusly have been defined when the table was created. In order for this module to work correctly, the key column <i>must</i> be declared unique and not nullable. For best performance, the column should be also be declared a key. These three requirements are automatically satisfied for primary keys.</dd>
</dl>
<p>It is possible to omit the database, table and keycolumn arguments, in which case the module tries to retrieve the values from the options array. The options array contains a set of option/value pairs. If not provided, defaults are assumed. The options are:</p>
<dl> 
<dt>user</dt> 
<dd>Account name to use for database authentication, if necessary. Default is an empty string (no authentication necessary).</dd> 
<dt>password</dt> 
<dd>Password to use for database authentication, if necessary. Default is an empty string (no authentication necessary).</dd> 
<dt>db</dt> 
<dd>The database to bind to the hash, if not provided in the argument list. It may be a DBI-style data source string, or a previously-opened database handle.</dd> 
<dt>table</dt> 
<dd>The name of the table to bind to the hash, if not provided in the argument list.</dd> 
<dt>key</dt> 
<dd>The name of the column to use as the hash key, if not provided in the argument list.</dd> 
<dt>CLOBBER (default 0)</dt> 
<dd>This controls whether the database is writable via the bound hash. A zero value (the default) makes the database essentially read only. An attempt to store to the hash will result in a fatal error. A CLOBBER value of 1 will allow you to change individual fields in the database, and to insert new records, but not to delete entire records. A CLOBBER value of 2 allows you to delete records, but not to erase the entire table. A CLOBBER value of 3 or higher will allow you to erase the entire table.  <pre>    Operation                       Clobber      Comment
    $i = $h{strawberries}-&gt;{price}     0       All read operations
    $h{strawberries}-&gt;{price} += 5     1       Update fields
    $h{bananas}={price=&gt;23,quant=&gt;3}   1       Add records
    delete $h{strawberries}            2       Delete records
    %h = ()                            3       Clear entire table
    undef %h                           3       Another clear operation
    </pre> <p>All database operations are contingent upon your access privileges. If your account does not have write permission to the database, hash store operations will fail despite the setting of CLOBBER.</p> </dd> 
<dt>AUTOCOMMIT (default 1)</dt> 
<dd>If set to a true value, the &quot;autocommit&quot; option causes the database driver to commit after every store statement. If set to a false value, this option will not commit to the database until you explicitly call the Tie::DBI <b>commit()</b> method. <p>The autocommit option defaults to true.</p> </dd> 
<dt>DEBUG (default 0)</dt> 
<dd>When the DEBUG option is set to a non-zero value the module will echo the contents of SQL statements and other debugging information to standard error. Higher values of DEBUG result in more verbose (and annoying) output.</dd> 
<dt>WARN (default 1)</dt> 
<dd>If set to a non-zero value, warns of illegal operations, such as attempting to delete the value of the key column. If set to a zero value, these errors will be ignored silently.</dd> 
<dt>CASESENSITIV (default 0)</dt> 
<dd>If set to a non-zero value, all Fieldnames are casesensitiv. Keep in mind, that your database has to support casesensitiv Fields if you want to use it.</dd>
</dl> <h2>USING THE TIED ARRAY</h2>
<p>The tied array represents the database table. Each entry in the hash is a record, keyed on the column chosen in the <b>tie()</b> statement. Ordinarily this will be the table's primary key, although any unique column will do.</p>
<p>Fetching an individual record returns a reference to a hash of field names and values. This hash reference is itself a tied object, so that operations on it directly affect the database.</p> <h3>Fetching information</h3>
<p>In the following examples, we will assume a database table structured like this one:</p>

<pre>                    -produce-
    produce_id    price   quantity   description
    strawberries  1.20    8          Fresh Maine strawberries
    apricots      0.85    2          Ripe Norwegian apricots
    bananas       1.30    28         Sweet Alaskan bananas
    kiwis         1.50    9          Juicy New York kiwi fruits
    eggs          1.00   12          Farm-fresh Atlantic eggs
</pre>
<p>We tie the variable %produce to the table in this way:</p>

<pre>    tie %produce,'Tie::DBI',{db    =&gt; 'mysql:stock',
                           table =&gt; 'produce',
                           key   =&gt; 'produce_id',
                           CLOBBER =&gt; 2 # allow most updates
                           };
</pre>
<p>We can get the list of keys this way:</p>

<pre>    print join(&quot;,&quot;,keys %produce);
       =&gt; strawberries,apricots,bananas,kiwis
</pre>
<p>Or get the price of eggs thusly:</p>

<pre>    $price = $produce{eggs}-&gt;{price};
    print &quot;The price of eggs = $price&quot;;
        =&gt; The price of eggs = 1.2
</pre>
<p>String interpolation works as you would expect:</p>

<pre>    print &quot;The price of eggs is still $produce{eggs}-&gt;{price}&quot;
        =&gt; The price of eggs is still 1.2
</pre>
<p>Various types of syntactic sugar are allowed. For example, you can refer to $produce{eggs}{price} rather than $produce{eggs}-&gt;{price}. Array slices are fully supported as well:</p>

<pre>    ($apricots,$kiwis) = @produce{apricots,kiwis};
    print &quot;Kiwis are $kiwis-&gt;{description};
        =&gt; Kiwis are Juicy New York kiwi fruits
    ($price,$description) = @{$produce{eggs}}{price,description};
        =&gt; (2.4,'Farm-fresh Atlantic eggs')
</pre>
<p>If you provide the tied hash with a comma-delimited set of record names, and you are <b>not</b> requesting an array slice, then the module does something interesting. It generates a single SQL statement that fetches the records from the database in a single pass (rather than the multiple passes required for an array slice) and returns the result as a reference to an array. For many records, this can be much faster. For example:</p>

<pre>     $result = $produce{apricots,bananas};
         =&gt; ARRAY(0x828a8ac)
     ($apricots,$bananas) = @$result;
     print &quot;The price of apricots is $apricots-&gt;{price}&quot;;
         =&gt; The price of apricots is 0.85
</pre>
<p>Field names work in much the same way:</p>

<pre>     ($price,$quantity) = @{$produce{apricots}{price,quantity}};
     print &quot;There are $quantity apricots at $price each&quot;;
         =&gt; There are 2 apricots at 0.85 each&quot;;
</pre>
<p>Note that this takes advantage of a bit of Perl syntactic sugar which automagically treats $h{'a','b','c'} as if the keys were packed together with the $; pack character. Be careful not to fall into this trap:</p>

<pre>     $result = $h{join( ',', 'apricots', 'bananas' )};
         =&gt; undefined
</pre>
<p>What you really want is this:</p>

<pre>     $result = $h{join( $;, 'apricots', 'bananas' )};
         =&gt; ARRAY(0x828a8ac)
</pre> <h3>Updating information</h3>
<p>If CLOBBER is set to a non-zero value (and the underlying database privileges allow it), you can update the database with new values. You can operate on entire records at once or on individual fields within a record.</p>
<p>To insert a new record or update an existing one, assign a hash reference to the record. For example, you can create a new record in %produce with the key &quot;avocados&quot; in this manner:</p>

<pre>   $produce{avocados} = { price       =&gt; 2.00,
                          quantity    =&gt; 8,
                          description =&gt; 'Choice Irish avocados' };
</pre>
<p>This will work with any type of hash reference, including records extracted from another table or database.</p>
<p>Only keys that correspond to valid fields in the table will be accepted. You will be warned if you attempt to set a field that doesn't exist, but the other fields will be correctly set. Likewise, you will be warned if you attempt to set the key field. These warnings can be turned off by setting the WARN option to a zero value. It is not currently possible to add new columns to the table. You must do this manually with the appropriate SQL commands.</p>
<p>The same syntax can be used to update an existing record. The fields given in the hash reference replace those in the record. Fields that aren't explicitly listed in the hash retain their previous values. In the following example, the price and quantity of the &quot;kiwis&quot; record are updated, but the description remains the same:</p>

<pre>    $produce{kiwis} = { price=&gt;1.25,quantity=&gt;20 };
</pre>
<p>You may update existing records on a field-by-field manner in the natural way:</p>

<pre>    $produce{eggs}{price} = 1.30;
    $produce{eggs}{price} *= 2;
    print &quot;The price of eggs is now $produce{eggs}{price}&quot;;
        =&gt; The price of eggs is now 2.6.
</pre>
<p>Obligingly enough, you can use this syntax to insert new records too, as in $produce{mangoes}{description}=&quot;Sun-ripened Idaho mangoes&quot;. However, this type of update is inefficient because a separate SQL statement is generated for each field. If you need to update more than one field at a time, use the record-oriented syntax shown earlier. It's much more efficient because it gets the work done with a single SQL command.</p>
<p>Insertions and updates may fail for any of a number of reasons, most commonly:</p>
<dl> 
<dt>1. You do not have sufficient privileges to update the database</dt> 
 
<dt>2. The update would violate an integrity constraint, such as making a non-nullable field null, overflowing a numeric field, storing a string value in a numeric field, or violating a uniqueness constraint.</dt> 

</dl>
<p>The module dies with an error message when it encounters an error during an update. To trap these erorrs and continue processing, wrap the update an <b>eval()</b>.</p> <h3>Other functions</h3>
<p>The tie object supports several useful methods. In order to call these methods, you must either save the function result from the <b>tie()</b> call (which returns the object), or call <b>tied()</b> on the tie variable to recover the object.</p>
<dl> 
<dt><b>connect()</b>, <b>error()</b>, <b>errstr()</b></dt> 
<dd>These are low-level class methods. <b>Connect()</b> is responsible for establishing the connection with the DBI database. <b>Errstr()</b> and <b>error()</b> return $DBI::errstr and $DBI::error respectively. You may may override these methods in subclasses if you wish. For example, replace <b>connect()</b> with this code in order to use persistent database connections in Apache modules:  <pre> use Apache::DBI;  # somewhere in the declarations
 sub connect {
 my ($class,$dsn,$user,$password,$options) = @_;
    return Apache::DBI-&gt;connect($dsn,$user,
                                $password,$options);
 }
    </pre> </dd> 
<dt><b>commit()</b></dt> 
<dd> <pre>   (tied %produce)-&gt;commit();
    </pre> <p>When using a database with the autocommit option turned off, values that are stored into the hash will not become permanent until <b>commit()</b> is called. Otherwise they are lost when the application terminates or the hash is untied.</p> <p>Some SQL databases don't support transactions, in which case you will see a warning message if you attempt to use this function.</p> </dd> 
<dt><b>rollback()</b></dt> 
<dd> <pre>   (tied %produce)-&gt;rollback();
    </pre> <p>When using a database with the autocommit option turned off, this function will roll back changes to the database to the state they were in at the last <b>commit()</b>. This function has no effect on database that don't support transactions.</p> </dd> 
<dt><b>select_where()</b></dt> 
<dd> <pre>   @keys=(tied %produce)-&gt;select_where('price &gt; 1.00 and quantity &lt; 10');
    </pre> <p>This executes a limited form of select statement on the tied table and returns a list of records that satisfy the conditions. The argument you provide should be the contents of a SQL WHERE clause, minus the keyword &quot;WHERE&quot; and everything that ordinarily precedes it. Anything that is legal in the WHERE clause is allowed, including function calls, ordering specifications, and sub-selects. The keys to those records that meet the specified conditions are returned as an array, in the order in which the select statement returned them.</p> <p>Don't expect too much from this function. If you want to execute a complex query, you're better off using the database handle (see below) to make the SQL query yourself with the DBI interface.</p> </dd> 
<dt><b>dbh()</b></dt> 
<dd> <pre>   $dbh = (tied %produce)-&gt;dbh();
    </pre> <p>This returns the tied hash's underlying database handle. You can use this handle to create and execute your own SQL queries.</p> </dd> 
<dt>CLOBBER, DEBUG, WARN</dt> 
<dd>You can get and set the values of CLOBBER, DEBUG and WARN by directly accessing the object's hash:  <pre>    (tied %produce)-&gt;{DEBUG}++;
    </pre> <p>This lets you change the behavior of the tied hash on the fly, such as temporarily granting your program write permission.</p> <p>There are other variables there too, such as the name of the key column and database table. Change them at your own risk!</p> </dd>
</dl> <h2>PERFORMANCE</h2>
<p>What is the performance hit when you use this module rather than the direct DBI interface? It can be significant. To measure the overhead, I used a simple benchmark in which Perl parsed a 6180 word text file into individual words and stored them into a database, incrementing the word count with each store. The benchmark then read out the words and their counts in an <b>each()</b> loop. The database driver was mySQL, running on a 133 MHz Pentium laptop with Linux 2.0.30. I compared Tie::RDBM, to DB_File, and to the same task using vanilla DBI SQL statements. The results are shown below:</p>

<pre>              UPDATE         FETCH
  Tie::DBI      70 s        6.1  s
  Vanilla DBI   14 s        2.0  s
  DB_File        3 s        1.06 s
</pre>
<p>There is about a five-fold penalty for updates, and a three-fold penalty for fetches when using this interface. Some of the penalty is due to the overhead for creating sub-objects to handle individual fields, and some of it is due to the inefficient way the store and fetch operations are implemented. For example, using the tie interface, a statement like $h{record}{field}++ requires as much as four trips to the database: one to verify that the record exists, one to fetch the field, and one to store the incremented field back. If the record doesn't already exist, an additional statement is required to perform the insertion. I have experimented with cacheing schemes to reduce the number of trips to the database, but the overhead of maintaining the cache is nearly equal to the performance improvement, and cacheing raises a number of potential concurrency problems.</p>
<p>Clearly you would not want to use this interface for applications that require a large number of updates to be processed rapidly.</p>  <h2>BUGS</h2>
<p>The <b>each()</b> call produces a fatal error when used with the Sybase driver to access Microsoft SQL server. This is because this server only allows one query to be active at a given time. A workaround is to use <b>keys()</b> to fetch all the keys yourself. It is not known whether real Sybase databases suffer from the same problem.</p>
<p>The <b>delete()</b> operator will not work correctly for setting field values to null with DBD::CSV or with DBD::Pg. CSV files do not have a good conception of database nulls. Instead you will set the field to an empty string. DBD::Pg just seems to be broken in this regard.</p> <h2>AUTHOR</h2>
<p>Lincoln Stein, lstein@cshl.org</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (c) 1998, Lincoln D. Stein
</pre>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AVAILABILITY</h2>
<p>The latest version can be obtained from:</p>

<pre>   http://www.genome.wi.mit.edu/~lstein/Tie-DBI/
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3), <b>Tie::RDBM</b>(3)</p>
