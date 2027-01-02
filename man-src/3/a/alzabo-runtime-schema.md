---
title: "Alzabo::Runtime::Schema(3)"
name: "alzabo-runtime-schema"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-schema/"
description: "Alzabo::Runtime::Schema – Schema objects"
---

<p>Alzabo::Runtime::Schema – Schema objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Runtime::Schema qw(some_schema);
  my $schema = Alzabo::Runtime::Schema-&gt;load_from_file( name =&gt; 'foo' );
  $schema-&gt;set_user( $username );
  $schema-&gt;set_password( $password );
  $schema-&gt;connect;</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class represent schemas, and can be used to retrieve data from that schema.</p>
<p>This object can only be loaded from a file. The file is created whenever a corresponding &quot;Alzabo::Create::Schema&quot; object is saved.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::Schema&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p> <h2>METHODS</h2> <h3>load_from_file ( name =&gt; $schema_name )</h3>
<p>Loads a schema from a file. This is the only constructor for this class. It returns an &quot;Alzabo::Runtime::Schema&quot; object. Loaded objects are cached in memory, so future calls to this method may return the same object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::System&quot;</p> <h3>set_user ($user)</h3>
<p>Sets the username to use when connecting to the database.</p> <h3>user</h3>
<p>Return the username used by the schema when connecting to the database.</p> <h3>set_password ($password)</h3>
<p>Set the password to use when connecting to the database.</p> <h3>password</h3>
<p>Returns the password used by the schema when connecting to the database.</p> <h3>set_host ($host)</h3>
<p>Set the host to use when connecting to the database.</p> <h3>host</h3>
<p>Returns the host used by the schema when connecting to the database.</p> <h3>set_port ($port)</h3>
<p>Set the port to use when connecting to the database.</p> <h3>port</h3>
<p>Returns the port used by the schema when connecting to the database.</p> <h3>set_referential_integrity ($boolean)</h3>
<p>Turns referential integrity checking on or off. If it is on, then when &quot;Alzabo::Runtime::Row&quot; objects are deleted, updated, or inserted, they will report this activity to any relevant &quot;Alzabo::Runtime::ForeignKey&quot; objects for the row, so that the foreign key objects can take appropriate action.</p>
<p>This defaults to false. If your RDBMS supports foreign key constraints, these should be used instead of Alzabo's built-in referential integrity checking, as they will be much faster.</p> <h3>referential_integrity</h3>
<p>Returns a boolean value indicating whether this schema will attempt to maintain referential integrity.</p> <h3>set_quote_identifiers ($boolean)</h3>
<p>If this is true, then all SQL constructed for this schema will have quoted identifiers (like `Table`.`column` in MySQL).</p>
<p>This defaults to false. Turning this on adds some overhead to all SQL generation.</p> <h3>connect (%params)</h3>
<p>Calls the &quot;Alzabo::Driver-&gt;connect&quot; method for the driver owned by the schema. The username, password, host, and port set for the schema will be passed to the driver, as will any additional parameters given to this method. See the &quot;Alzabo::Driver-&gt;connect() method&quot; for more details.</p> <h3>disconnect</h3>
<p>Calls the &quot;Alzabo::Driver-&gt;disconnect()&quot; method for the driver owned by the schema.</p> <h3>join</h3>
<p>Joins are done by taking the tables provided in order, and finding a relation between them. If any given table pair has more than one relation, then this method will fail. The relations, along with the values given in the optional where clause will then be used to generate the necessary SQL. See &quot;Alzabo::Runtime::JoinCursor&quot; for more information.</p>
<p>This method takes the following parameters:</p>
<ul> <li>join =&gt; &lt;see below&gt; <p>This parameter can either be a simple array reference of tables or an array reference of array references. In the latter case, each array reference should contain two tables. These array references can also include an optional modifier specifying a type of join for the two tables, like 'left_outer_join', an optional foreign key object which will be used to join the two tables, and an optional where clause used to restrict the join.</p> <p>If a simple array reference is given, then the order of these tables is significant when there are more than 2 tables. Alzabo expects to find relationships between tables 1 &amp; 2, 2 &amp; 3, 3 &amp; 4, etc.</p> <p>For example, given:</p>  <pre>  join =&gt; [ $table_A, $table_B, $table_C ]
    </pre> <p>Alzabo would expect that table A has a relationship to table B, which in turn has a relationship to table C. If you simply provide a simple array reference, you cannot include any outer joins, and every element of the array reference must be a table object.</p> <p>If you need to specify a more complicated set of relationships, this can be done with a slightly more complicated data structure, which looks like this:</p>  <pre>  join =&gt; [ [ $table_A, $table_B ],
            [ $table_A, $table_C ],
            [ $table_C, $table_D ],
            [ $table_C, $table_E ] ]
    </pre> <p>This is fairly self explanatory. Alzabo will expect to find a relationship between each pair of tables. This allows for the construction of arbitrarily complex join clauses.</p> <p>For even more complex needs, there are more options:</p>  <pre>  join =&gt; [ [ left_outer_join =&gt; $table_A, $table_B ],
            [ $table_A, $table_C, $foreign_key ],
            [ right_outer_join =&gt; $table_C, $table_D, $foreign_key ] ]
    </pre> <p>In this example, we are specifying two types of outer joins, and in two of the three cases, specifying which foreign key should be used to join the two tables.</p> <p>It should be noted that if you want to join two tables that have more than one foreign key between them, you <b>must</b> provide a foreign key object when using them as part of your query.</p> <p>The way an outer join is interpreted is that this:</p>  <pre>  [ left_outer_join =&gt; $table_A, $table_B ]
    </pre> <p>is interepreted to mean</p>  <pre>  SELECT ... FROM table_A LEFT OUTER JOIN table_B ON ...
    </pre> <p>Table order is relevant for right and left outer joins, obviously.</p> <p>However, for regular (inner) joins, table order is not important.</p> <p>It is also possible to apply restrictions to an outer join, for example:</p>  <pre>  join =&gt; [ [ left_outer_join =&gt; $table_A, $table_B,
              # outer join restriction
              [ [ $table_B-&gt;column('size') &gt; 2 ],
                'and',
                [ $table_B-&gt;column('name'), '!=', 'Foo' ] ],
            ] ]
    </pre> <p>This corresponds to this SQL;</p>  <pre>  SELECT ... FROM table_A
  LEFT OUTER JOIN table_B ON ...
              AND (table_B.size &gt; 2 AND table_B.name != 'Foo')
    </pre> <p>These restrictions are only allowed when performing an outer join, since there is no point in using them for regular inner joins. An inner join restriction has the same effect when included in the &quot;WHERE&quot; clause.</p> <p>If the more multiple array reference of specifying tables is used and no &quot;select&quot; parameter is provided, then the order of the rows returned from calling &quot;Alzabo::Runtime::JoinCursor-&gt;next()&quot; is not guaranteed. In other words, the array that the cursor returns will contain a row from each table involved in the join, but the which row belongs to which table cannot be determined except by examining the objects. The order will be the same every time &quot;Alzabo::Runtime::JoinCursor-&gt;next()&quot; is called, however. It may be easier to use the &quot;Alzabo::Runtime::JoinCursor-&gt;next_as_hash()&quot; method in this case.</p> </li> <li>select =&gt; &quot;Alzabo::Runtime::Table&quot; object or objects (optional) <p>This parameter specifies from which tables you would like rows returned. If this parameter is not given, then the &quot;distinct&quot; or &quot;join&quot; parameter will be used instead, with the &quot;distinct&quot; parameter taking precedence.</p> <p>This can be either a single table or an array reference of table objects.</p> </li> <li>distinct =&gt; &quot;Alzabo::Runtime::Table&quot; object or objects (optional) <p>If this parameter is given, it indicates that results from the join should never contain repeated rows.</p> <p>This can be used in place of the &quot;select&quot; parameter to indicate from which tables you want rows returned. The &quot;select&quot; parameter, if given, supercedes this parameter.</p> <p>For some databases (notably Postgres), if you want to do a &quot;SELECT DISTINCT&quot; query then all of the columns mentioned in your &quot;ORDER BY&quot; clause must also be in your SELECT clause. Alzabo will make sure this is the case, but it may cause more rows to be returned than you expected, though this depends on the query.</p> <p><b>NOTE:</b> The adding of columns to the SELECT clause from the ORDER BY clause is considered experimental, because it can change the expected results in some cases.</p> </li> <li>where (optional) <p>See the documentation on where clauses for the Alzabo::Runtime::Table class.</p> </li> <li>order_by (optional) <p>See the documentation on order by clauses for the Alzabo::Runtime::Table class.</p> </li> <li>limit (optional) <p>See the documentation on limit clauses for the Alzabo::Runtime::Table class.</p> </li>
