---
title: "DBIx::SearchBuilder(3)"
name: "dbix-searchbuilder"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder/"
description: "DBIx::SearchBuilder – Encapsulate SQL queries and rows in simple perl objects"
---

<p>DBIx::SearchBuilder – Encapsulate SQL queries and rows in simple perl objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::SearchBuilder;
  package My::Things;
  use base qw/DBIx::SearchBuilder/;
  sub _Init {
      my $self = shift;
      $self-&gt;Table('Things');
      return $self-&gt;SUPER::_Init(@_);
  }
  sub NewItem {
      my $self = shift;
      # MyThing is a subclass of DBIx::SearchBuilder::Record
      return(MyThing-&gt;new);
  }
  package main;
  use DBIx::SearchBuilder::Handle;
  my $handle = DBIx::SearchBuilder::Handle-&gt;new();
  $handle-&gt;Connect( Driver =&gt; 'SQLite', Database =&gt; "my_test_db" );
  my $sb = My::Things-&gt;new( Handle =&gt; $handle );
  $sb-&gt;Limit( FIELD =&gt; "column_1", VALUE =&gt; "matchstring" );
  while ( my $record = $sb-&gt;Next ) {
      # SearchBuilder returns the vanilla value fetched from database drivers. Note
      # that different drivers handle the encoding differently. Check your
      # driver's documentation to get more details.
      print $record-&gt;my_column_name();
  }
  # Show the generated SELECT query, possibly for debugging
  my $QueryString = $sb-&gt;BuildSelectQuery();
  print "Select query is: $QueryString";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an object-oriented mechanism for retrieving and updating data in a DBI-accessible database.</p>
<p>In order to use this module, you should create a subclass of &quot;DBIx::SearchBuilder&quot; and a subclass of &quot;DBIx::SearchBuilder::Record&quot; for each table that you wish to access. (See the documentation of &quot;DBIx::SearchBuilder::Record&quot; for more information on subclassing it.)</p>
<p>Your &quot;DBIx::SearchBuilder&quot; subclass must override &quot;NewItem&quot;, and probably should override at least &quot;_Init&quot; also; at the very least, &quot;_Init&quot; should probably call &quot;_Handle&quot; and &quot;_Table&quot; to set the database handle (a &quot;DBIx::SearchBuilder::Handle&quot; object) and table name for the class. You can try to override just about every other method here, as long as you think you know what you are doing.</p> <h2>METHOD NAMING</h2>
<p>Each method has a lower case alias; '_' is used to separate words. For example, the method &quot;RedoSearch&quot; has the alias &quot;redo_search&quot;.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new SearchBuilder object and immediately calls &quot;_Init&quot; with the same parameters that were passed to &quot;new&quot;. If you haven't overridden &quot;_Init&quot; in your subclass, this means that you should pass in a &quot;DBIx::SearchBuilder::Handle&quot; (or one of its subclasses) like this:</p>

