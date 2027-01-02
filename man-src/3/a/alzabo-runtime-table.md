---
title: "Alzabo::Runtime::Table(3)"
name: "alzabo-runtime-table"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-table/"
description: "Alzabo::Runtime::Table – Table objects"
---

<p>Alzabo::Runtime::Table – Table objects</p> <h2>SYNOPSIS</h2>
<pre><code>  my $table = $schema-&gt;table('foo');
  my $row = $table-&gt;row_by_pk( pk =&gt; 1 );
  my $row_cursor =
      $table-&gt;rows_where
          ( where =&gt;
            [ Alzabo::Column object, '=', 5 ] );</code></pre><h2>DESCRIPTION</h2>
<p>This object is able to create rows, either by making objects based on existing data or inserting new data to make new rows.</p>
<p>This object also implements a method of lazy column evaluation that can be used to save memory and database wear and tear. Please see the &quot;LAZY COLUMN LOADING&quot; section for details.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::Table&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p> <h2>METHODS</h2> <h3>Methods that return an &quot;Alzabo::Runtime::Row&quot; object</h3>
<p>All of these methods accept the &quot;no_cache&quot; parameter, which will be passed on to &quot;Alzabo::Runtime::Row-&gt;new&quot;.</p> <h3>insert</h3>
<p>Inserts the given values into the table. If no value is given for a primary key column and the column is &quot;sequenced&quot; then the primary key will be auto-generated.</p>
<p>It takes the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>values =&gt; $hashref <p>The hashref contains column names and values for the new row. This parameter is optional. If no values are specified, then the default values will be used.</p> </dd>
</dl>
<p>This methods return a new &quot;Alzabo::Runtime::Row&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::NotNullable&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>row_by_pk</h3>
<p>The primary key can be either a simple scalar, as when the table has a single primary key, or a hash reference of column names to primary key values, for multi-column primary keys.</p>
<p>It takes the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>pk =&gt; $pk_val or \%pk_val</dd>
</dl>
<p>It returns a new &quot;Alzabo::Runtime::Row&quot; object. If no rows in the database match the value(s) given then an empty list or undef will be returned (for list or scalar context).</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>row_by_id</h3>
<p>This method is useful for regenerating a row that has been saved by reference to its id (returned by the &quot;Alzabo::Runtime::Row-&gt;id&quot; method). This may be more convenient than saving a multi-column primary key when trying to maintain state in a web app, for example.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p>
<p>This method takes a single parameter, &quot;row_id&quot;, which is the string representation of a row's id, as returned by the &quot;Alzabo::Runtime::Row-&gt;id_as_string()&quot; method.</p>
<p>It returns a new &quot;Alzabo::Runtime::Row&quot; object. If no rows in the database match the value(s) given then an empty list or undef will be returned (for list or scalar context).</p> <h3>Insert Handles</h3>
<p>If you are going to be inserting many rows at once, it is more efficient to create an insert handle and re-use that. This is similar to how DBI allows you to create statement handles and execute them multiple times.</p> <h3>insert_handle</h3>
<p>This method takes the following parameters:</p>
<ul> <li>columns =&gt; $arrayref <p>This should be an array reference containing zero or more &quot;Alzabo::Runtime::Column&quot; objects.</p> <p>If it is empty, or not provided, then defaults will be used for all columns.</p> </li> <li>values =&gt; $hashref <p>This is used to specify values that will be the same for each row. These can be actual values or SQL functions.</p> </li>
</ul>
<p>The return value of this method is an &quot;Alzabo::Runtime::InsertHandle&quot; object. This object has a single method, &quot;insert()&quot;. See the &quot;Alzabo::Runtime::InsertHandle&quot; docs for details.</p>
<p>Throws: &quot;Alzabo::Exception::NotNullable&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>Common Parameters</h3>
<p>A number of methods in this clas take the same parameters. These are documented below.</p>
<ul> <li>where =&gt; &lt;see below&gt; <p>This parameter can take a variety of values. The most basic &quot;where&quot; parameter is a single array reference of this form:</p>  <pre>  [ Alzabo::Column object or SQL function,
    $comparison,
    $value or Alzabo::Column object ]
    </pre> <p>The $comparison should be a string containing a SQL operator such as &quot;&gt;&quot;, &quot;=&quot;, or &quot;IN&quot;.</p> <p>The parameter can also be an array reference containing many such arrays:</p>  <pre> [
   [ Alzabo::Column object or SQL function,
     $comparison,
     $value or Alzabo::Column object ],
   [ Alzabo::Column object or SQL function,
     $comparison,
     $value or Alzabo::Column object ],
   ...
 ]
    </pre> <p>If the comparison is &quot;BETWEEN&quot;, then it should be followed by two values. If it is &quot;IN&quot; or &quot;NOT IN&quot;, then it should be followed by a list of one or more values.</p> <p>By default, each clause represented by an array reference is joined together with an 'AND'. However, you can put the string 'or' between two array references to cause them to be joined with an 'OR', such as:</p>  <pre> [ [ $foo_col, '=', 5 ],
   'or',
   [ $foo_col, '&gt;', 10 ] ]
    </pre> <p>which would generate SQL something like:</p>  <pre> WHERE foo = 5 OR foo &gt; 10
    </pre> <p>If you want to be explicit, you can also use the string 'and'.</p> <p>If you need to group conditionals you can use '(' and ')' strings in between array references representing a conditional. For example:</p>  <pre> [ [ $foo_col, '=', 5 ],
   '(',
     [ $foo_col, '&gt;', 10 ]
     'or',
     [ $bar_col, '&lt;', 50, ')' ],
   ')' ]
    </pre> <p>which would generate SQL something like:</p>  <pre> WHERE foo = 5 AND ( foo &gt; 10 OR bar &lt; 50 )
    </pre> <p>Make sure that your parentheses balance out or an exception will be thrown.</p> <p>You can also use the SQL functions (Using SQL functions) exported from the SQLMaker subclass you are using. For example:</p>  <pre> [ LENGTH($foo_col), '&lt;', 10 ]
    </pre> <p>would generate something like:</p>  <pre> WHERE LENGTH(foo) &lt; 10
    </pre> </li> <li>order_by =&gt; see below <p>This parameter can take one of two different values. The simplest form is to just give it a single column object or SQL function. Alternatively, you can give it an array reference to a list of column objects, SQL functions and strings like this:</p>  <pre>  order_by =&gt; [ $col1, COUNT('*'), $col2, 'DESC', $col3, 'ASC' ]
    </pre> <p>It is important to note that you cannot simply use any arbitrary SQL function as part of your order by clause. You need to use a function that is exactly the same as one that was given as part of the &quot;select&quot; parameter.</p> </li> <li>group_by =&gt; see below <p>This parameter can take either a single column object or an array of column objects.</p> </li> <li>having =&gt; same as &quot;where&quot; <p>This parameter is specified in the same way as the &quot;where&quot; parameter.</p> </li> <li>limit =&gt; $limit or [ $limit, $offset ] <p>For databases that support LIMIT clauses, this incorporates such a clause into the SQL.</p> <p>For databases that don't, the limit will be implemented programatically as rows are being requested. If an offset is given, this will be the number of rows skipped in the result set before the first one is returned.</p> </li>
