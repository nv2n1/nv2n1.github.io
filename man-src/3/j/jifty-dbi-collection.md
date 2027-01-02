---
title: "Jifty::DBI::Collection(3)"
name: "jifty-dbi-collection"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-collection/"
description: "Jifty::DBI::Collection – Encapsulate SQL queries and rows in simple perl objects"
---

<p>Jifty::DBI::Collection – Encapsulate SQL queries and rows in simple perl objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Jifty::DBI::Collection;
  package My::ThingCollection;
  use base qw/Jifty::DBI::Collection/;
  package My::Thing;
  use Jifty::DBI::Schema;
  use Jifty::DBI::Record schema {
    column column_1 =&gt; type is 'text';
  };
  package main;
  use Jifty::DBI::Handle;
  my $handle = Jifty::DBI::Handle-&gt;new();
  $handle-&gt;connect( driver =&gt; 'SQLite', database =&gt; "my_test_db" );
  my $collection = My::ThingCollection-&gt;new( handle =&gt; $handle );
  $collection-&gt;limit( column =&gt; "column_1", value =&gt; "matchstring" );
  while ( my $record = $collection-&gt;next ) {
      print $record-&gt;id;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an object-oriented mechanism for retrieving and updating data in a DBI-accessible database.</p>
<p>In order to use this module, you should create a subclass of Jifty::DBI::Collection and a subclass of Jifty::DBI::Record for each table that you wish to access. (See the documentation of Jifty::DBI::Record for more information on subclassing it.)</p>
<p>Your Jifty::DBI::Collection subclass must override &quot;new_item&quot;, and probably should override at least &quot;_init&quot; also; at the very least, &quot;_init&quot; should probably call &quot;_handle&quot; and &quot;_table&quot; to set the database handle (a Jifty::DBI::Handle object) and table name for the class -- see the &quot;SYNOPSIS&quot; for an example.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Jifty::DBI::Collection object and immediately calls &quot;_init&quot; with the same parameters that were passed to &quot;new&quot;. If you haven't overridden _init in your subclass, this means that you should pass in a Jifty::DBI::Handle (or one of its subclasses) like this:</p>

<pre>   my $collection = My::Jifty::DBI::Subclass-&gt;new( handle =&gt; $handle );
</pre>
<p>However, if your subclass overrides &quot;_init&quot; you do not need to take a handle argument, as long as your subclass takes care of calling the &quot;_handle&quot; method somehow. This is useful if you want all of your Jifty::DBI objects to use a shared global handle and don't want to have to explicitly pass it in each time, for example.</p> <h3>_init</h3>
<p>This method is called by new with whatever arguments were passed to &quot;new&quot;. By default, it takes a &quot;Jifty::DBI::Handle&quot; object as a &quot;handle&quot; argument and calls &quot;_handle&quot; with that.</p> <h3>clean_slate</h3>
<p>This completely erases all the data in the object. It's useful if a subclass is doing funky stuff to keep track of a search and wants to reset the object's data without losing its own data; it's probably cleaner to accomplish that in a different way, though.</p> <h3>implicit_clauses</h3>
<p>Called by &quot;clean_slate&quot; to set up any implicit clauses that the collection <b>always</b> has. Defaults to doing nothing. Is passed the paramhash passed into &quot;new&quot;.</p> <h3>_handle [DBH]</h3>
<p>Get or set this object's Jifty::DBI::Handle object.</p> <h3>_do_search</h3>
<p>This internal private method actually executes the search on the database; it is called automatically the first time that you actually need results (such as a call to &quot;next&quot;).</p> <h3>add_record RECORD</h3>
<p>Adds a record object to this collection.</p>
<p>This method automatically sets our &quot;must redo search&quot; flag to 0 and our &quot;we have limits&quot; flag to 1.</p>
<p>Without those two flags, counting the number of items wouldn't work.</p> <h3>_record_count</h3>
<p>This private internal method returns the number of Jifty::DBI::Record objects saved as a result of the last query.</p> <h3>_do_count</h3>
<p>This internal private method actually executes a counting operation on the database; it is used by &quot;count&quot; and &quot;count_all&quot;.</p> <h3>_apply_limits STATEMENTREF</h3>
<p>This routine takes a reference to a scalar containing an SQL statement. It massages the statement to limit the returned rows to only &quot;$self-&gt;rows_per_page&quot; rows, skipping &quot;$self-&gt;first_row&quot; rows. (That is, if rows are numbered starting from 0, row number &quot;$self-&gt;first_row&quot; will be the first row returned.) Note that it probably makes no sense to set these variables unless you are also enforcing an ordering on the rows (with &quot;order_by&quot;, say).</p> <h3>_distinct_query STATEMENTREF</h3>
<p>This routine takes a reference to a scalar containing an SQL statement. It massages the statement to ensure a distinct result set is returned.</p> <h3>_build_joins</h3>
<p>Build up all of the joins we need to perform this query.</p> <h3>_is_joined</h3>
<p>Returns true if this collection will be joining multiple tables together.</p> <h3>_is_distinctly_joined</h3>
<p>Returns true if this collection is joining multiple table, but is joining other table's distinct fields, hence resulting in distinct resultsets. The behaviour is undefined if called on a non-joining collection.</p> <h3>_is_limited</h3>
<p>If we've limited down this search, return true. Otherwise, return false.</p>
<p>1 means &quot;we have limits&quot; &quot;-1&quot; means &quot;we should return all rows. We want no where clause&quot; 0 means &quot;no limits have been applied yet.</p> <h3>build_select_query</h3>
<p>Builds a query string for a &quot;SELECT rows from Tables&quot; statement for this collection</p> <h3>query_columns</h3>
<p>The columns that the query would load for result items. By default it's everything.</p> <h3>class_and_column_for_alias</h3>
<p>Takes the alias you've assigned to a prefetched related object. Returns the class of the column we've declared that alias prefetches.</p> <h3>prefetch PARAMHASH</h3>
<p>Prefetches properties of a related table, in the same query. Possible keys in the paramhash are:</p>
<dl> 
<dt>name</dt> 
<dd>This argument is required; it specifies the name of the collection or record that is to be prefetched. If the name matches a column with a &quot;refers_to&quot; relationship, the other arguments can be inferred, and this is the only parameter which needs to be passed. <p>It is possible to pass values for &quot;name&quot; which are not real columns in the model; these, while they won't be accessible by calling &quot;$record-&gt; <i>columnname</i>&quot; on records in this collection, will still be accessible by calling &quot;$record-&gt;prefetched( <i>columnname</i> )&quot;.</p> </dd> 
<dt>reference</dt> 
<dd>Specifies the series of column names to traverse to extract the information. For instance, if groups referred to multiple users, and users referred to multiple phone numbers, then providing &quot;users.phones&quot; would do the two necessary joins to produce a phone collection for all users in each group. <p>This option defaults to the name, and is irrelevant if an &quot;alias&quot; is provided.</p> </dd> 
<dt>alias</dt> 
<dd>Specifies an alias which has already been joined to this collection as the source of the prefetched data. &quot;class&quot; will also need to be specified.</dd> 
<dt>class</dt> 
<dd>Specifies the class of the data to preload. This is only necessary if &quot;alias&quot; is provided, and &quot;name&quot; is not the name of a column which provides &quot;refers_to&quot; information.</dd>
</dl>
<p>For backwards compatibility, &quot;prefetch&quot; can instead be called with &quot;alias&quot; and &quot;name&quot; as its two arguments, instead of a paramhash.</p> <h3>find_column NAMES</h3>
<p>Tales a chained list of column names, where all but the last element is the name of a column on the previous class which refers to the next collection or record. Returns a list of Jifty::DBI::Column objects for the list.</p> <h3>find_class NAMES</h3>
<p>Tales a chained list of column names, where each element is the name of a column on the previous class which refers to the next collection or record. Returns an instance of the ending class, followed by the list of Jifty::DBI::Column objects traversed to get there.</p> <h3>resolve_join COLUMNS</h3>
<p>Takes a chained list of Jifty::DBI::Column objects, and performs the requisite joins to join all of them. Returns the alias of the last join.</p> <h3>distinct_required</h3>
<p>Returns true if Jifty::DBI expects that this result set will end up with repeated rows and should be &quot;condensed&quot; down to a single row for each unique primary key.</p>
<p>Out of the box, this method returns true if you've joined to another table. To add additional logic, feel free to override this method in your subclass.</p>
<p>XXX TODO: it should be possible to create a better heuristic than the simple &quot;is it joined?&quot; question we're asking now. Something along the lines of &quot;are we joining this table to something that is not the other table's primary key&quot;</p> <h3>build_select_count_query</h3>
<p>Builds a SELECT statement to find the number of rows this collection <br/> would find.</p> <h3>do_search</h3>
<p>&quot;Jifty::DBI::Collection&quot; usually does searches &quot;lazily&quot;. That is, it does a &quot;SELECT COUNT&quot; or a &quot;SELECT&quot; on the fly the first time you ask for results that would need one or the other. Sometimes, you need to display a count of results found before you iterate over a collection, but you know you're about to do that too. To save a bit of wear and tear on your database, call &quot;do_search&quot; before that &quot;count&quot;.</p> <h3>next</h3>
<p>Returns the next row from the set as an object of the type defined by sub new_item. When the complete set has been iterated through, returns undef and resets the search such that the following call to &quot;next&quot; will start over with the first item retrieved from the database.</p>
<p>You may also call this method via the built-in iterator syntax. The two lines below are equivalent:</p>

<pre>    while ($_ = $collection-&gt;next) { ... }
    while (&lt;$collection&gt;) { ... }
</pre> <h3>peek</h3>
<p>Exactly the same as next, only it doesn't move the iterator.</p> <h3>goto_first_item</h3>
<p>Starts the recordset counter over from the first item. The next time you call &quot;next&quot;, you'll get the first item returned by the database, as if you'd just started iterating through the result set.</p> <h3>goto_item</h3>
<p>Takes an integer, n. Sets the record counter to n. the next time you call &quot;next&quot;, you'll get the nth item.</p> <h3>first</h3>
<p>Returns the first item</p> <h3>last</h3>
<p>Returns the last item</p> <h3>distinct_column_values</h3>
<p>Takes a column name and returns distinct values of the column. Only values in the current collection are returned.</p>
<p>Optional arguments are &quot;max&quot; and &quot;sort&quot; to limit number of values returned and it makes sense to sort results.</p>

<pre>    $col-&gt;distinct_column_values('column');
    $col-&gt;distinct_column_values(column =&gt; 'column');
    $col-&gt;distinct_column_values('column', max =&gt; 10, sort =&gt; 'asc');
</pre> <h3>items_array_ref</h3>
<p>Return a reference to an array containing all objects found by this search.</p>
<p>You may also call this method via the built-in array dereference syntax. The two lines below are equivalent:</p>

<pre>    for (@{$collection-&gt;items_array_ref}) { ... }
    for (@$collection) { ... }
</pre> <h3>new_item</h3>
<p>Should return a new object of the correct type for the current collection. &quot;record_class&quot; method is used to determine class of the object.</p>
<p>Each record class at least once is loaded using require. This method is called each time a record fetched so load attempts are cached to avoid penalties. If you're sure that all record classes are loaded before first use then you can override this method.</p> <h3>record_class</h3>
<p>Returns the record class which this is a collection of; override this to subclass. Or, pass it the name of a class as an argument after creating a &quot;Jifty::DBI::Collection&quot; object to create an 'anonymous' collection class.</p>
<p>If you haven't specified a record class, this returns a best guess at the name of the record class for this collection.</p>
<p>It uses a simple heuristic to determine the record class name -- It chops &quot;Collection&quot; or &quot;s&quot; off its own name. If you want to name your records and collections differently, go right ahead, but don't say we didn't warn you.</p> <h3>redo_search</h3>
<p>Takes no arguments. Tells Jifty::DBI::Collection that the next time it is asked for a record, it should re-execute the query.</p> <h3>unlimit</h3>
<p>Unlimit clears all restrictions on this collection and resets it to a &quot;default&quot; pristine state. Note, in particular, that this means &quot;unlimit&quot; will erase ordering and grouping metadata. To find all rows without resetting this metadata, use the &quot;find_all_rows&quot; method.</p> <h3>find_all_rows</h3>
<p>&quot;find_all_rows&quot; instructs this collection class to return all rows in the table. (It removes the WHERE clause from your query).</p> <h3>limit</h3>
<p>Takes a hash of parameters with the following keys:</p>
<dl> 
<dt>table</dt> 
<dd>Can be set to something different than this table if a join is wanted (that means we can't do recursive joins as for now).</dd> 
<dt>alias</dt> 
<dd>Unless alias is set, the join criteria will be taken from EXT_LINKcolumn and INT_LINKcolumn and added to the criteria. If alias is set, new criteria about the foreign table will be added.</dd> 
<dt>column</dt> 
<dd>Column to be checked against.</dd> 
<dt>value</dt> 
<dd>Should always be set and will always be quoted. If the value is a subclass of Jifty::DBI::Object, the value will be interpreted to be the object's id.</dd> 
<dt>operator</dt> 
<dd>operator is the SQL operator to use for this phrase. Possible choices include:</dd>
</dl> <dl> 
<dt>&quot;=&quot;</dt> 
 
<dt>&quot;!=&quot;</dt> 
<dd>Any other standard SQL comparison operators that your underlying database supports are also valid.</dd> 
<dt>&quot;LIKE&quot;</dt> 
 
<dt>&quot;NOT LIKE&quot;</dt> 
 
<dt>&quot;MATCHES&quot;</dt> 
<dd>MATCHES is like LIKE, except it surrounds the value with % signs.</dd> 
<dt>&quot;starts_with&quot;</dt> 
<dd>starts_with is like LIKE, except it only appends a % at the end of the string</dd> 
<dt>&quot;ends_with&quot;</dt> 
<dd>ends_with is like LIKE, except it prepends a % to the beginning of the string</dd> 
<dt>&quot;IN&quot;</dt> 
<dd>IN matches a column within a set of values. The value specified in the limit should be an array reference of values.</dd> 
<dt>&quot;IS&quot;</dt> 
 
<dt>&quot;IS NOT&quot;</dt> 
<dd>This is useful for when you wish to match columns that contain NULL (or ones that don't). Use this operator and a value of &quot;NULL&quot;.</dd>
</dl> 
<dl> 
<dt>escape</dt> 
<dd>If you need to escape wildcard characters (usually _ or %) in the value *explicitly* with &quot;ESCAPE&quot;, set the escape character here. Note that backslashes may require special treatment (e.g. Postgres dislikes \ or \\ in queries unless we use the E'' syntax).</dd> 
<dt>entry_aggregator</dt> 
<dd>Can be AND or OR (or anything else valid to aggregate two clauses in SQL)</dd> 
<dt>case_sensitive</dt> 
<dd>on some databases, such as postgres, setting case_sensitive to 1 will make this search case sensitive. Note that this flag is ignored if the column is numeric.</dd>
</dl> <h3>open_paren CLAUSE</h3>
<p>Places an open parenthesis at the current location in the given &quot;CLAUSE&quot;. Note that this can be used for Deep Magic, and has a high likelihood of allowing you to construct malformed SQL queries. Its interface will probably change in the near future, but its presence allows for arbitrarily complex queries.</p>
<p>Here's an example, to construct a SQL WHERE clause roughly equivalent to (depending on your SQL dialect):</p>

<pre>  parent = 12 AND task_type = 'action' 
      AND (status = 'open' 
          OR (status = 'done' 
              AND completed_on &gt;= '2008-06-26 11:39:22'))
</pre>
<p>You can use sub-clauses and &quot;open_paren&quot; and &quot;close_paren&quot; as follows:</p>

<pre>  $col-&gt;limit( column =&gt; 'parent', value =&gt; 12 );
  $col-&gt;limit( column =&gt; 'task_type', value =&gt; 'action' );
  $col-&gt;open_paren(&quot;my_clause&quot;);
  $col-&gt;limit( subclause =&gt; &quot;my_clause&quot;, column =&gt; 'status', value =&gt; 'open' );
  $col-&gt;open_paren(&quot;my_clause&quot;);
  $col-&gt;limit( subclause =&gt; &quot;my_clause&quot;, column =&gt; 'status', 
      value =&gt; 'done', entry_aggregator =&gt; 'OR' );
  $col-&gt;limit( subclause =&gt; &quot;my_clause&quot;, column =&gt; 'completed_on',
      operator =&gt; '&gt;=', value =&gt; '2008-06-26 11:39:22' );
  $col-&gt;close_paren(&quot;my_clause&quot;);
  $col-&gt;close_paren(&quot;my_clause&quot;);
</pre>
<p>Where the &quot;my_clause&quot; can be any name you choose.</p> <h3>close_paren CLAUSE</h3>
<p>Places a close parenthesis at the current location in the given &quot;CLAUSE&quot;. Note that this can be used for Deep Magic, and has a high likelihood of allowing you to construct malformed SQL queries. Its interface will probably change in the near future, but its presence allows for arbitrarily complex queries.</p> <h3>order_by_cols DEPRECATED</h3>
<p>*DEPRECATED*. Use &quot;order_by&quot; method.</p> <h3>order_by EMPTY|HASH|ARRAY_OF_HASHES</h3>
<p>Orders the returned results by column(s) and/or function(s) on column(s).</p>
<p>Takes a paramhash of &quot;alias&quot;, &quot;column&quot; and &quot;order&quot; or &quot;function&quot; and &quot;order&quot;. &quot;alias&quot; defaults to main. &quot;order&quot; defaults to ASC(ending), DES(cending) is also a valid value. &quot;column&quot; and &quot;function&quot; have no default values.</p>
<p>Use &quot;function&quot; instead of &quot;alias&quot; and &quot;column&quot; to order by the function value. Note that if you want use a column as argument of the function then you have to build correct reference with alias in the &quot;alias.column&quot; format.</p>
<p>If you specify &quot;function&quot; and &quot;column&quot;, the column (and &quot;alias&quot;) will be wrapped in the function. This is useful for simple functions like &quot;min&quot; or &quot;lower&quot;.</p>
<p>Use array of hashes to order by many columns/functions.</p>
<p>Calling this <i>sets</i> the ordering, it doesn't refine it. If you want to keep previous ordering, use &quot;add_order_by&quot;.</p>
<p>The results would be unordered if method called without arguments.</p>
<p>Returns the current list of columns.</p> <h3>add_order_by EMPTY|HASH|ARRAY_OF_HASHES</h3>
<p>Same as order_by, except it will not reset the ordering you have already set.</p> <h3>clear_order_by</h3>
<p>Clears whatever would normally get set in the ORDER BY clause.</p> <h3>_order_clause</h3>
<p>returns the ORDER BY clause for the search.</p> <h3>group_by_cols DEPRECATED</h3>
<p>*DEPRECATED*. Use group_by method.</p> <h3>group_by EMPTY|HASH|ARRAY_OF_HASHES</h3>
<p>Groups the search results by column(s) and/or function(s) on column(s).</p>
<p>Takes a paramhash of &quot;alias&quot; and &quot;column&quot; or &quot;function&quot;. &quot;alias&quot; defaults to main. &quot;column&quot; and &quot;function&quot; have no default values.</p>
<p>Use &quot;function&quot; instead of &quot;alias&quot; and &quot;column&quot; to group by the function value. Note that if you want use a column as argument of the function then you have to build correct reference with alias in the &quot;alias.column&quot; format.</p>
<p>Use array of hashes to group by many columns/functions.</p>
<p>The method is EXPERIMENTAL and subject to change.</p> <h3>_group_clause</h3>
<p>Private function to return the &quot;GROUP BY&quot; clause for this query.</p> <h3>new_alias table_OR_CLASS</h3>
<p>Takes the name of a table or a Jifty::DBI::Record subclass. Returns the string of a new Alias for that table, which can be used to Join tables or to limit what gets found by a search.</p> <h3>join</h3>
<p>Join instructs Jifty::DBI::Collection to join two tables.</p>
<p>The standard form takes a paramhash with keys &quot;alias1&quot;, &quot;column1&quot;, &quot;alias2&quot; and &quot;column2&quot;. &quot;alias1&quot; and &quot;alias2&quot; are column aliases obtained from $self-&gt;new_alias or a $self-&gt;limit. &quot;column1&quot; and &quot;column2&quot; are the columns in &quot;alias1&quot; and &quot;alias2&quot; that should be linked, respectively. For this type of join, this method has no return value.</p>
<p>Supplying the parameter &quot;type&quot; =&gt; 'left' causes Join to perform a left join. in this case, it takes &quot;alias1&quot;, &quot;column1&quot;, &quot;table2&quot; and &quot;column2&quot;. Because of the way that left joins work, this method needs a table for the second column rather than merely an alias. For this type of join, it will return the alias generated by the join.</p>
<p>The parameter &quot;operator&quot; defaults &quot;=&quot;, but you can specify other operators to join with.</p>
<p>Passing a true value for the &quot;is_distinct&quot; parameter allows one to specify that, despite the join, the original table's rows are will all still be distinct.</p>
<p>Instead of &quot;alias1&quot;/&quot;column1&quot;, it's possible to specify expression, to join &quot;alias2&quot;/&quot;table2&quot; on an arbitrary expression.</p> <h3>set_page_info [per_page =&gt; NUMBER,] [current_page =&gt; NUMBER]</h3>
<p>Sets the current page (one-based) and number of items per page on the pager object, and pulls the number of elements from the collection. This both sets up the collection's Data::Page object so that you can use its calculations, and sets the Jifty::DBI::Collection &quot;first_row&quot; and &quot;rows_per_page&quot; so that queries return values from the selected page.</p>
<p>If a &quot;current_page&quot; of &quot;all&quot; is passed, then paging is basically disabled (by setting &quot;per_page&quot; to the number of entries, and &quot;current_page&quot; to 1)</p> <h3>rows_per_page</h3>
<p>limits the number of rows returned by the database. Optionally, takes an integer which restricts the # of rows returned in a result Returns the number of rows the database should display.</p> <h3>first_row</h3>
<p>Get or set the first row of the result set the database should return. Takes an optional single integer argument. Returns the currently set integer first row that the database should return.</p> <h3>_items_counter</h3>
<p>Returns the current position in the record set.</p> <h3>count</h3>
<p>Returns the number of records in the set.</p> <h3>count_all</h3>
<p>Returns the total number of potential records in the set, ignoring any limit_clause.</p> <h3>is_last</h3>
<p>Returns true if the current row is the last record in the set.</p> <h3>DEBUG</h3>
<p>Gets/sets the DEBUG flag.</p> <h3>column</h3>
<p>Normally a collection object contains record objects populated with all columns in the database, but you can restrict the records to only contain some particular columns, by calling the &quot;column&quot; method once for each column you are interested in.</p>
<p>Takes a hash of parameters; the &quot;column&quot;, &quot;table&quot; and &quot;alias&quot; keys means the same as in the &quot;limit&quot; method. A special &quot;function&quot; key may contain one of several possible kinds of expressions:</p>
<dl> 
<dt>&quot;DISTINCT COUNT&quot;</dt> 
<dd>Same as &quot;COUNT(DISTINCT ?)&quot;.</dd> 
<dt>Expression with &quot;?&quot; in it</dt> 
<dd>The &quot;?&quot; is substituted with the column name, then passed verbatim to the underlying &quot;SELECT&quot; statement.</dd> 
<dt>Expression with &quot;(&quot; in it</dt> 
<dd>The expression is passed verbatim to the underlying &quot;SELECT&quot;.</dd> 
<dt>Any other expression</dt> 
<dd>The expression is taken to be a function name. For example, &quot;SUM&quot; means the same thing as SUM(?).</dd>
</dl> <h3>columns LIST</h3>
<p>Specify that we want to load only the columns in LIST, which should be a list of column names.</p> <h3>columns_in_db table</h3>
<p>Return a list of columns in table, in lowercase.</p>
<p>TODO: Why are they in lowercase?</p> <h3>has_column { table =&gt; undef, column =&gt; undef }</h3>
<p>Returns true if table has column column. Return false otherwise</p> <h3>table [table]</h3>
<p>If called with an argument, sets this collection's table.</p>
<p>Always returns this collection's table.</p> <h3>clone</h3>
<p>Returns copy of the current object with all search restrictions.</p> <h3>_cloned_attributes</h3>
<p>Returns list of the object's fields that should be copied.</p>
<p>If your subclass store references in the object that should be copied while cloning then you probably want override this method and add own values to the list.</p> <h3>each CALLBACK</h3>
<p>Executes the callback for each item in the collection. The callback receives as arguments each record, its zero-based index, and the collection. The return value of &quot;each&quot; is the original collection.</p>
<p>If the callback returns zero, the iteration ends.</p> <h2>TESTING</h2>
<p>In order to test most of the features of &quot;Jifty::DBI::Collection&quot;, you need to provide &quot;make test&quot; with a test database. For each DBI driver that you would like to test, set the environment variables &quot;JDBI_TEST_FOO&quot;, &quot;JDBI_TEST_FOO_USER&quot;, and &quot;JDBI_TEST_FOO_PASS&quot; to a database name, database username, and database password, where &quot;FOO&quot; is the driver name in all uppercase. You can test as many drivers as you like. (The appropriate &quot;DBD::&quot; module needs to be installed in order for the test to work.) Note that the &quot;SQLite&quot; driver will automatically be tested if &quot;DBD::Sqlite&quot; is installed, using a temporary file as the database. For example:</p>

<pre>  JDBI_TEST_MYSQL=test JDBI_TEST_MYSQL_USER=root JDBI_TEST_MYSQL_PASS=foo \
    JDBI_TEST_PG=test JDBI_TEST_PG_USER=postgres  make test
</pre> <h2>AUTHOR</h2>
<p>Jesse Vincent &lt;jesse@bestpractical.com&gt;, Alex Vandiver &lt;alexmv@bestpractical.com&gt;, Ruslan Zakirov &lt;ruslan.zakirov@gmail.com&gt;</p>
<p>Based on DBIx::SearchBuilder::Collection, whose credits read:</p>

<pre> Jesse Vincent, &lt;jesse@fsck.com&gt;
</pre>
<p>All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI, Jifty::DBI::Handle, Jifty::DBI::Record.</p>