<pre>   my $sb = My::DBIx::SearchBuilder::Subclass-&gt;new( Handle =&gt; $handle );
</pre>
<p>However, if your subclass overrides _Init you do not need to take a Handle argument, as long as your subclass returns an appropriate handle object from the &quot;_Handle&quot; method. This is useful if you want all of your SearchBuilder objects to use a shared global handle and don't want to have to explicitly pass it in each time, for example.</p> <h3>_Init</h3>
<p>This method is called by &quot;new&quot; with whatever arguments were passed to &quot;new&quot;. By default, it takes a &quot;DBIx::SearchBuilder::Handle&quot; object as a &quot;Handle&quot; argument, although this is not necessary if your subclass overrides &quot;_Handle&quot;.</p> <h3>CleanSlate</h3>
<p>This completely erases all the data in the SearchBuilder object. It's useful if a subclass is doing funky stuff to keep track of a search and wants to reset the SearchBuilder data without losing its own data; it's probably cleaner to accomplish that in a different way, though.</p> <h3>Clone</h3>
<p>Returns copy of the current object with all search restrictions.</p> <h3>_ClonedAttributes</h3>
<p>Returns list of the object's fields that should be copied.</p>
<p>If your subclass store references in the object that should be copied while clonning then you probably want override this method and add own values to the list.</p> <h3>_Handle [DBH]</h3>
<p>Get or set this object's DBIx::SearchBuilder::Handle object.</p> <h3>_DoSearch</h3>
<p>This internal private method actually executes the search on the database; it is called automatically the first time that you actually need results (such as a call to &quot;Next&quot;).</p> <h3>AddRecord RECORD</h3>
<p>Adds a record object to this collection.</p> <h3>_RecordCount</h3>
<p>This private internal method returns the number of Record objects saved as a result of the last query.</p> <h3>_DoCount</h3>
<p>This internal private method actually executes a counting operation on the database; it is used by &quot;Count&quot; and &quot;CountAll&quot;.</p> <h3>_DoSearchAndCount</h3>
<p>This internal private method actually executes the search and also counting on the database;</p> <h3>_ApplyLimits STATEMENTREF</h3>
<p>This routine takes a reference to a scalar containing an SQL statement. It massages the statement to limit the returned rows to only &quot;$self-&gt;RowsPerPage&quot; rows, skipping &quot;$self-&gt;FirstRow&quot; rows. (That is, if rows are numbered starting from 0, row number &quot;$self-&gt;FirstRow&quot; will be the first row returned.) Note that it probably makes no sense to set these variables unless you are also enforcing an ordering on the rows (with &quot;OrderByCols&quot;, say).</p> <h3>_DistinctQuery STATEMENTREF</h3>
<p>This routine takes a reference to a scalar containing an SQL statement. It massages the statement to ensure a distinct result set is returned.</p> <h3>_DistinctQueryAndCount STATEMENTREF</h3>
<p>This routine takes a reference to a scalar containing an SQL statement. It massages the statement to ensure a distinct result set and total number of potential records are returned.</p> <h3>_BuildJoins</h3>
<p>Build up all of the joins we need to perform this query.</p> <h3>_isJoined</h3>
<p>Returns true if this SearchBuilder will be joining multiple tables together.</p> <h3>_isLimited</h3>
<p>If we've limited down this search, return true. Otherwise, return false.</p> <h3>_ColumnsForQuery</h3>
<p>Returns the column selection string for use in SELECT statements.</p>
<p>If explicit columns have been added via &quot;Column&quot;, those are returned as-is. If &quot;_select_all_columns&quot; is set on the object, or if the package variable $DBIx::SearchBuilder::PREFER_LAZY_LOAD (controlled by the &quot;SB_PREFER_LAZY_LOAD&quot; environment variable) is false, returns &quot;main.*&quot;. Otherwise introspects the record class's &quot;_ClassAccessible&quot; metadata and excludes columns marked as &quot;lazy_load&quot;, &quot;foreign-collection&quot;, or &quot;record-read&quot;. Falls back to &quot;main.*&quot; if no metadata is available.</p> <h3>SelectAllColumns 1|0</h3>
<p>When set to true, forces selection of all columns (&quot;main.*&quot;), bypassing any &quot;lazy_load&quot; filtering that would otherwise apply when $DBIx::SearchBuilder::PREFER_LAZY_LOAD is enabled. When set to false, restores normal behaviour (&quot;main.*&quot; by default, or &quot;lazy_load&quot; filtering if &quot;PREFER_LAZY_LOAD&quot; is enabled).</p> <h3>BuildSelectQuery PreferBind =&gt; 1|0</h3>
<p>Builds a query string for a &quot;SELECT rows from Tables&quot; statement for this SearchBuilder object. Used internally and can also be handy for debugging. Returns the query as a string.</p>

<pre>    my $QueryString = $self-&gt;BuildSelectQuery();
</pre>
<p>If &quot;PreferBind&quot; is true, the generated query will use bind variables where possible. If &quot;PreferBind&quot; is not passed, it defaults to package variable $DBIx::SearchBuilder::PREFER_BIND, which defaults to $ENV{SB_PREFER_BIND}.</p>
<p>To override global $DBIx::SearchBuilder::PREFER_BIND for current object only, you can also set &quot;_prefer_bind&quot; accordingly, e.g.</p>