</ul> <h3>Methods that return an &quot;Alzabo::Runtime::RowCursor&quot; object</h3>
<p>The &quot;rows_where()&quot; and &quot;all_rows()&quot; methods both return an &quot;Alzabo::Runtime::RowCursor&quot; object representing the results of the query. This is the case even for queries that end up returning one or zero rows, because Alzabo cannot know in advance how many rows these queries will return.</p> <h3>rows_where</h3>
<p>This method provides a simple way to retrieve a row cursor based on one or more colum values.</p>
<p>It takes the following parameters, all of which were described in the Common Parameters section.</p>
<ul> <li>where</li> <li>order_by</li> <li>limit</li>
</ul>
<p>It returns n &quot;Alzabo::Runtime::RowCursor&quot; object representing the query.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>all_rows</h3>
<p>This method simply returns all the rows in the table.</p>
<p>It takes the following parameters:</p>
<ul> <li>order_by</li> <li>limit</li>
</ul>
<p>It returns an &quot;Alzabo::Runtime::RowCursor&quot; object representing the query.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>one_row</h3>
<p>This method takes the exact same parameters as the &quot;rows_where()&quot; method but instead of returning a cursor, it returns a single row. This row represents the first row returned by the database.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>potential_row</h3>
<p>This method is used to create a new &quot;Alzabo::Runtime::Row&quot; object, in the &quot;potential&quot; state.</p>
<p>It takes the following parameters.</p>
<dl> 
<dt>•</dt> 
<dd>values =&gt; \%values <p>This should be a hash reference containing column names, just as is given to <b>insert()</b>.</p> <p>It is ok to omit columns that are normally not nullable, but they cannot be <b>explicitly</b> set to null.</p> <p>Any values given will be set in the new potential row object. If a column has a default, and a value for that column is not given, then the default will be used.</p> <p>Unlike the &quot;insert&quot; in <b>insert()</b>\ method, you cannot use SQL functions as values here.</p> </dd>
</dl>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>Other Methods</h3>
<p>This method returns a count of the rows in the table. It takes the following parameters:</p> <h3>row_count</h3>
<dl> 
<dt>•</dt> 
<dd>where</dd>
</dl>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>function and select</h3>
<p>These two methods differ only in their return values.</p>
<p>They both take the following parameters:</p>
<ul> <li>select =&gt; $function or [ scalars, SQL functions and/or &quot;Alzabo::Column&quot; objects ] <p>If you pass an array reference for this parameter, it may contain scalars, SQL functions, or column objects. For example:</p>  <pre>  $table-&gt;function( select =&gt;
                    [ 1,
                      $foo-&gt;column('name'),
                      LENGTH( $foo-&gt;column('name') ) ] );
    </pre> <p>This is equivalent to the following SQL:</p>  <pre>  SELECT 1, foo.name, LENGTH( foo.name )
    FROM foo
    </pre> </li> <li>where</li> <li>order_by</li> <li>group_by</li> <li>limit</li>