</ul>
<p>If the &quot;select&quot; parameter specified that more than one table is desired, then this method will return n JoinCursor object representing the results of the join. Otherwise, the method returns a RowCursor object.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>one_row</h3>
<p>This method takes the exact same parameters as the &quot;join()&quot; method but instead of returning a cursor, it returns a single array of row objects. These will be the rows representing the first row (a set of one or more table's primary keys) that is returned by the database.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>function and select</h3>
<p>These two methods differ only in their return values.</p>
<p>They both take the following parameters:</p>
<ul> <li>select =&gt; $function or [ scalars, SQL functions and/or &quot;Alzabo::Column&quot; objects ] <p>If you pass an array reference for this parameter, it may contain scalars, SQL functions, or column objects. For example:</p>  <pre>  $schema-&gt;function( select =&gt;
                     [ 1,
                       $foo-&gt;column('name'),
                       LENGTH( $foo-&gt;column('name') ) ],
                     join =&gt; [ $foo, $bar_table ],
                   );
    </pre> <p>This is equivalent to the following SQL:</p>  <pre>  SELECT 1, foo.name, LENGTH( foo.name )
    FROM foo, bar
   WHERE ...
    </pre> </li> <li>join <p>See the documentation on the join parameter for the join method.</p> </li> <li>where <p>See the documentation on where clauses for the Alzabo::Runtime::Table class.</p> </li> <li>order_by <p>See the documentation on order by clauses for the Alzabo::Runtime::Table class.</p> </li> <li>group_by <p>See the documentation on group by clauses for the Alzabo::Runtime::Table class.</p> </li> <li>having <p>This parameter is specified in the same way as the &quot;where&quot; parameter, but is used to generate a &quot;HAVING&quot; clause. It only allowed when you also specify a &quot;group_by&quot; parameter.</p> </li> <li>limit <p>See the documentation on limit clauses for the Alzabo::Runtime::Table class.</p> </li>
</ul>
<p>These methods are used to call arbitrary SQL functions such as 'AVG' or 'MAX', and to select data from individual columns. The function (or functions) should be the return values from the functions exported by the SQLMaker subclass that you are using. Please see Using SQL functions for more details.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p>
<p><i></i><b><i>function()</i></b><i> return values</i></p>
<p>The return value of this method is highly context sensitive.</p>
<p>If you only requested a single element in your &quot;select&quot; parameter, such as &quot;DISTINCT(foo)&quot;, then it returns the first value in scalar context and all the values as an array in list context.</p>
<p>If you requested multiple functions such as &quot;AVG(foo), MAX(foo)&quot;, then it returns a single array reference, the first row of values, in scalar context and a list of array references in list context.</p>
<p><i></i><b><i>select()</i></b><i> return values</i></p>
<p>This method always returns a new &quot;Alzabo::DriverStatement&quot; object containing the results of the query. This object has an interface very similar to the Alzabo cursor interface, and has methods such as &quot;next()&quot;, &quot;next_as_hash()&quot;, etc.</p> <h3>row_count</h3>
<p>This method is simply a shortcut to get the result of COUNT('*') for a join. It equivalent to calling &quot;function()&quot; with a &quot;select&quot; parameter of &quot;COUNT('*')&quot;.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p> <h3>prefetch_all</h3>
<p>This method will set all the tables in the schema to prefetch all their columns. See the lazy column loading section in &quot;Alzabo::Runtime::Table&quot; for more details.</p> <h3>prefetch_all_but_blobs</h3>
<p>This method will set all the tables in the schema to prefetch all their non-blob-type columns.</p>
<p>This method is called as soon as a schema is loaded.</p> <h3>prefetch_none</h3>
<p>This method turns of all prefetching.</p> <h3>name</h3>
<p>Returns a string containing the name of the schema.</p> <h3>tables (@optional_list)</h3>
<p>If no arguments are given, this method returns a list of all &quot;Alzabo::Runtime::Table&quot; objects in the schema, or in a scalar context the number of such tables. If one or more arguments are given, returns a list of table objects with those names, in the same order given (or the number of such tables in a scalar context, but this isn't terribly useful).</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the schema does not contain one or more of the specified tables.</p> <h3>table ($name)</h3>
<p>Returns an &quot;Alzabo::Runtime::Table&quot; object representing the specified table.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the schema does not contain the table.</p> <h3>has_table ($name)</h3>
<p>Returns a boolean value indicating whether the table exists in the schema.</p> <h3>begin_work</h3>
<p>Starts a transaction. Calls to this function may be nested and it will be handled properly.</p> <h3>rollback</h3>
<p>Rollback a transaction.</p> <h3>commit</h3>
<p>Finishes a transaction with a commit. If you make multiple calls to &quot;begin_work()&quot;, make sure to call this method the same number of times.</p> <h3>run_in_transaction ( sub { code... } )</h3>
<p>This method takes a subroutine reference and wraps it in a transaction.</p>
<p>It will preserve the context of the caller and returns whatever the wrapped code would have returned.</p> <h3>driver</h3>
<p>Returns the &quot;Alzabo::Driver&quot; object for the schema.</p> <h3>rules</h3>
<p>Returns the &quot;Alzabo::RDBMSRules&quot; object for the schema.</p> <h3>sqlmaker</h3>
<p>Returns the &quot;Alzabo::SQLMaker&quot; object for the schema.</p> <h2>JOINING A TABLE MORE THAN ONCE</h2>
<p>It is possible to join to the same table more than once in a query. Table objects contain an &quot;alias()&quot; method that, when called, returns an object that can be used in the same query as the original table object, but which will be treated as a separate table. This faciliaties queries similar to the following SQL::</p>

<pre>  SELECT ... FROM Foo AS F1, Foo as F2, Bar AS B ...
</pre>
<p>The object returned from the table functions more or less exactly like a table object. When using this table to set where clause or order by (or any other) conditions, it is important that the column objects for these conditions be retrieved from the alias object.</p>
<p>For example:</p>

<pre> my $foo_alias = $foo-&gt;alias;
 my $cursor = $schema-&gt;join( select =&gt; $foo,
                             join   =&gt; [ $foo, $bar, $foo_alias ],
                             where  =&gt; [ [ $bar-&gt;column('baz'), '=', 10 ],
                                         [ $foo_alias-&gt;column('quux'), '=', 100 ] ],
                             order_by =&gt; $foo_alias-&gt;column('briz') );
</pre>
<p>If we were to use the $foo object to retrieve the 'quux' and 'briz' columns then the join would simply not work as expected.</p>
<p>It is also possible to use multiple aliases of the same table in a join, so that this will work properly:</p>

<pre> my $foo_alias1 = $foo-&gt;alias;
 my $foo_alias2 = $foo-&gt;alias;
</pre> <h2>USER AND PASSWORD INFORMATION</h2>
<p>This information is never saved to disk. This means that if you're operating in an environment where the schema object is reloaded from disk every time it is used, such as a CGI program spanning multiple requests, then you will have to make a new connection every time. In a persistent environment, this is not a problem. For example, in a mod_perl environment, you could load the schema and call the &quot;set_user()&quot; and &quot;set_password()&quot; methods in the server startup file. Then all the mod_perl children will inherit the schema with the user and password already set. Otherwise you will have to provide it for each request.</p>
<p>You may ask why you have to go to all this trouble to deal with the user and password information. The basic reason was that I did not feel I could come up with a solution to this problem that was secure, easy to configure and use, and cross-platform compatible. Rather, I think it is best to let each user decide on a security practice with which they feel comfortable.</p>
<p>In addition, there are a number of modules aimed at helping store and use this sort of information on CPAN, including &quot;DBIx::Connect&quot; and &quot;AppConfig&quot;, among others.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
