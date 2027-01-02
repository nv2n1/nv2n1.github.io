---
title: "Data::ObjectDriver::SQL(3)"
name: "data-objectdriver-sql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-sql/"
description: "Data::ObjectDriver::SQL – an SQL statement"
---

<p>Data::ObjectDriver::SQL – an SQL statement</p> <h2>SYNOPSIS</h2>
<pre><code>    my $sql = Data::ObjectDriver::SQL-&gt;new();
    $sql-&gt;select([ 'id', 'name', 'bucket_id', 'note_id' ]);
    $sql-&gt;from([ 'foo' ]);
    $sql-&gt;add_where('name',      'fred');
    $sql-&gt;add_where('bucket_id', { op =&gt; '!=', value =&gt; 47 });
    $sql-&gt;add_where('note_id',   \'IS NULL');
    $sql-&gt;limit(1);
    my $sth = $dbh-&gt;prepare($sql-&gt;as_sql);
    $sth-&gt;execute(@{ $sql-&gt;{bind} });
    my @values = $sth-&gt;selectrow_array();
    my $obj = SomeObject-&gt;new();
    $obj-&gt;set_columns(...);</code></pre><h2>DESCRIPTION</h2>
<p><i>Data::ObjectDriver::SQL</i> represents an SQL statement. SQL statements are used internally to &quot;Data::ObjectDriver::Driver::DBI&quot; object drivers to convert database operations (search(), update(), etc) into database operations, but sometimes you just gotta use SQL.</p> <h2>ATTRIBUTES</h2>
<p><i>Data::ObjectDriver::SQL</i> sports several data attributes that represent the parts of the modeled SQL statement. These attributes all have accessor and mutator methods. Note that some attributes have more convenient methods of modification (for example, add_where() for the &quot;where&quot; attribute).</p> <h3>&quot;select&quot; (arrayref)</h3>
<p>The database columns to select in a &quot;SELECT&quot; query.</p> <h3>&quot;distinct&quot; (boolean)</h3>
<p>Whether the &quot;SELECT&quot; query should return DISTINCT rows only.</p> <h3>&quot;select_map&quot; (hashref)</h3>
<p>The map of database column names to object fields in a &quot;SELECT&quot; query. Use this mapping to convert members of the &quot;select&quot; list to column names.</p> <h3>&quot;select_map_reverse&quot; (hashref)</h3>
<p>The map of object fields to database column names in a &quot;SELECT&quot; query. Use this map to reverse the &quot;select_map&quot; mapping where needed.</p> <h3>&quot;from&quot; (arrayref)</h3>
<p>The list of tables from which to query results in a &quot;SELECT&quot; query.</p>
<p>Note if you perform a &quot;SELECT&quot; query with multiple tables, the rows will be selected as Cartesian products that you'll need to reduce with &quot;WHERE&quot; clauses. Your query might be better served with real joins specified through the &quot;joins&quot; attribute of your statement.</p> <h3>&quot;joins&quot; (arrayref of hashrefs containing scalars and hashrefs)</h3>
<p>The list of &quot;JOIN&quot; clauses to use in the table list of the statement. Each clause is a hashref containing these members:</p>
<ul> <li>&quot;table&quot; <p>The name of the table in &quot;from&quot; being joined.</p> </li> <li>&quot;joins&quot; (arrayref) <p>The list of joins to perform on the table named in &quot;table&quot;. Each member of &quot;joins&quot; is a hashref containing:</p> </li>
</ul> <ul> <li>&quot;type&quot; <p>The type of join to use. That is, the SQL string to use before the word &quot;JOIN&quot; in the join expression; for example, &quot;INNER&quot; or &quot;NATURAL RIGHT OUTER&quot;). This member is optional. When not specified, the default plain &quot;JOIN&quot; join is specified.</p> </li> <li>&quot;table&quot; <p>The name of the table to which to join.</p> </li> <li>&quot;condition&quot; <p>The SQL expression across which to perform the join, as a string.</p> </li>
</ul>  <h3>&quot;where&quot; (arrayref)</h3>
<p>The list of &quot;WHERE&quot; clauses that apply to the SQL statement. Individual members of the list are strings of SQL. All members of this attribute must be true for a record to be included as a result; that is, the list members are &quot;AND&quot;ed together to form the full &quot;WHERE&quot; clause.</p> <h3>&quot;where_values&quot; (hashref of variant structures)</h3>
<p>The set of data structures used to generate the &quot;WHERE&quot; clause SQL found in the &quot;where&quot; attributes, keyed on the associated column names.</p> <h3>&quot;bind&quot; (arrayref)</h3>
<p>The list of values to bind to the query when performed. That is, the list of values to be replaced for the &quot;?&quot;es in the SQL.</p> <h3>&quot;limit&quot; (scalar)</h3>
<p>The maximum number of results on which to perform the query.</p> <h3>&quot;offset&quot; (scalar)</h3>
<p>The number of records to skip before performing the query. Combined with a &quot;limit&quot; and application logic to increase the offset in subsequent queries, you can paginate a set of records with a moving window containing &quot;limit&quot; records.</p> <h3>&quot;group&quot; (hashref, or an arrayref of hashrefs)</h3>
<p>The fields on which to group the results. Grouping fields are hashrefs containing these members:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;column&quot; <p>Name of the column on which to group.</p> </dd>
</dl>
<p>Note you can set a single grouping field, or use an arrayref containing multiple grouping fields.</p> <h3>&quot;having&quot; (arrayref)</h3>
<p>The list of clauses to specify in the &quot;HAVING&quot; portion of a &quot;GROUP ... HAVING&quot; clause. Individual clauses are simple strings containing the conditional expression, as in &quot;where&quot;.</p> <h3>&quot;order&quot; (hashref, or an arrayref of hashrefs)</h3>
<p>Returns or sets the fields by which to order the results. Ordering fields are hashrefs containing these members:</p>
<ul> <li>&quot;column&quot; <p>Name of the column by which to order.</p> </li> <li>&quot;desc&quot; <p>The SQL keyword to use to specify the ordering. For example, use &quot;DESC&quot; to specify a descending order. This member is optional.</p> </li>
</ul>
<p>Note you can set a single ordering field, or use an arrayref containing multiple ordering fields.</p> <h3>&quot;$sql-&gt;comment([ $comment ])&quot;</h3>
<p>Returns or sets a simple comment to the SQL statement</p> <h2>USAGE</h2> <h3>&quot;Data::ObjectDriver::SQL-&gt;new()&quot;</h3>
<p>Creates a new, empty SQL statement.</p> <h3>&quot;$sql-&gt;add_select($column [, $term ])&quot;</h3>
<p>Adds the database column $column to the list of fields to return in a &quot;SELECT&quot; query. The requested object member will be indicated to be $term in the statement's &quot;select_map&quot; and &quot;select_map_reverse&quot; attributes.</p>
<p>$term is optional, and defaults to the same value as $column.</p> <h3>&quot;$sql-&gt;add_join($table, \@joins)&quot;</h3>
<p>Adds the join statement indicated by $table and &quot;\@joins&quot; to the list of &quot;JOIN&quot; table references for the statement. The structure for the set of joins are as described for the &quot;joins&quot; attribute member above.</p> <h3>&quot;$sql-&gt;add_index_hint($table, $index)&quot;</h3>
<p>Specifies a particular index to use for a particular table.</p> <h3>&quot;$sql-&gt;add_where($column, $value)&quot;</h3>
<p>Adds a condition on the value of the database column $column to the statement's &quot;WHERE&quot; clause. A record will be tested against the below conditions according to what type of data structure $value is:</p>
<ul> <li>a scalar <p>The value of $column must equal $value.</p> </li> <li>a reference to a scalar <p>The value of $column must evaluate true against the SQL given in $$value. For example, if $$value were &quot;IS NULL&quot;, $column must be &quot;NULL&quot; for a record to pass.</p> </li> <li>a hashref <p>The value of $column must compare against the condition represented by $value, which can contain the members:</p> </li>
</ul> <ul> <li>&quot;value&quot; <p>The value with which to compare (required).</p> </li> <li>&quot;op&quot; <p>The SQL operator with which to compare &quot;value&quot; and the value of $column (required).</p> </li> <li>&quot;column&quot; <p>The column name for the comparison. If this is present, it overrides the column name $column, allowing you to build more complex conditions like &quot;((foo = 1 AND bar = 2) OR (baz = 3))&quot;.</p> </li>
</ul> <p>For example, if &quot;value&quot; were &quot;NULL&quot; and &quot;op&quot; were &quot;IS&quot;, a record's $column column would have to be &quot;NULL&quot; to match.</p> <ul> <li>an arrayref of scalars <p>The value of $column may equal any of the members of @$value. The generated SQL performs the comparison with as an &quot;IN&quot; expression.</p> </li> <li>an arrayref of (mostly) references <p>The value of $column must compare against <i>any</i> of the expressions represented in @$value. Each member of the list can be any of the structures described here as possible forms of $value.</p> <p>If the first member of the @$value array is the scalar string &quot;-and&quot;, <i>all</i> subsequent members of &lt;@$value&gt; must be met for the record to match. Note this is not very useful unless contained as one option of a larger &quot;OR&quot; alternation.</p> </li>
</ul>
<p>All individual conditions specified with add_where() must be true for a record to be a result of the query.</p>
<p>Beware that you can create a circular reference that will recursively generate an infinite SQL statement (for example, by specifying a arrayref $value that itself contains $value). As add_where() evaluates your expressions before storing the conditions in the &quot;where&quot; attribute as a generated SQL string, this will occur when calling add_where(), not as_sql(). So don't do that.</p> <h3>&quot;$sql-&gt;add_complex_where(\@list)&quot;</h3>
<p>This method accepts an array reference of clauses that are glued together with logical operators. With it, you can express where clauses that mix logical operators together to produce more complex queries. For instance:</p>

