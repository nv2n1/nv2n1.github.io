---
title: "DBIx::Class::Row(3)"
name: "dbix-class-row"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-row/"
description: "DBIx::Class::Row – Basic row methods"
---

<p>DBIx::Class::Row – Basic row methods</p>  <h2>DESCRIPTION</h2>
<p>This class is responsible for defining and doing basic operations on rows derived from DBIx::Class::ResultSource objects.</p>
<p>Result objects are returned from DBIx::Class::ResultSets using the create, find, next and all methods, as well as invocations of 'single' ( belongs_to, has_one or might_have) relationship accessors of Result objects.</p> <h2>NOTE</h2>
<p>All &quot;Row objects&quot; derived from a Schema-attached DBIx::Class::ResultSet object (such as a typical &quot;search-&gt; next&quot; call) are actually Result instances, based on your application's Result Class.</p>
<p>DBIx::Class::Row implements most of the row-based communication with the underlying storage, but a Result class <b>should not inherit from it directly</b>. Usually, Result classes inherit from DBIx::Class::Core, which in turn combines the methods from several classes, one of them being DBIx::Class::Row. Therefore, while many of the methods available to a DBIx::Class::Core-derived Result class are described in the following documentation, it does not detail all of the methods available to Result objects. Refer to DBIx::Class::Manual::ResultClass for more info.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $result = My::Class-&gt;new(\%attrs);
  my $result = $schema-&gt;resultset('MySource')-&gt;new(\%colsandvalues);
</pre>
<dl> 
<dt>Arguments: \%attrs or \%colsandvalues</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>While you can create a new result object by calling &quot;new&quot; directly on this class, you are better off calling it on a DBIx::Class::ResultSet object.</p>
<p>When calling it directly, you will not get a complete, usable row object until you pass or set the &quot;result_source&quot; attribute, to a DBIx::Class::ResultSource instance that is attached to a DBIx::Class::Schema with a valid connection.</p>
<p>$attrs is a hashref of column name, value data. It can also contain some other attributes such as the &quot;result_source&quot;.</p>
<p>Passing an object, or an arrayref of objects as a value will call &quot;set_from_related&quot; in DBIx::Class::Relationship::Base for you. When passed a hashref or an arrayref of hashrefs as the value, these will be turned into objects via new_related, and treated as if you had passed objects.</p>
<p>For a more involved explanation, see &quot;create&quot; in DBIx::Class::ResultSet.</p>
<p>Please note that if a value is not passed to new, no value will be sent in the SQL INSERT call, and the column will therefore assume whatever default value was specified in your database. While DBIC will retrieve the value of autoincrement columns, it will never make an explicit database trip to retrieve default values assigned by the RDBMS. You can explicitly request that all values be fetched back from the database by calling &quot;discard_changes&quot;, or you can supply an explicit &quot;undef&quot; to columns with NULL as the default, and save yourself a SELECT.</p>

<pre> CAVEAT:
 The behavior described above will backfire if you use a foreign key column
 with a database-defined default. If you call the relationship accessor on
 an object that doesn't have a set value for the FK column, DBIC will throw
 an exception, as it has no way of knowing the PK of the related object (if
 there is one).
</pre> <h3>$column_accessor</h3>
<pre>  # Each pair does the same thing
  # (un-inflated, regular column)
  my $val = $result-&gt;get_column('first_name');
  my $val = $result-&gt;first_name;
  $result-&gt;set_column('first_name' =&gt; $val);
  $result-&gt;first_name($val);
  # (inflated column via DBIx::Class::InflateColumn::DateTime)
  my $val = $result-&gt;get_inflated_column('last_modified');
  my $val = $result-&gt;last_modified;
  $result-&gt;set_inflated_column('last_modified' =&gt; $val);
  $result-&gt;last_modified($val);
</pre>
<dl> 
<dt>Arguments: $value?</dt> 
 
<dt>Return Value: $value</dt> 