</ul>
<p>This method is used to call arbitrary SQL functions such as 'AVG' or 'MAX', or to select arbitrary column data. The function (or functions) should be the return values from the functions exported by the SQLMaker subclass that you are using. Please see Using SQL functions for more details.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p>
<p><i></i><b><i>function()</i></b><i> return values</i></p>
<p>The return value of this method is highly context sensitive.</p>
<p>If you only requested a single element in your &quot;select&quot; parameter, such as &quot;DISTINCT(foo)&quot;, then it returns the first value in scalar context and all the values as an array in list context.</p>
<p>If you requested multiple functions such as &quot;AVG(foo), MAX(foo)&quot;, then it returns a single array reference, the first row of values, in scalar context and a list of array references in list context.</p>
<p><i></i><b><i>select()</i></b><i> return values</i></p>
<p>This method always returns a new &quot;Alzabo::DriverStatement&quot; object containing the results of the query. This object has an interface very similar to the Alzabo cursor interface, and has methods such as &quot;next()&quot;, &quot;next_as_hash()&quot;, etc.</p> <h3>alias</h3>
<p>This returns an object which can be used in joins to allow a particular table to be involved in the join under multiple aliases. This allows for self-joins as well as more complex joins involving multiple aliases to a given table.</p>
<p>The object returned by this method is more or less identical to a table object in terms of the methods it supports. This includes methods that were generated by &quot;Alzabo::MethodMaker&quot;.</p>
<p>However, <b>this object should not be used outside the context of a</b> <b>join query</b> because the results will be unpredictable. In addition, <b>the column objects that the aliased table object returns should also</b> <b>not be used outside of the context of a join</b>.</p> <h3>schema</h3>
<p>Returns the &quot;Alzabo::Runtime::Schema&quot; object to which this table belongs.</p> <h3>name</h3>
<p>Returns the name of the table.</p> <h3>column ($name)</h3>
<p>Returns the &quot;Alzabo::Runtime::Column&quot; object that matches the name given.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the column.</p> <h3>columns (@optional_list_of_column_names)</h3>
<p>If no arguments are given, returns a list of all &quot;Alzabo::Runtime::Column&quot; objects in the schema, or in a scalar context the number of such tables. If one or more arguments are given, returns a list of table objects with those names, in the same order given.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain one or more of the specified columns.</p> <h3>has_column ($name)</h3>
<p>Returns a voolean value indicating whether the column exists in the table.</p> <h3>primary_key</h3>
<p>In array context, return an ordered list of column objects that make up the primary key for the table. In scalar context, it returns the first element of that list.</p> <h3>primary_key_size</h3>
<p>The number of columns in the table's primary key.</p> <h3>column_is_primary_key (&quot;Alzabo::Runtime::Column&quot; object)</h3>
<p>Returns a boolean value indicating whether the column given is part of the table's primary key.</p>
<p>This method is really only needed if you're not sure that the column belongs to the table. Otherwise just call the &quot;Alzabo::Runtime::Column-&gt;is_primary_key&quot; method on the column object.</p> <h3>foreign_keys</h3>
<p>Thie method takes two parameters:</p>
<ul> <li>column =&gt; &quot;Alzabo::Runtime::Column&quot; object</li> <li>table =&gt; &quot;Alzabo::Runtime::Table&quot; object</li>
</ul>
<p>It returns a list of &quot;Alzabo::Runtime::ForeignKey&quot; objects <b>from</b> the given column <b>to</b> the given table, if they exist. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the specified column.</p> <h3>foreign_keys_by_table (&quot;Alzabo::Runtime::Table&quot; object)</h3>
<p>Returns a list of all the &quot;Alzabo::Runtime::ForeignKey&quot; objects <b>to</b> the given table. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p> <h3>foreign_keys_by_column (&quot;Alzabo::Runtime::Column&quot; object)</h3>
<p>Returns a list of all the &quot;Alzabo::Runtime::ForeignKey&quot; objects that the given column is a part of, if any. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the specified column.</p> <h3>all_foreign_keys</h3>
<p>Returns a list of all the &quot;Alzabo::Runtime::ForeignKey&quot; objects for this table. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p> <h3>index ($index_id)</h3>
<p>This method expects an index id as returned by the &quot;Alzabo::Runtime::Index-&gt;id&quot; method as its parameter.</p>
<p>The &quot;Alzabo::Runtime::Index&quot; object matching this id, if it exists in the table.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the specified index.</p> <h3>has_index ($index_id)</h3>
<p>This method expects an index id as returned by the &quot;Alzabo::Runtime::Index-&gt;id&quot; method as its parameter.</p>
<p>Returns a boolean indicating whether the table has an index with the same id.</p> <h3>indexes</h3>
<p>Returns all the &quot;Alzabo::Runtime::Index&quot; objects for the table.</p> <h3>attributes</h3>
<p>A table's attributes are strings describing the table (for example, valid attributes in MySQL are thing like &quot;TYPE = INNODB&quot;.</p>
<p>Returns a list of strings.</p> <h3>has_attribute</h3>
<p>This method can be used to test whether or not a table has a particular attribute. By default, the check is case-insensitive.</p>
<ul> <li>attribute =&gt; $attribute</li> <li>case_sensitive =&gt; 0 or 1 (defaults to 0)</li>
</ul>
<p>Returns a boolean value indicating whether the table has this particular attribute.</p> <h3>comment</h3>
<p>Returns the comment associated with the table object, if any.</p> <h2>LAZY COLUMN LOADING</h2>
<p>This concept was taken directly from Michael Schwern's Class::DBI module (credit where it is due).</p>
<p>By default, &quot;Alzabo::Runtime::Row&quot; objects load all data from the database except blob type columns (columns with an unbounded length). This data is stored internally in the object after being fetched.</p>
<p>If you want to change what data is prefetched, there are two methods you can use.</p>
<p>The first method, &quot;set_prefetch()&quot;, allows you to specify a list of columns to be fetched immediately after object creation. These should be columns that you expect to use extremely frequently.</p>
<p>The second method, &quot;add_group()&quot;, allows you to group columns together. If you attempt to fetch one of these columns, then all the columns in the group will be fetched. This is useful in cases where you don't often want certain data, but when you do you need several related pieces.</p> <h3>Lazy column loading related methods</h3>
<p><i>set_prefetch (</i><i>&quot;Alzabo::Column&quot;</i><i> objects)</i></p>
<p>Given a list of column objects, this makes sure that all &quot;Alzabo::Runtime::Row&quot; objects fetch this data as soon as they are created.</p>
<p>NOTE: It is pointless (though not an error) to give primary key column here as these are always prefetched (in a sense).</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p>
<p><i>add_group (</i><i>&quot;Alzabo::Column&quot;</i><i> objects)</i></p>
<p>Given a list of &quot;Alzabo::Column&quot; objects, this method creates a group containing these columns. This means that if any column in the group is fetched from the database, then they will all be fetched. Otherwise column are always fetched singly. Currently, a column cannot be part of more than one group.</p>
<p>NOTE: It is pointless to include a column that was given to the &quot;set_prefetch()&quot; method in a group here, as it always fetched as soon as possible.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>prefetch</h3>
<p>This method primarily exists for use by the &quot;Alzabo::Runtime::Row&quot; class.</p>
<p>It returns a list of column names (not objects) that should be prefetched.</p> <h3>group_by_column ($column_name)</h3>
<p>This method primarily exists for use by the &quot;Alzabo::Runtime::Row&quot; class.</p>
<p>It returns a list of column names representing the group that the given column is part of. If the column is not part of a group, only the name passed in is returned.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