<pre>    [ { foo =&gt; 1, bar =&gt; 2 }, -or =&gt; { baz =&gt; 3 } ]
</pre>
<p>The values given for the columns support all the variants documented for the add_where() method above. Logical operators used inbetween the hashref elements can be one of: '-or', '-and', '-or_not', '-and_not'.</p> <h3>&quot;$sql-&gt;has_where($column, [$value])&quot;</h3>
<p>Returns whether a where clause for the column $column was added to the statement with the add_where() method.</p>
<p>The $value argument is currently ignored.</p> <h3>&quot;$sql-&gt;add_having($column, $value)&quot;</h3>
<p>Adds an expression to the &quot;HAVING&quot; portion of the statement's &quot;GROUP ... HAVING&quot; clause. The expression compares $column using $value, which can be any of the structures described above for the add_where() method.</p> <h3>&quot;$sql-&gt;add_index_hint($table, \@hints)&quot;</h3>
<p>Addes the index hint into a &quot;SELECT&quot; query. The structure for the set of &quot;\@hints&quot; are arrayref of hashrefs containing these members:</p>
<ul> <li>&quot;type&quot; (scalar) <p>The name of the type. &quot;USE&quot;, &quot;IGNORE or &quot;FORCE&quot;.</p> </li> <li>&quot;list&quot; (arrayref) <p>The list of name of indexes which to use.</p> </li>
</ul> <h3>&quot;$sql-&gt;as_sql()&quot;</h3>
<p>Returns the SQL fully representing the SQL statement $sql.</p> <h3>&quot;$sql-&gt;as_subquery($alias)&quot;</h3>
<p>Returns a string representation of $sql as a subquery. $alias is optional.</p> <h3>&quot;$sql-&gt;as_sql_having()&quot;</h3>
<p>Returns the SQL representing the &quot;HAVING&quot; portion of $sql's &quot;GROUP ... HAVING&quot; clause.</p> <h3>&quot;$sql-&gt;as_sql_where()&quot;</h3>
<p>Returns the SQL representing $sql's &quot;WHERE&quot; clause.</p> <h3>&quot;$sql-&gt;as_limit()&quot;</h3>
<p>Returns the SQL for the &quot;LIMIT ... OFFSET&quot; clause of the statement.</p> <h3>&quot;$sql-&gt;as_aggregate($set)&quot;</h3>
<p>Returns the SQL representing the aggregation clause of type $set for the SQL statement $sql. Reasonable values of $set are &quot;ORDER&quot; and &quot;GROUP&quot;.</p> <h3>&quot;$sql-&gt;as_escape()&quot;</h3>
<p>Returns a string representing the &quot;ESCAPE&quot; clause for &quot;LIKE&quot; predicates.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;Invalid/unsafe column name <i>column</i>&quot; <p>The column name you specified to add_where() contained characters that are not allowed in database column names. Only word characters and periods are allowed. Perhaps you didn't filter punctuation out of a generated column name correctly.</p> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p><i>Data::ObjectDriver::SQL</i> does not provide the functionality for turning SQL statements into instances of object classes.</p>  <h2>LICENSE</h2>
<p><i>Data::ObjectDriver</i> is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>Data::ObjectDriver</i> is Copyright 2005-2006 Six Apart, cpan@sixapart.com. All rights reserved.</p>