</dl>
<p>A column accessor method is created for each column, which is used for getting/setting the value for that column.</p>
<p>The actual method name is based on the accessor name given during the Result Class column definition . Like &quot;set_column&quot;, this will not store the data in the database until &quot;insert&quot; or &quot;update&quot; is called on the row.</p> <h3>insert</h3>
<pre>  $result-&gt;insert;
</pre>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Inserts an object previously created by &quot;new&quot; into the database if it isn't already in there. Returns the object itself. To insert an entirely new row into the database, use &quot;create&quot; in DBIx::Class::ResultSet.</p>
<p>To fetch an uninserted result object, call new_result on a resultset.</p>
<p>This will also insert any uninserted, related objects held inside this one, see &quot;create&quot; in DBIx::Class::ResultSet for more details.</p> <h3>in_storage</h3>
<pre>  $result-&gt;in_storage; # Get value
  $result-&gt;in_storage(1); # Set value
</pre>
<dl> 
<dt>Arguments: none or 1|0</dt> 
 
<dt>Return Value: 1|0</dt> 

</dl>
<p>Indicates whether the object exists as a row in the database or not. This is set to true when &quot;find&quot; in DBIx::Class::ResultSet, &quot;create&quot; in DBIx::Class::ResultSet or &quot;insert&quot; in DBIx::Class::Row are invoked.</p>
<p>Creating a result object using &quot;new_result&quot; in DBIx::Class::ResultSet, or calling &quot;delete&quot; on one, sets it to false.</p> <h3>update</h3>
<pre>  $result-&gt;update(\%columns?)
</pre>
<dl> 
<dt>Arguments: none or a hashref</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Throws an exception if the result object is not yet in the database, according to &quot;in_storage&quot;. Returns the object itself.</p>
<p>This method issues an SQL UPDATE query to commit any changes to the object to the database if required (see &quot;get_dirty_columns&quot;). It throws an exception if a proper WHERE clause uniquely identifying the database row can not be constructed (see significance of primary keys for more details).</p>
<p>Also takes an optional hashref of &quot;column_name =&gt; value&quot; pairs to update on the object first. Be aware that the hashref will be passed to &quot;set_inflated_columns&quot;, which might edit it in place, so don't rely on it being the same after a call to &quot;update&quot;. If you need to preserve the hashref, it is sufficient to pass a shallow copy to &quot;update&quot;, e.g. ( { %{ $href } } )</p>
<p>If the values passed or any of the column values set on the object contain scalar references, e.g.:</p>

<pre>  $result-&gt;last_modified(\'NOW()')-&gt;update();
  # OR
  $result-&gt;update({ last_modified =&gt; \'NOW()' });
</pre>
<p>The update will pass the values verbatim into SQL. (See SQL::Abstract::Classic docs). The values in your Result object will NOT change as a result of the update call, if you want the object to be updated with the actual values from the database, call &quot;discard_changes&quot; after the update.</p>

