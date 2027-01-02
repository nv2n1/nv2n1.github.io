---
title: "Alzabo::Runtime::Row(3)"
name: "alzabo-runtime-row"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-row/"
description: "Alzabo::Runtime::Row – Row objects"
---

<p>Alzabo::Runtime::Row – Row objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Runtime::Row;
  my $row = $table-&gt;row_by_pk( pk =&gt; 1 );
  $row-&gt;select('foo');
  $row-&gt;update( bar =&gt; 5 );
  $row-&gt;delete;</code></pre><h2>DESCRIPTION</h2>
<p>These objects represent actual rows from the database containing actual data. In general, you will want to use the &quot;Alzabo::Runtime::Table&quot; object to retrieve rows. The &quot;Alzabo::Runtime::Table&quot; object can return either single rows or row cursors.</p> <h2>ROW STATES</h2>
<p>Row objects can have a variety of states. Most row objects are &quot;live&quot;, which means they represent an actual row object. A row can be changed to the &quot;deleted&quot; state by calling its &quot;delete()&quot; method. This is a row that no longer exists in the database. Most method calls on rows in this state cause an exception.</p>
<p>There is also a &quot;potential&quot; state, for objects which do not represent actual database rows. You can call &quot;make_live()&quot; on these rows in order to change their state to &quot;live&quot;.</p>
<p>Finally, there is an &quot;in cache&quot; state, which is identical to the &quot;live&quot; state, except that it is used for object's that are cached via the &quot;Alzabo::Runtime::UniqueRowCache&quot; class.</p> <h2>METHODS</h2>
<p>Row objects offer the following methods:</p> <h3>select (@list_of_column_names)</h3>
<p>Returns a list of values matching the specified columns in a list context. In scalar context it returns only a single value (the first column specified).</p>
<p>If no columns are specified, it will return the values for all of the columns in the table, in the order that are returned by &quot;Alzabo::Runtime::Table-&gt;columns&quot;.</p>
<p>This method throws an &quot;Alzabo::Runtime::NoSuchRowException&quot; if called on a deleted row.</p> <h3>select_hash (@list_of_column_names)</h3>
<p>Returns a hash of column names to values matching the specified columns.</p>
<p>If no columns are specified, it will return the values for all of the columns in the table.</p>
<p>This method throws an &quot;Alzabo::Runtime::NoSuchRowException&quot; if called on a deleted row.</p> <h3>update (%hash_of_columns_and_values)</h3>
<p>Given a hash of columns and values, attempts to update the database to and the object to represent these new values.</p>
<p>It returns a boolean value indicating whether or not any data was actually modified.</p>
<p>This method throws an &quot;Alzabo::Runtime::NoSuchRowException&quot; if called on a deleted row.</p> <h3>refresh</h3>
<p>Refreshes the object against the database. This can be used when you want to ensure that a row object is up to date in regards to the database state.</p>
<p>This method throws an &quot;Alzabo::Runtime::NoSuchRowException&quot; if called on a deleted row.</p> <h3>delete</h3>
<p>Deletes the row from the RDBMS and changes the object's state to deleted.</p>
<p>For potential rows, this method simply changes the object's state.</p>
<p>This method throws an &quot;Alzabo::Runtime::NoSuchRowException&quot; if called on a deleted row.</p> <h3>id_as_string</h3>
<p>Returns the row's id value as a string. This can be passed to the &quot;Alzabo::Runtime::Table-&gt;row_by_id&quot; method to recreate the row later.</p>
<p>For potential rows, this method always return an empty string.</p>
<p>This method throws an &quot;Alzabo::Runtime::NoSuchRowException&quot; if called on a deleted row.</p> <h3>is_live</h3>
<p>Indicates whether or not the given row represents an actual row in the database.</p> <h3>is_potential</h3>
<p>Indicates whether or not the given row represents an actual row in the datatbase.</p> <h3>is_deleted</h3>
<p>Indicates whether or not the given row has been deleted</p> <h3>table</h3>
<p>Returns the &quot;Alzabo::Runtime::Table&quot; object that this row belongs to.</p> <h3>schema</h3>
<p>Returns the &quot;Alzabo::Runtime::Schema&quot; object that this row's table belongs to. This is a shortcut for &quot;$row-&gt;table-&gt;schema&quot;.</p> <h3>rows_by_foreign_key</h3>
<p>This method is used to retrieve row objects from other tables by &quot;following&quot; a relationship between two tables.</p>
<p>It takes the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>foreign_key =&gt; &quot;Alzabo::Runtime::ForeignKey&quot; object</dd>
</dl>
<p>Given a foreign key object, this method returns either a row object or a row cursor object the row(s) in the table to which the relationship exist.</p>
<p>The type of object returned is based on the cardinality of the relationship. If the relationship says that there could only be one matching row, then a row object is returned, otherwise it returns a cursor.</p> <h2>POTENTIAL ROWS</h2>
<p>The &quot;potential&quot; row state is used for rows which do not yet exist in the database. These are created via the &quot;Alzabo::Runtime::Table-&gt;potential_row&quot; method.</p>
<p>They are useful when you need a placeholder object which you can update and select from, but you don't actually want to commit the data to the database.</p>
<p>These objects are not cached.</p>
<p>Once &quot;make_live()&quot; is called, the object's state becomes &quot;live&quot;.</p>
<p>Potential rows have looser constraints for column values than regular rows. When creating a new potential row, it is ok if none of the columns are defined. If a column has a default, and a value for that column is not given, then the default will be used. However, you cannot update a column in a potential row to undef (NULL) if the column is not nullable.</p>
<p>No attempt is made to enforce referential integrity constraints on these objects.</p>
<p>You cannot set a column's value to a database function like &quot;<b>NOW()</b>&quot;, because this requires interaction with the database.</p> <h3>make_live</h3>
<p>This method inserts the row into the database and changes the object's state to &quot;live&quot;.</p>
<p>This means that all references to the potential row object will now be references to the real object (which is a good thing).</p>
<p>This method can take any parameters that can be passed to the &quot;Alzabo::Runtime::Table-&gt;insert&quot; method.</p>
<p>Any columns already set will be passed to the &quot;insert&quot; method, including primary key values. However, these will be overridden, on a column by column basis, by a &quot;pk&quot; or &quot;values&quot; parameters given to the &quot;(make_live()&quot; method.</p>
<p>Calling this method on a row object that is not in the &quot;potential&quot; state will cause an &quot;Alzabo::Runtime::LogicException&quot;</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