<pre>    $sb-&gt;{_prefer_bind} = 1;
</pre> <h3>BuildSelectCountQuery PreferBind =&gt; 1|0</h3>
<p>Builds a SELECT statement to find the number of rows this SearchBuilder object would find.</p> <h3>BuildSelectAndCountQuery PreferBind =&gt; 1|0</h3>
<p>Builds a query string that is a combination of BuildSelectQuery and BuildSelectCountQuery.</p> <h3>Next</h3>
<p>Returns the next row from the set as an object of the type defined by sub NewItem. When the complete set has been iterated through, returns undef and resets the search such that the following call to Next will start over with the first item retrieved from the database.</p> <h3>GotoFirstItem</h3>
<p>Starts the recordset counter over from the first item. The next time you call Next, you'll get the first item returned by the database, as if you'd just started iterating through the result set.</p> <h3>GotoItem</h3>
<p>Takes an integer N and sets the record iterator to N. The first time &quot;Next&quot; is called afterwards, it will return the Nth item found by the search.</p>
<p>You should only call GotoItem after you've already fetched at least one result or otherwise forced the search query to run (such as via &quot;ItemsArrayRef&quot;). If GotoItem is called before the search query is ever run, it will reset the item iterator and &quot;Next&quot; will return the &quot;First&quot; item.</p> <h3>First</h3>
<p>Returns the first item</p> <h3>Last</h3>
<p>Returns the last item</p> <h3>DistinctFieldValues</h3>
<p>Returns list with distinct values of field. Limits on collection are accounted, so collection should be &quot;UnLimit&quot;ed to get values from the whole table.</p>
<p>Takes paramhash with the following keys:</p>
<dl> 
<dt>Field</dt> 
<dd>Field name. Can be first argument without key.</dd> 
<dt>Order</dt> 
<dd>'ASC', 'DESC' or undef. Defines whether results should be sorted or not. By default results are not sorted.</dd> 
<dt>Max</dt> 
<dd>Maximum number of elements to fetch.</dd>
</dl> <h3>ItemsArrayRef</h3>
<p>Return a reference to an array containing all objects found by this search.</p> <h3>NewItem</h3>
<p>NewItem must be subclassed. It is used by DBIx::SearchBuilder to create record objects for each row returned from the database.</p> <h3>RedoSearch</h3>
<p>Takes no arguments. Tells DBIx::SearchBuilder that the next time it's asked for a record, it should requery the database</p> <h3>CombineSearchAndCount 1|0</h3>
<p>Tells DBIx::SearchBuilder if it shall search both records and the total count in a single query.</p> <h3>UnLimit</h3>
<p>UnLimit clears all restrictions and causes this object to return all rows in the primary table.</p> <h3>Limit</h3>
<p>Limit takes a hash of parameters with the following keys:</p>
<dl> 
<dt>TABLE</dt> 
<dd>Can be set to something different than this table if a join is wanted (that means we can't do recursive joins as for now).</dd> 
<dt>ALIAS</dt> 
<dd>Unless ALIAS is set, the join criterias will be taken from EXT_LINKFIELD and INT_LINKFIELD and added to the criterias. If ALIAS is set, new criterias about the foreign table will be added.</dd> 
<dt>LEFTJOIN</dt> 
<dd>To apply the Limit inside the ON clause of a previously created left join, pass this option along with the alias returned from creating the left join. ( This is similar to using the EXPRESSION option when creating a left join but this allows you to refer to the join alias in the expression. )</dd> 
<dt>FIELD</dt> 
<dd>Column to be checked against.</dd> 
<dt>FUNCTION</dt> 
<dd>Function that should be checked against or applied to the FIELD before check. See &quot;CombineFunctionWithField&quot; for rules.</dd> 
<dt>VALUE</dt> 
<dd>Should always be set and will always be quoted.</dd> 
<dt>OPERATOR</dt> 
<dd>OPERATOR is the SQL operator to use for this phrase. Possible choices include:</dd>
</dl> <dl> 
<dt>&quot;=&quot;</dt> 
 
<dt>&quot;!=&quot;</dt> 
 
<dt>&quot;LIKE&quot;</dt> 
<dd>In the case of LIKE, the string is surrounded in % signs. Yes. this is a bug.</dd> 
<dt>&quot;NOT LIKE&quot;</dt> 
 
<dt>&quot;STARTSWITH&quot;</dt> 
<dd>STARTSWITH is like LIKE, except it only appends a % at the end of the string</dd> 
<dt>&quot;ENDSWITH&quot;</dt> 
<dd>ENDSWITH is like LIKE, except it prepends a % to the beginning of the string</dd> 
<dt>&quot;MATCHES&quot;</dt> 
<dd>MATCHES is equivalent to the database's LIKE -- that is, it's actually LIKE, but doesn't surround the string in % signs as LIKE does.</dd> 
<dt>&quot;IN&quot; and &quot;NOT IN&quot;</dt> 
<dd>VALUE can be an array reference or an object inherited from this class. If it's not then it's treated as any other operator and in most cases SQL would be wrong. Values in array are considered as constants and quoted according to QUOTEVALUE. <p>If object is passed as VALUE then its select statement is used. If no &quot;Column&quot; is selected then &quot;id&quot; is used, if more than one selected then warning is issued and first column is used.</p> </dd>
</dl> 
<dl> 
<dt>ENTRYAGGREGATOR</dt> 
<dd>Can be &quot;AND&quot; or &quot;OR&quot; (or anything else valid to aggregate two clauses in SQL). Special value is &quot;none&quot; which means that no entry aggregator should be used. The default value is &quot;OR&quot;.</dd> 
<dt>CASESENSITIVE</dt> 
<dd>on some databases, such as postgres, setting CASESENSITIVE to 1 will make this search case sensitive</dd> 
<dt>SUBCLAUSE</dt> 
<dd>Subclause allows you to assign tags to Limit statements. Statements with matching SUBCLAUSE tags will be grouped together in the final SQL statement. <p>Example:</p> <p>Suppose you want to create Limit statements which would produce results the same as the following SQL:</p>  <pre>   SELECT * FROM Users WHERE EmailAddress OR Name OR RealName OR Email LIKE $query;
    </pre> <p>You would use the following Limit statements:</p>  <pre>    $folks-&gt;Limit( FIELD =&gt; 'EmailAddress', OPERATOR =&gt; 'LIKE', VALUE =&gt; &quot;$query&quot;, SUBCLAUSE =&gt; 'groupsearch');
    $folks-&gt;Limit( FIELD =&gt; 'Name', OPERATOR =&gt; 'LIKE', VALUE =&gt; &quot;$query&quot;, SUBCLAUSE =&gt; 'groupsearch');
    $folks-&gt;Limit( FIELD =&gt; 'RealName', OPERATOR =&gt; 'LIKE', VALUE =&gt; &quot;$query&quot;, SUBCLAUSE =&gt; 'groupsearch');
    </pre> </dd>
</dl> <h3>OrderBy PARAMHASH</h3>
<p>Orders the returned results by ALIAS.FIELD ORDER.</p>
<p>Takes a paramhash of ALIAS, FIELD and ORDER. ALIAS defaults to &quot;main&quot;. FIELD has no default value. ORDER defaults to ASC(ending). DESC(ending) is also a valid value for OrderBy.</p>
<p>FIELD also accepts FUNCTION(FIELD) format.</p> <h3>OrderByCols ARRAY</h3>
<p>OrderByCols takes an array of paramhashes of the form passed to OrderBy. The result set is ordered by the items in the array.</p> <h3>_OrderClause</h3>
<p>returns the ORDER BY clause for the search.</p> <h3>GroupByCols ARRAY_OF_HASHES</h3>
<p>Each hash contains the keys FIELD, FUNCTION and ALIAS. Hash combined into SQL with &quot;CombineFunctionWithField&quot;.</p> <h3>_GroupClause</h3>
<p>Private function to return the &quot;GROUP BY&quot; clause for this query.</p> <h3>NewAlias</h3>
<p>Takes the name of a table and paramhash with TYPE and DISTINCT.</p>
<p>Use TYPE equal to &quot;LEFT&quot; to indicate that it's LEFT JOIN. Old style way to call (see below) is also supported, but should be <b>avoided</b>:</p>

<pre>    $records-&gt;NewAlias('aTable', 'left');
</pre>
<p>True DISTINCT value indicates that this join keeps result set distinct and DB side distinct is not required. See also &quot;Join&quot;.</p>
<p>Returns the string of a new Alias for that table, which can be used to Join tables or to Limit what gets found by a search.</p> <h3>Join</h3>
<p>Join instructs DBIx::SearchBuilder to join two tables.</p>
<p>The standard form takes a param hash with keys ALIAS1, FIELD1, ALIAS2 and FIELD2. ALIAS1 and ALIAS2 are column aliases obtained from $self-&gt;NewAlias or a $self-&gt;Limit. FIELD1 and FIELD2 are the fields in ALIAS1 and ALIAS2 that should be linked, respectively. For this type of join, this method has no return value.</p>
<p>Supplying the parameter TYPE =&gt; 'left' causes Join to preform a left join. in this case, it takes ALIAS1, FIELD1, TABLE2 and FIELD2. Because of the way that left joins work, this method needs a TABLE for the second field rather than merely an alias. For this type of join, it will return the alias generated by the join.</p>
<p>Instead of ALIAS1/FIELD1, it's possible to specify EXPRESSION, to join ALIAS2/TABLE2 on an arbitrary expression.</p>
<p>It is also possible to join to a pre-existing, already-limited DBIx::SearchBuilder object, by passing it as COLLECTION2, instead of providing an ALIAS2 or TABLE2.</p>
<p>By passing true value as DISTINCT argument join can be marked distinct. If all joins are distinct then whole query is distinct and SearchBuilder can avoid &quot;_DistinctQuery&quot; call that can hurt performance of the query. See also &quot;NewAlias&quot;.</p> <h3>Pages: size and changing</h3>
<p>Use &quot;RowsPerPage&quot; to set size of pages. &quot;NextPage&quot;, &quot;PrevPage&quot;, &quot;FirstPage&quot; or &quot;GotoPage&quot; to change pages. &quot;FirstRow&quot; to do tricky stuff.</p>
<p><i>RowsPerPage</i></p>
<p>Get or set the number of rows returned by the database.</p>
<p>Takes an optional integer which restricts the # of rows returned in a result. Zero or undef argument flush back to &quot;return all records matching current conditions&quot;.</p>
<p>Returns the current page size.</p>
<p><i>NextPage</i></p>
<p>Turns one page forward.</p>
<p><i>PrevPage</i></p>
<p>Turns one page backwards.</p>
<p><i>FirstPage</i></p>
<p>Jumps to the first page.</p>
<p><i>GotoPage</i></p>
<p>Takes an integer number and jumps to that page or first page if number omitted. Numbering starts from zero.</p>
<p><i>FirstRow</i></p>
<p>Get or set the first row of the result set the database should return. Takes an optional single integer argrument. Returns the currently set integer minus one (this is historical issue).</p>
<p>Usually you don't need this method. Use &quot;RowsPerPage&quot;, &quot;NextPage&quot; and other methods to walk pages. It only may be helpful to get 10 records starting from 5th.</p> <h3>_ItemsCounter</h3>
<p>Returns the current position in the record set.</p> <h3>Count</h3>
<p>Returns the number of records in the set. When &quot;RowsPerPage&quot; is set, returns number of records in the page only, otherwise the same as &quot;CountAll&quot;.</p> <h3>CountAll</h3>
<p>Returns the total number of potential records in the set, ignoring any &quot;RowsPerPage&quot; settings.</p> <h3>IsLast</h3>
<p>Returns true if the current row is the last record in the set.</p> <h3>Column</h3>
<p>Call to specify which columns should be loaded from the table. Each calls adds one column to the set. Takes a hash with the following named arguments:</p>
<dl> 
<dt>FIELD</dt> 
<dd>Column name to fetch or apply function to.</dd> 
<dt>ALIAS</dt> 
<dd>Alias of a table the field is in; defaults to &quot;main&quot;</dd> 
<dt>FUNCTION</dt> 
<dd>A SQL function that should be selected instead of FIELD or applied to it.</dd> 
<dt>AS</dt> 
<dd>The <b>column</b> alias to use instead of the default. The default column alias is either the column's name (i.e. what is passed to FIELD) if it is in this table (ALIAS is 'main') or an autogenerated alias. Pass &quot;undef&quot; to skip column aliasing entirely.</dd>
</dl>
<p>&quot;FIELD&quot;, &quot;ALIAS&quot; and &quot;FUNCTION&quot; are combined according to &quot;CombineFunctionWithField&quot;.</p>
<p>If a FIELD is provided and it is in this table (ALIAS is 'main'), then the column named FIELD and can be accessed as usual by accessors:</p>

<pre>    $articles-&gt;Column(FIELD =&gt; 'id');
    $articles-&gt;Column(FIELD =&gt; 'Subject', FUNCTION =&gt; 'SUBSTR(?, 1, 20)');
    my $article = $articles-&gt;First;
    my $aid = $article-&gt;id;
    my $subject_prefix = $article-&gt;Subject;
</pre>
<p>Returns the alias used for the column. If FIELD was not provided, or was from another table, then the returned column alias should be passed to the &quot;_Value&quot; in DBIx::SearchBuilder::Record method to retrieve the column's result:</p>

<pre>    my $time_alias = $articles-&gt;Column(FUNCTION =&gt; 'NOW()');
    my $article = $articles-&gt;First;
    my $now = $article-&gt;_Value( $time_alias );
</pre>
<p>To choose the column's alias yourself, pass a value for the AS parameter (see above). Be careful not to conflict with existing column aliases.</p> <h3>CombineFunctionWithField</h3>
<p>Takes a hash with three optional arguments: FUNCTION, FIELD and ALIAS.</p>
<p>Returns SQL with all three arguments combined according to the following rules.</p>
<ul> <li>FUNCTION or undef returned when FIELD is not provided</li> <li>'main' ALIAS is used if not provided</li> <li>ALIAS.FIELD returned when FUNCTION is not provided</li> <li>NULL returned if FUNCTION is 'NULL'</li> <li>If FUNCTION contains '?' (question marks) then they are replaced with ALIAS.FIELD and result returned.</li> <li>If FUNCTION has no '(' (opening parenthesis) then ALIAS.FIELD is appended in parentheses and returned.</li>
</ul>
<p>Examples:</p>

<pre>    $obj-&gt;CombineFunctionWithField()
     =&gt; undef
    $obj-&gt;CombineFunctionWithField(FUNCTION =&gt; 'FOO')
     =&gt; 'FOO'
    $obj-&gt;CombineFunctionWithField(FIELD =&gt; 'foo')
     =&gt; 'main.foo'
    $obj-&gt;CombineFunctionWithField(ALIAS =&gt; 'bar', FIELD =&gt; 'foo')
     =&gt; 'bar.foo'
    $obj-&gt;CombineFunctionWithField(FUNCTION =&gt; 'FOO(?, ?)', FIELD =&gt; 'bar')
     =&gt; 'FOO(main.bar, main.bar)'
    $obj-&gt;CombineFunctionWithField(FUNCTION =&gt; 'FOO', ALIAS =&gt; 'bar', FIELD =&gt; 'baz')
     =&gt; 'FOO(bar.baz)'
    $obj-&gt;CombineFunctionWithField(FUNCTION =&gt; 'NULL', FIELD =&gt; 'bar')
     =&gt; 'NULL'
</pre> <h3>Columns LIST</h3>
<p>Specify that we want to load only the columns in LIST</p> <h3>AdditionalColumn</h3>
<p>Calls &quot;Column&quot;, but first ensures that this table's standard columns are selected as well. Thus, each call to this method results in an additional column selected instead of replacing the default columns.</p>
<p>Takes a hash of parameters which is the same as &quot;Column&quot;. Returns the result of calling &quot;Column&quot;.</p> <h3>Fields TABLE</h3>
<p>Return a list of fields in TABLE. These fields are in the case presented by the database, which may be case-sensitive.</p> <h3>HasField { TABLE =&gt; undef, FIELD =&gt; undef }</h3>
<p>Returns true if TABLE has field FIELD. Return false otherwise</p>
<p>Note: Both TABLE and FIELD are case-sensitive (See: &quot;Fields&quot;)</p> <h3>Table [TABLE]</h3>
<p>If called with an argument, sets this collection's table.</p>
<p>Always returns this collection's table.</p> <h3>QueryHint [Hint]</h3>
<p>If called with an argument, sets a query hint for this collection. Call this method before performing additional operations on a collection, such as Count(), Next(), etc.</p>
<p>Always returns the query hint.</p>
<p>When the query hint is included in the SQL query, the &quot;/* ... */&quot; will be included for you. Here's an example query hint for Oracle:</p>

<pre>    $sb-&gt;QueryHint(&quot;+CURSOR_SHARING_EXACT&quot;);
</pre> <h3>QueryHintFormatted</h3>
<p>Returns the query hint formatted appropriately for inclusion in SQL queries.</p> <h2>DEPRECATED METHODS</h2> <h3>GroupBy</h3>
<p>DEPRECATED. Alias for the &quot;GroupByCols&quot; method.</p> <h3>SetTable</h3>
<p>DEPRECATED. Alias for the &quot;Table&quot; method.</p> <h3>ShowRestrictions</h3>
<p>DEPRECATED AND DOES NOTHING.</p> <h3>ImportRestrictions</h3>
<p>DEPRECATED AND DOES NOTHING.</p> <h2>TESTING</h2>
<p>In order to test most of the features of &quot;DBIx::SearchBuilder&quot;, you need to provide &quot;make test&quot; with a test database. For each DBI driver that you would like to test, set the environment variables &quot;SB_TEST_FOO&quot;, &quot;SB_TEST_FOO_USER&quot;, and &quot;SB_TEST_FOO_PASS&quot; to a database name, database username, and database password, where &quot;FOO&quot; is the driver name in all uppercase. You can test as many drivers as you like. (The appropriate &quot;DBD::&quot; module needs to be installed in order for the test to work.) Note that the &quot;SQLite&quot; driver will automatically be tested if &quot;DBD::Sqlite&quot; is installed, using a temporary file as the database. For example:</p>

<pre>  SB_TEST_MYSQL=test SB_TEST_MYSQL_USER=root SB_TEST_MYSQL_PASS=foo \
    SB_TEST_PG=test SB_TEST_PG_USER=postgres  make test
</pre> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>Ansgar Burchardt &lt;ANSGAR@cpan.org&gt;</dt> 
 
<dt>Audrey Tang &lt;audreyt@audreyt.org&gt;</dt> 
 
<dt>Ivan Kohler &lt;ivan-rt@420.am&gt;</dt> 
 
<dt>Martin King &lt;Martin.King@arm.com&gt;</dt> 
 
<dt>Mathieu Arnold &lt;mat@mat.cc&gt;</dt> 
 
<dt>Matt Knopp &lt;mhat@netlag.com&gt;</dt> 
 
<dt>Matthew Simon Cavalletto &lt;simonm@cavalletto.org&gt;</dt> 
 
<dt>Nick Morrott &lt;knowledgejunkie@gmail.com&gt;</dt> 
 
<dt>Oliver Tappe &lt;oliver@akso.de&gt;</dt> 
 
<dt>Simon Cozens &lt;simon@cpan.org&gt;</dt> 

</dl> <h2>BUGS</h2>
<p>All bugs should be reported via email to</p>

<pre>    L&lt;bug-DBIx-SearchBuilder@rt.cpan.org|mailto:bug-DBIx-SearchBuilder@rt.cpan.org&gt;
</pre>
<p>or via the web at</p>

<pre>    L&lt;rt.cpan.org|http://rt.cpan.org/Public/Dist/Display.html?Name=DBIx-SearchBuilder&gt;.
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2001-2026, Best Practical Solutions LLC.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DBIx::SearchBuilder::Handle, DBIx::SearchBuilder::Record.</p>
