---
title: "Alzabo::QuickRef(3)"
name: "alzabo-quickref"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-quickref/"
description: "Alzabo::QuickRef – A quick reference to methods in the Alzabo classes"
---

<p>Alzabo::QuickRef – A quick reference to methods in the Alzabo classes</p> <h2>GENERAL</h2>
<p>This reference is intended to provide a quick reference to <i>some</i> of the more commonly used methods that Alzabo provides. In addition, this reference can give you an idea of what classes contain certain <i>types</i> of methods, so you have an idea of where to look in order to figure out how to achieve a certain task.</p> <h3>Alzabo, Alzabo::Create, and Alzabo::Runtime</h3>
<p>These modules are mostly used just to load other modules. The &quot;Alzabo::Runtime&quot; module can be used to preload schemas at compile time by doing:</p>

<pre>  use Alzabo::Runtime qw( schema1 schema2 schema3 );
</pre> <h3>Alzabo::MethodMaker</h3>
<p>This module can be used to generate many useful convenience methods. This is done by auto-generating methods in new packages and re-blessing some of the schema objects into these packages. To have it generate all the possible methods for a schema you would do:</p>

<pre>  use Alzabo::MethodMaker ( schema =&gt; 'some_schema',
                            # Root for new packages
                            class_root =&gt; 'My::Data',
                            # Make all possible methods
                            all =&gt; 1 );
</pre>
<p>This will make convenience methods for such things as getting table and column objects, following various types of foreign keys, and getting data from row objects.</p> <h2>METHODS</h2> <h3>Retrieving data</h3>
<p><i>Alzabo::Runtime::Schema</i></p>
<p>This object allows you to connect to the database. It contains several data retrieval methods including &quot;join&quot;.</p>
<ul> <li>load_from_file <p>Load an existing schema object from disk. Returns a new schema object.</p> </li> <li>set_user ($user) <p>Set the username to be used when connecting to the database.</p> </li> <li>set_password ($password) <p>Set the password to be used when connecting to the database.</p> </li> <li>set_host ($host) <p>Set the host to be used when connecting to the database.</p> </li> <li>connect (%params) <p>Connect to the RDBMS. This will use the previously set username/password/host, though these can be overridden by the %params given to the call.</p> <p><b>Important</b>: This method must be called before any data retrieval is attempted.</p> </li> <li>join <p>Fetch rows from one or more tables based on a table join. Returns either a &quot;Alzabo::Runtime::RowCursor&quot; or &quot;Alzabo::Runtime::JoinCursor&quot; object.</p> </li> <li>function/select <p>Allows you to execute arbitrary column aggregate SQL functions such as &quot;AVG&quot; or &quot;MAX&quot; with a multi-table join.</p> </li> <li>table ($name) <p>Returns an &quot;Alzabo::Runtime::Table&quot; object. This is important because most of the row fetching operations are table object methods.</p> </li>
</ul>
<p><i>Alzabo::Runtime::Table</i></p>
<p>Objects in this class have methods allowing you to insert new rows as well as retrieving exist data in the form of &quot;Alzabo::Runtime::Row&quot; or &quot;Alzabo::Runtime::RowCursor&quot; objects.</p>
<p>All methods that return a single row return an &quot;Alzabo::Runtime::Row&quot; object.</p>
<p>All methods that return multiple rows return an &quot;Alzabo::Runtime::RowCursor&quot; object.</p>
<p>All methods that return rows can be given the &quot;no_cache&quot; parameter, which ensures that the row(s) returned will not be cached. Rows obtained in this manner should not be updated or deleted, as this will play havoc with the caching system. See the &quot;Alzabo::Runtime::Row&quot; documentation for more details.</p>
<p>All methods that return multiple rows in the form of a cursor object can take an &quot;order_by&quot; parameter. See the &quot;Alzabo::Runtime::Table&quot; documentation for more details.</p>
<ul> <li>insert <p>Insert a new row and return it.</p> </li> <li>row_by_pk <p>Returns the row identified by the primary key give.</p> </li> <li>rows_where <p>Retrieves a set of rows based on a where clause. Please see the method documentation for details on how where clauses are constructed.</p> </li> <li>all_rows <p>Retrieves all the rows in the table.</p> </li> <li>function/select <p>Allows you to execute arbitrary column aggregate SQL functions such as &quot;AVG&quot; or &quot;MAX&quot;.</p> </li> <li>potential_row <p>Make a new &quot;Alzabo::Runtime::Row&quot; in the &quot;potential&quot; state.</p> </li>
</ul>
<p><i>Alzabo::Runtime::Row</i></p>
<p>Objects in this class represent a single row of data. You can retrieve the actual column values from it, update it, or delete it.</p>
<ul> <li>select (@list_of_column_names) <p>Given a list of column names, this method returns the values for those columns.</p> </li> <li>update (%hash_of_columns_and_values) <p>Given a hash of columns and values, this method will update the database and the object to match those values.</p> </li> <li>delete <p>Deletes the row from the database. Further attempts to retrieve data from this row will throw an exception.</p> </li> <li>rows_by_foreign_key <p>Given a foreign key object from the row's table to another table, returns either an &quot;Alzabo::Runtime::Row&quot; object or an &quot;Alzabo::Runtime::RowCursor&quot; object for the row(s) in the table to which the relationship exists, based on the value of the relevant column(s) in the current row.</p> <p>This method can also take a &quot;no_cache&quot; and/or &quot;order_by&quot; parameter.</p> </li>
</ul>
<p><i>Alzabo::Runtime::RowCursor</i></p>
<p>Objects in this class are used to return multiple rows as a cursor, rather than as a list. This is much more efficient, at the expense of a few extra lines in your code.</p>
<ul> <li>next <p>Returns the next &quot;Alzabo::Runtime::Row&quot; object, or undef if there are no more.</p> </li> <li>all_rows <p>Returns a list of all the remaining &quot;Alzabo::Runtime::Row&quot; objects, or an empty list if there are no more.</p> </li>
</ul> <h3>Creating/removing a schema</h3>
<p><i>Alzabo::Create::Schema</i></p>
<p>This object represents a schema, and contains one or more table objects. It is only used when creating or altering a schema, as opposed to when fetching data. Data manipulation is done via the &quot;Alzabo::Runtime::*&quot; classes.</p>
<ul> <li>reverse_engineer <p>Connect to a database and reverse engineer a schema. Returns a new schema object.</p> </li> <li>load_from_file <p>Load an existing schema object from disk. Returns a new schema object.</p> </li> <li>create <p>If the schema has not yet been instantiated in an RDBMS, this method will instantiate the schema. If it has been previously instantiated, it will bring the schema in the RDBMS into sync with its object representation (altering tables/columns, etc.) Where possible, exist data will be preserved.</p> </li> <li>make_sql <p>Returns an array, each element of which is a SQL statement. The SQL is either the SQL to create the schema from scratch or the SQL needed to update the RDBMS to match the current object. See the &quot;create&quot; method for more details.</p> </li> <li>drop <p>Drop the database from the RDBMS where it was created. Does not remove the schema object itself from disk.</p> </li> <li>delete <p>Delete the schema object files from disk. Does not drop the database from the RDBMS.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