<pre>  $result-&gt;update()-&gt;discard_changes();
</pre>
<p>To determine before calling this method, which column values have changed and will be updated, call &quot;get_dirty_columns&quot;.</p>
<p>To check if any columns will be updated, call &quot;is_changed&quot;.</p>
<p>To force a column to be updated, call &quot;make_column_dirty&quot; before this method.</p> <h3>delete</h3>
<pre>  $result-&gt;delete
</pre>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Throws an exception if the object is not in the database according to &quot;in_storage&quot;. Also throws an exception if a proper WHERE clause uniquely identifying the database row can not be constructed (see significance of primary keys for more details).</p>
<p>The object is still perfectly usable, but &quot;in_storage&quot; will now return 0 and the object must be reinserted using &quot;insert&quot; before it can be used to &quot;update&quot; the row again.</p>
<p>If you delete an object in a class with a &quot;has_many&quot; relationship, an attempt is made to delete all the related objects as well. To turn this behaviour off, pass &quot;cascade_delete =&gt; 0&quot; in the $attr hashref of the relationship, see DBIx::Class::Relationship. Any database-level cascade or restrict will take precedence over a DBIx-Class-based cascading delete, since DBIx-Class <b>deletes the</b> <b>main row first</b> and only then attempts to delete any remaining related rows.</p>
<p>If you delete an object within a <b>txn_do()</b> (see &quot;txn_do&quot; in DBIx::Class::Storage) and the transaction subsequently fails, the result object will remain marked as not being in storage. If you know for a fact that the object is still in storage (i.e. by inspecting the cause of the transaction's failure), you can use &quot;$obj-&gt;in_storage(1)&quot; to restore consistency between the object and the database. This would allow a subsequent &quot;$obj-&gt;delete&quot; to work as expected.</p>
<p>See also &quot;delete&quot; in DBIx::Class::ResultSet.</p> <h3>get_column</h3>
<pre>  my $val = $result-&gt;get_column($col);
</pre>
<dl> 
<dt>Arguments: $columnname</dt> 
 
<dt>Return Value: The value of the column</dt> 

</dl>
<p>Throws an exception if the column name given doesn't exist according to has_column.</p>
<p>Returns a raw column value from the result object, if it has already been fetched from the database or set by an accessor.</p>
<p>If an inflated value has been set, it will be deflated and returned.</p>
<p>Note that if you used the &quot;columns&quot; or the &quot;select/as&quot; search attributes on the resultset from which $result was derived, and <b>did not include</b> $columnname in the list, this method will return &quot;undef&quot; even if the database contains some value.</p>
<p>To retrieve all loaded column values as a hash, use &quot;get_columns&quot;.</p> <h3>has_column_loaded</h3>
<pre>  if ( $result-&gt;has_column_loaded($col) ) {
     print &quot;$col has been loaded from db&quot;;
  }
</pre>
<dl> 
<dt>Arguments: $columnname</dt> 
 
<dt>Return Value: 0|1</dt> 

</dl>
<p>Returns a true value if the column value has been loaded from the database (or set locally).</p> <h3>get_columns</h3>
<pre>  my %data = $result-&gt;get_columns;
</pre>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: A hash of columnname, value pairs.</dt> 

</dl>
<p>Returns all loaded column data as a hash, containing raw values. To get just one value for a particular column, use &quot;get_column&quot;.</p>
<p>See &quot;get_inflated_columns&quot; to get the inflated values.</p> <h3>get_dirty_columns</h3>
<pre>  my %data = $result-&gt;get_dirty_columns;
</pre>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: A hash of column, value pairs</dt> 

</dl>
<p>Only returns the column, value pairs for those columns that have been changed on this object since the last &quot;update&quot; or &quot;insert&quot; call.</p>
<p>See &quot;get_columns&quot; to fetch all column/value pairs.</p> <h3>make_column_dirty</h3>
<pre>  $result-&gt;make_column_dirty($col)
</pre>
<dl> 
<dt>Arguments: $columnname</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>
<p>Throws an exception if the column does not exist.</p>
<p>Marks a column as having been changed regardless of whether it has really changed.</p> <h3>get_inflated_columns</h3>
<pre>  my %inflated_data = $obj-&gt;get_inflated_columns;
</pre>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: A hash of column, object|value pairs</dt> 

</dl>
<p>Returns a hash of all column keys and associated values. Values for any columns set to use inflation will be inflated and returns as objects.</p>
<p>See &quot;get_columns&quot; to get the uninflated values.</p>
<p>See DBIx::Class::InflateColumn for how to setup inflation.</p> <h3>set_column</h3>
<pre>  $result-&gt;set_column($col =&gt; $val);
</pre>
<dl> 
<dt>Arguments: $columnname, $value</dt> 
 
<dt>Return Value: $value</dt> 

</dl>
<p>Sets a raw column value. If the new value is different from the old one, the column is marked as dirty for when you next call &quot;update&quot;.</p>
<p>If passed an object or reference as a value, this method will happily attempt to store it, and a later &quot;insert&quot; or &quot;update&quot; will try and stringify/numify as appropriate. To set an object to be deflated instead, see &quot;set_inflated_columns&quot;, or better yet, use &quot;$column_accessor&quot;.</p> <h3>set_columns</h3>
<pre>  $result-&gt;set_columns({ $col =&gt; $val, ... });
</pre>
<dl> 
<dt>Arguments: \%columndata</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Sets multiple column, raw value pairs at once.</p>
<p>Works as &quot;set_column&quot;.</p> <h3>set_inflated_columns</h3>
<pre>  $result-&gt;set_inflated_columns({ $col =&gt; $val, $rel_name =&gt; $obj, ... });
</pre>
<dl> 
<dt>Arguments: \%columndata</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Sets more than one column value at once. Any inflated values are deflated and the raw values stored.</p>
<p>Any related values passed as Result objects, using the relation name as a key, are reduced to the appropriate foreign key values and stored. If instead of related result objects, a hashref of column, value data is passed, will create the related object first then store.</p>
<p>Will even accept arrayrefs of data as a value to a &quot;has_many&quot; in DBIx::Class::Relationship key, and create the related objects if necessary.</p>
<p>Be aware that the input hashref might be edited in place, so don't rely on it being the same after a call to &quot;set_inflated_columns&quot;. If you need to preserve the hashref, it is sufficient to pass a shallow copy to &quot;set_inflated_columns&quot;, e.g. ( { %{ $href } } )</p>
<p>See also &quot;set_from_related&quot; in DBIx::Class::Relationship::Base.</p> <h3>copy</h3>
<pre>  my $copy = $orig-&gt;copy({ change =&gt; $to, ... });
</pre>
<dl> 
<dt>Arguments: \%replacementdata</dt> 
 
<dt>Return Value: $result copy</dt> 

</dl>
<p>Inserts a new row into the database, as a copy of the original object. If a hashref of replacement data is supplied, these will take precedence over data in the original. Also any columns which have the column info attribute &quot;is_auto_increment =&gt; 1&quot; are explicitly removed before the copy, so that the database can insert its own autoincremented values into the new object.</p>
<p>Relationships will be followed by the copy procedure <b>only</b> if the relationship specifies a true value for its cascade_copy attribute. &quot;cascade_copy&quot; is set by default on &quot;has_many&quot; relationships and unset on all others.</p> <h3>store_column</h3>
<pre>  $result-&gt;store_column($col =&gt; $val);
</pre>
<dl> 
<dt>Arguments: $columnname, $value</dt> 
 
<dt>Return Value: The value sent to storage</dt> 

</dl>
<p>Set a raw value for a column without marking it as changed. This method is used internally by &quot;set_column&quot; which you should probably be using.</p>
<p>This is the lowest level at which data is set on a result object, extend this method to catch all data setting methods.</p> <h3>inflate_result</h3>
<pre>  Class-&gt;inflate_result($result_source, \%me, \%prefetch?)
</pre>
<dl> 
<dt>Arguments: $result_source, \%columndata, \%prefetcheddata</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>All DBIx::Class::ResultSet methods that retrieve data from the database and turn it into result objects call this method.</p>
<p>Extend this method in your Result classes to hook into this process, for example to rebless the result into a different class.</p>
<p>Reblessing can also be done more easily by setting &quot;result_class&quot; in your Result class. See &quot;result_class&quot; in DBIx::Class::ResultSource.</p>
<p>Different types of results can also be created from a particular DBIx::Class::ResultSet, see &quot;result_class&quot; in DBIx::Class::ResultSet.</p> <h3>update_or_insert</h3>
<pre>  $result-&gt;update_or_insert
</pre>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: Result of update or insert operation</dt> 

</dl>
<p>&quot;update&quot;s the object if it's already in the database, according to &quot;in_storage&quot;, else &quot;insert&quot;s it.</p> <h3>insert_or_update</h3>
<pre>  $obj-&gt;insert_or_update
</pre>
<p>Alias for &quot;update_or_insert&quot;</p> <h3>is_changed</h3>
<pre>  my @changed_col_names = $result-&gt;is_changed();
  if ($result-&gt;is_changed()) { ... }
</pre>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: 0|1 or @columnnames</dt> 

</dl>
<p>In list context returns a list of columns with uncommited changes, or in scalar context returns a true value if there are uncommitted changes.</p> <h3>is_column_changed</h3>
<pre>  if ($result-&gt;is_column_changed('col')) { ... }
</pre>
<dl> 
<dt>Arguments: $columname</dt> 
 
<dt>Return Value: 0|1</dt> 

</dl>
<p>Returns a true value if the column has uncommitted changes.</p> <h3>result_source</h3>
<pre>  my $resultsource = $result-&gt;result_source;
</pre>
<dl> 
<dt>Arguments: $result_source?</dt> 
 
<dt>Return Value: $result_source</dt> 

</dl>
<p>Accessor to the DBIx::Class::ResultSource this object was created from.</p> <h3>register_column</h3>
<pre>  $column_info = { .... };
  $class-&gt;register_column($column_name, $column_info);
</pre>
<dl> 
<dt>Arguments: $columnname, \%columninfo</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>
<p>Registers a column on the class. If the column_info has an 'accessor' key, creates an accessor named after the value if defined; if there is no such key, creates an accessor with the same name as the column</p>
<p>The column_info attributes are described in &quot;add_columns&quot; in DBIx::Class::ResultSource</p> <h3>get_from_storage</h3>
<pre>  my $copy = $result-&gt;get_from_storage($attrs)
</pre>
<dl> 
<dt>Arguments: \%attrs</dt> 
 
<dt>Return Value: A Result object</dt> 

</dl>
<p>Fetches a fresh copy of the Result object from the database and returns it. Throws an exception if a proper WHERE clause identifying the database row can not be constructed (i.e. if the original object does not contain its entire <br/> primary key ). If passed the \%attrs argument, will first apply these attributes to the resultset used to find the row.</p>
<p>This copy can then be used to compare to an existing result object, to determine if any changes have been made in the database since it was created.</p>
<p>To just update your Result object with any latest changes from the database, use &quot;discard_changes&quot; instead.</p>
<p>The \%attrs argument should be compatible with &quot;ATTRIBUTES&quot; in DBIx::Class::ResultSet.</p> <h3>discard_changes</h3>
<pre>  $result-&gt;discard_changes
</pre>
<dl> 
<dt>Arguments: none or $attrs</dt> 
 
<dt>Return Value: self (updates object in-place)</dt> 

</dl>
<p>Re-selects the row from the database, losing any changes that had been made. Throws an exception if a proper &quot;WHERE&quot; clause identifying the database row can not be constructed (i.e. if the original object does not contain its entire primary key).</p>
<p>This method can also be used to refresh from storage, retrieving any changes made since the row was last read from storage.</p>
<p>$attrs, if supplied, is expected to be a hashref of attributes suitable for passing as the second argument to &quot;$resultset-&gt;search($cond, $attrs)&quot;;</p>
<p>Note: If you are using DBIx::Class::Storage::DBI::Replicated as your storage, a default of &quot;{ force_pool =&gt; 'master' }&quot; <br/> is automatically set for you. Prior to &quot;DBIx::Class 0.08109&quot; (before 2010) one would have been required to explicitly wrap the entire operation in a transaction to guarantee that up-to-date results are read from the master database.</p> <h3>throw_exception</h3>
<p>See &quot;throw_exception&quot; in DBIx::Class::Schema.</p> <h3>id</h3>
<pre>  my @pk = $result-&gt;id;
</pre>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Returns: A list of primary key values</dt> 

</dl>
<p>Returns the primary key(s) for a row. Can't be called as a class method. Actually implemented in DBIx::Class::PK</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
