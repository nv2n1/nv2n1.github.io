---
title: "Data::ObjectDriver::BaseObject(3)"
name: "data-objectdriver-baseobject"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-baseobject/"
description: "Data::ObjectDriver::BaseObject – base class for modeled objects"
---

<p>Data::ObjectDriver::BaseObject – base class for modeled objects</p> <h2>SYNOPSIS</h2>
<pre><code>    package Ingredient;
    use base qw( Data::ObjectDriver::BaseObject );
    __PACKAGE__-&gt;install_properties({
        columns     =&gt; [ 'ingredient_id', 'recipe_id', 'name', 'quantity' ],
        datasource  =&gt; 'ingredient',
        primary_key =&gt; [ 'recipe_id', 'ingredient_id' ],
        driver      =&gt; FoodDriver-&gt;driver,
    });
    __PACKAGE__-&gt;has_a(
        { class =&gt; 'Recipe', column =&gt; 'recipe_id', }
    );
    package main;
    my ($ingredient) = Ingredient-&gt;search({ recipe_id =&gt; 4, name =&gt; 'rutabaga' });
    $ingredient-&gt;quantity(7);
    $ingredient-&gt;save();</code></pre><h2>DESCRIPTION</h2>
<p><i>Data::ObjectDriver::BaseObject</i> provides services to data objects modeled with the <i>Data::ObjectDriver</i> object relational mapper.</p> <h2>CLASS DEFINITION</h2> <h3>&quot;Class-&gt;install_properties(\%params)&quot;</h3>
<p>Defines all the properties of the specified object class. Generally you should call install_properties() in the body of your class definition, so the properties can be set when the class is &quot;use&quot;d or &quot;require&quot;d.</p>
<p>Required members of %params are:</p>
<ul> <li>&quot;columns&quot; <p>All the columns in the object class. This property is an arrayref.</p> </li> <li>&quot;datasource&quot; <p>The identifier of the table in which the object class's data are stored. Usually the datasource is simply the table name, but the datasource can be decorated into the table name by the &quot;Data::ObjectDriver::DBD&quot; module if the database requires special formatting of table names.</p> </li> <li>&quot;driver&quot; or &quot;get_driver&quot; <p>The driver used to perform database operations (lookup, update, etc) for the object class.</p> <p>&quot;driver&quot; is the instance of &quot;Data::ObjectDriver&quot; to use. If your driver requires configuration options not available when the properties are initially set, specify a coderef as &quot;get_driver&quot; instead. It will be called the first time the driver is needed, storing the driver in the class's &quot;driver&quot; property for subsequent calls.</p> </li>
</ul>
<p>The optional members of %params are:</p>
<ul> <li>&quot;primary_key&quot; <p>The column or columns used to uniquely identify an instance of the object class. If one column (such as a simple numeric ID) identifies the class, &quot;primary_key&quot; should be a scalar. Otherwise, &quot;primary_key&quot; is an arrayref.</p> </li> <li>&quot;column_defs&quot; <p>Specifies types for specially typed columns, if any, as a hashref. For example, if a column holds a timestamp, name it in &quot;column_defs&quot; as a &quot;date&quot; for proper handling with some &quot;Data::ObjectDriver::Driver::DBD&quot; database drivers. Columns for which types aren't specified are handled as &quot;char&quot; columns.</p> <p>Known &quot;column_defs&quot; types are:</p> </li>
</ul> <ul> <li>&quot;blob&quot; <p>A blob of binary data. &quot;Data::ObjectDriver::Driver::DBD::Pg&quot; maps this to &quot;DBI::Pg::PG_BYTEA&quot;, &quot;DBD::SQLite&quot; to &quot;DBI::SQL_BLOB&quot; and &quot;DBD::Oracle&quot; to &quot;ORA_BLOB&quot;.</p> </li> <li>&quot;bin_char&quot; <p>A non-blob string of binary data. &quot;Data::ObjectDriver::Driver::DBD::SQLite&quot; maps this to &quot;DBI::SQL_BINARY&quot;.</p> </li>
</ul> <p>Other types may be defined by custom database drivers as needed, so consult their documentation.</p> <dl> 
<dt>•</dt> 
<dd>&quot;db&quot; <p>The name of the database. When used with &quot;Data::ObjectDriver::Driver::DBI&quot; type object drivers, this name is passed to the &quot;init_db&quot; method when the actual database handle is being created.</p> </dd>
</dl>
<p>Custom object drivers may define other properties for your object classes. Consult the documentation of those object drivers for more information.</p> <h3>&quot;Class-&gt;install_column($col, $def)&quot;</h3>
<p>Modify the Class definition to declare a new column $col of definition &lt;$def&gt; (see column_defs).</p> <h3>&quot;Class-&gt;has_a(@definitions)&quot;</h3>
<p><b>NOTE:</b> &quot;has_a&quot; is an experimental system, likely to both be buggy and change in future versions.</p>
<p>Defines a foreign key reference between two classes, creating accessor methods to retrieve objects both ways across the reference. For each defined reference, two methods are created: one for objects of class &quot;Class&quot; to load the objects they reference, and one for objects of the referenced class to load the set of &quot;Class&quot; objects that reference <i>them</i>.</p>
<p>For example, this definition:</p>

<pre>    package Ingredient;
    __PACKAGE__-&gt;has_a(
        { class =&gt; 'Recipe', column =&gt; 'recipe_id' },
    );
</pre>
<p>would create &quot;Ingredient-&gt;recipe_obj&quot; and &quot;Recipe-&gt;ingredient_objs&quot; instance methods.</p>
<p>Each member of @definitions is a hashref containing the parameters for creating one accessor method. The required members of these hashes are:</p>
<ul> <li>&quot;class&quot; <p>The class to associate.</p> </li> <li>&quot;column&quot; <p>The column or columns in this class that identify the primary key of the associated object. As with primary keys, use a single scalar string for a single column or an arrayref for a composite key.</p> </li>
</ul>
<p>The optional members of has_a() definitions are:</p>
<ul> <li>&quot;method&quot; <p>The name of the accessor method to create.</p> <p>By default, the method name is the concatenated set of column names with each &quot;_id&quot; suffix removed, and the suffix &quot;_obj&quot; appended at the end of the method name. For example, if &quot;column&quot; were &quot;['recipe_id', 'ingredient_id']&quot;, the resulting method would be called &quot;recipe_ingredient_obj&quot; by default.</p> </li> <li>&quot;cached&quot; <p>Whether to keep a reference to the foreign object once it's loaded. Subsequent calls to the accessor method would return that reference immediately.</p> </li> <li>&quot;parent_method&quot; <p>The name of the reciprocal method created in the referenced class named in &quot;class&quot;.</p> <p>By default, that method is named with the lowercased name of the current class with the suffix &quot;_objs&quot;. For example, if in your &quot;Ingredient&quot; class you defined a relationship with &quot;Recipe&quot; on the column &quot;recipe_id&quot;, this would create a &quot;$recipe-&gt;ingredient_objs&quot; method.</p> <p>Note that if you reference one class with multiple sets of fields, you can omit only one parent_method; otherwise the methods would be named the same thing. For instance, if you had a &quot;Friend&quot; class with two references to &quot;User&quot; objects in its &quot;user_id&quot; and &quot;friend_id&quot; columns, one of them would need a &quot;parent_method&quot;.</p> </li>
</ul> <h3>&quot;Class-&gt;has_partitions(%param)&quot;</h3>
<p>Defines that the given class is partitioned, configuring it for use with the &quot;Data::ObjectDriver::Driver::SimplePartition&quot; object driver. Required members of %param are:</p>
<ul> <li>&quot;number&quot; <p>The number of partitions in which objects of this class may be stored.</p> </li> <li>&quot;get_driver&quot; <p>A function that returns an object driver, given a partition ID and any extra parameters specified when the class's &quot;Data::ObjectDriver::Driver::SimplePartition&quot; was instantiated.</p> </li>
</ul>
<p>Note that only the parent object for use with the &quot;SimplePartition&quot; driver should use has_partitions(). See &quot;Data::ObjectDriver::Driver::SimplePartition&quot; for more about partitioning.</p> <h2>BASIC USAGE</h2> <h3>&quot;Class-&gt;lookup($id)&quot;</h3>
<p>Returns the instance of &quot;Class&quot; with the given value for its primary key. If &quot;Class&quot; has a complex primary key (more than one column), $id should be an arrayref specifying the column values in the same order as specified in the &quot;primary_key&quot; property.</p> <h3>&quot;Class-&gt;search(\%terms, [\%args])&quot;</h3>
<p>Returns all instances of &quot;Class&quot; that match the values specified in &quot;\%terms&quot;, keyed on column names. In list context, &quot;search&quot; returns the objects containing those values. In scalar context, &quot;search&quot; returns an iterator function containing the same set of objects.</p>
<p>Your search can be customized with parameters specified in &quot;\%args&quot;. Commonly recognized parameters (those implemented by the standard &quot;Data::ObjectDriver&quot; object drivers) are:</p>
<ul> <li>&quot;sort&quot; <p>A column by which to order the object results.</p> </li> <li>&quot;direction&quot; <p>If set to &quot;descend&quot;, the results (ordered by the &quot;sort&quot; column) are returned in descending order. Otherwise, results will be in ascending order.</p> </li> <li>&quot;limit&quot; <p>The number of results to return, at most. You can use this with &quot;offset&quot; to paginate your search() results.</p> </li> <li>&quot;offset&quot; <p>The number of results to skip before the first returned result. Use this with &quot;limit&quot; to paginate your search() results.</p> </li> <li>&quot;fetchonly&quot; <p>A list (arrayref) of columns that should be requested. If specified, only the specified columns of the resulting objects are guaranteed to be set to the correct values.</p> <p>Note that any caching object drivers you use may opt to ignore &quot;fetchonly&quot; instructions, or decline to cache objects queried with &quot;fetchonly&quot;.</p> </li> <li>&quot;for_update&quot; <p>If true, instructs the object driver to indicate the query is a search, but the application may want to update the data after. That is, the generated SQL &quot;SELECT&quot; query will include a &quot;FOR UPDATE&quot; clause.</p> </li>
</ul>
<p>All options are passed to the object driver, so your driver may support additional options.</p> <h3>&quot;Class-&gt;result(\%terms, [\%args])&quot;</h3>
<p>Takes the same <i>%terms</i><i></i> and <i></i><i>%args</i><i></i> arguments that <i>search</i> takes, but instead of executing the query immediately, returns a <i>Data::ObjectDriver::ResultSet</i> object representing the set of results.</p> <h3>&quot;$obj-&gt;exists()&quot;</h3>
<p>Returns true if $obj already exists in the database.</p> <h3>&quot;$obj-&gt;save()&quot;</h3>
<p>Saves $obj to the database, whether it is already there or not. That is, save() is functionally:</p>

<pre>    $obj-&gt;exists() ? $obj-&gt;update() : $obj-&gt;insert()
</pre> <h3>&quot;$obj-&gt;update()&quot;</h3>
<p>Saves changes to $obj, an object that already exists in its database.</p> <h3>&quot;$obj-&gt;insert()&quot;</h3>
<p>Adds $obj to the database in which it should exist, according to its object driver and configuration.</p> <h3>&quot;$obj-&gt;remove()&quot;</h3>
<p>Deletes $obj from its database.</p> <h3>&quot;$obj-&gt;replace()&quot;</h3>
<p>Replaces $obj in the database. Does the right thing if the driver knows how to REPLACE object, ala MySQL.</p> <h2>USAGE</h2> <h3>&quot;Class-&gt;new(%columns)&quot;</h3>
<p>Returns a new object of the given class, initializing its columns with the values in %columns.</p> <h3>&quot;$obj-&gt;init(%columns)&quot;</h3>
<p>Initializes $obji by initializing its columns with the values in %columns.</p>
<p>Override this method if you must do initial configuration to new instances of $obj's class that are not more appropriate as a &quot;post_load&quot; callback.</p> <h3>&quot;Class-&gt;properties()&quot;</h3>
<p>Returns the named object class's properties as a hashref. Note that some of the standard object class properties, such as &quot;primary_key&quot;, have more convenient accessors than reading the properties directly.</p> <h3>&quot;Class-&gt;driver()&quot;</h3>
<p>Returns the object driver for this class, invoking the class's <i>get_driver</i> function (and caching the result for future calls) if necessary.</p> <h3>&quot;Class-&gt;get_driver($get_driver_fn)&quot;</h3>
<p>Sets the function used to find the object driver for <i>Class</i> objects (that is, the &quot;get_driver&quot; property).</p>
<p>Note that once driver() has been called, the &quot;get_driver&quot; function is not used. Usually you would specify your function as the &quot;get_driver&quot; parameter to install_properties().</p> <h3>&quot;Class-&gt;is_pkless()&quot;</h3>
<p>Returns whether the given object class has a primary key defined.</p> <h3>&quot;Class-&gt;is_primary_key($column)&quot;</h3>
<p>Returns whether the given column is or is part of the primary key for &quot;Class&quot; objects.</p> <h3>&quot;$obj-&gt;primary_key()&quot;</h3>
<p>Returns the <i>values</i> of the primary key fields of $obj.</p> <h3>&quot;Class-&gt;primary_key_tuple()&quot;</h3>
<p>Returns the <i>names</i> of the primary key fields of &quot;Class&quot; objects.</p> <h3>&quot;$obj-&gt;is_same($other_obj)&quot;</h3>
<p>Do a primary key check on $obj and $&lt;other_obj&gt; and returns true only if they are identical.</p> <h3>&quot;$obj-&gt;object_is_stored()&quot;</h3>
<p>Returns true if the object has already been stored in the database. This is particularly useful in triggers where you can then determine if the object is being INSERTED or just UPDATED.</p> <h3>&quot;$obj-&gt;pk_str()&quot;</h3>
<p>returns the primary key has a printable string.</p> <h3>&quot;$obj-&gt;has_primary_key()&quot;</h3>
<p>Returns whether the given object has values for all of its primary key fields.</p> <h3>&quot;$obj-&gt;uncache_object()&quot;</h3>
<p>If you use a Cache driver, returned object will be automatically cached as a result of common retrieve operations. In some rare cases you may want the cache to be cleared explicitly, and this method provides you with a way to do it.</p> <h3>&quot;$obj-&gt;primary_key_to_terms([$id])&quot;</h3>
<p>Returns $obj's primary key as a hashref of values keyed on column names, suitable for passing as search() terms. If $id is specified, convert that primary key instead of $obj's.</p> <h3>&quot;Class-&gt;datasource()&quot;</h3>
<p>Returns the datasource for objects of class &quot;Class&quot;. That is, returns the &quot;datasource&quot; property of &quot;Class&quot;.</p> <h3>&quot;Class-&gt;columns_of_type($type)&quot;</h3>
<p>Returns the list of columns in &quot;Class&quot; objects that hold data of type $type, as an arrayref. Columns are of a certain type when they are set that way in &quot;Class&quot;'s &quot;column_defs&quot; property.</p> <h3>&quot;$obj-&gt;set_values(\%values)&quot;</h3>
<p>Sets all the columns of $obj that are members of &quot;\%values&quot; to the values specified there.</p> <h3>&quot;$obj-&gt;set_values_internal(\%values)&quot;</h3>
<p>Sets new specified values of $obj, without using any overridden mutator methods of $obj and without marking the changed columns changed.</p> <h3>&quot;$obj-&gt;clone()&quot;</h3>
<p>Returns a new object of the same class as <i>$obj</i><i></i> containing the same data, except for primary keys, which are set to &quot;undef&quot;.</p> <h3>&quot;$obj-&gt;clone_all()&quot;</h3>
<p>Returns a new object of the same class as <i>$obj</i><i></i> containing the same data, including all key fields.</p> <h3>&quot;Class-&gt;has_column($column)&quot;</h3>
<p>Returns whether a column named $column exists in objects of class &lt;Class&gt;.</p> <h3>&quot;Class-&gt;column_names()&quot;</h3>
<p>Returns the list of columns in &quot;Class&quot; objects as an arrayref.</p> <h3>&quot;$obj-&gt;column_values()&quot;</h3>
<p>Returns the columns and values in the given object as a hashref.</p> <h3>&quot;$obj-&gt;column($column, [$value])&quot;</h3>
<p>Returns the value of $obj's column $column. If $value is specified, column() sets the first.</p>
<p>Note the usual way of accessing and mutating column values is through the named accessors:</p>

<pre>    $obj-&gt;column('fred', 'barney');  # possible
    $obj-&gt;fred('barney');            # preferred
</pre> <h3>&quot;$obj-&gt;is_changed([$column])&quot;</h3>
<p>Returns whether any values in $obj have changed. If $column is given, returns specifically whether that column has changed.</p> <h3>&quot;$obj-&gt;changed_cols_and_pk()&quot;</h3>
<p>Returns the list of all columns that have changed in $obj since it was last loaded from or saved to the database, as a list.</p> <h3>&quot;$obj-&gt;changed_cols()&quot;</h3>
<p>Returns the list of changed columns in $obj as a list, except for any columns in $obj's primary key (even if they have changed).</p> <h3>&quot;Class-&gt;lookup_multi(\@ids)&quot;</h3>
<p>Returns a list (arrayref) of objects as specified by their primary keys.</p> <h3>&quot;Class-&gt;bulk_insert(\@columns, \@data)&quot;</h3>
<p>Adds the given data, an arrayref of arrayrefs containing column values in the order of column names given in &quot;\@columns&quot;, as directly to the database as &quot;Class&quot; records.</p>
<p>Note that only some database drivers (for example, &quot;Data::ObjectDriver::Driver::DBD::Pg&quot;) implement the bulk insert operation.</p> <h3>&quot;$obj-&gt;fetch_data()&quot;</h3>
<p>Returns the current values from $obj as saved in the database, as a hashref.</p> <h3>&quot;$obj-&gt;refresh()&quot;</h3>
<p>Resets the values of $obj from the database. Any unsaved modifications to $obj will be lost, and any made meanwhile will be reflected in $obj afterward.</p> <h3>&quot;$obj-&gt;column_func($column)&quot;</h3>
<p>Creates an accessor/mutator method for column $column, returning it as a coderef.</p>
<p>Override this if you need special behavior in all accessor/mutator methods.</p> <h3>&quot;$obj-&gt;deflate()&quot;</h3>
<p>Returns a minimal representation of the object, for use in caches where you might want to preserve space (like memcached). Can also be overridden by subclasses to store the optimal representation of an object in the cache. For example, if you have metadata attached to an object, you might want to store that in the cache, as well.</p> <h3>&quot;Class-&gt;inflate($deflated)&quot;</h3>
<p>Inflates the deflated representation of the object <i>$deflated</i><i></i> into a proper object in the class <i>Class</i>. That is, undoes the operation &quot;$deflated = $obj-&gt;deflate()&quot; by returning a new object equivalent to $obj.</p> <h2>TRANSACTION SUPPORT AND METHODS</h2> <h3>Introduction</h3>
<p>When dealing with the methods on this class, the transactions are global, i.e: applied to all drivers. You can still enable transactions per driver if you directly use the driver API.</p> <h3>&quot;Class-&gt;begin_work&quot;</h3>
<p>This enable transactions globally for all drivers until the next rollback or commit call on the class.</p>
<p>If begin_work is called while a transaction is still active (nested transaction) then the two transactions are merged. So inner transactions are ignored and a warning will be emitted.</p> <h3>&quot;Class-&gt;rollback&quot;</h3>
<p>This rollbacks all the transactions since the last begin work, and exits from the active transaction state.</p> <h3>&quot;Class-&gt;commit&quot;</h3>
<p>Commits the transactions, and exits from the active transaction state.</p> <h3>&quot;Class-&gt;txn_debug&quot;</h3>
<p>Just return the value of the global flag and the current working drivers in a hashref.</p> <h3>&quot;Class-&gt;txn_active&quot;</h3>
<p>Returns true if a transaction is already active.</p> <h2>DIAGNOSTICS</h2>
<ul> <li>&quot;Please specify a valid column for <i>class</i>&quot; <p>One of the class relationships you defined with has_a() was missing a &quot;column&quot; member.</p> </li> <li>&quot;Please define a valid method for <i>column</i>&quot; <p>One of the class relationships you defined with has_a() was missing its &quot;method&quot; member and a method name could not be generated, or the class for which you specified the relationship already has a method by that name. Perhaps you specified an additional accessor by the same name for that class.</p> </li> <li>&quot;keys don't match with primary keys: <i>list</i>&quot; <p>The hashref of values you passed as the ID to primary_key_to_terms() was missing or had extra members. Perhaps you used a full column_values() hash instead of only including that class's key fields.</p> </li> <li>&quot;You tried to set inexistent column <i>column name</i> to value <i>data</i> on <i>class name</i>&quot; <p>The hashref you specified to set_values() contained keys that are not defined columns for that class of object. Perhaps you invoked it on the wrong class, or did not fully filter members of the hash out before using it.</p> </li> <li>&quot;Cannot find column '<i>column</i>' for class '<i>class</i>'&quot; <p>The column you specified to column() does not exist for that class, you attempted to use an automatically generated accessor/mutator for a column that doesn't exist, or attempted to use a column accessor as a class method instead of an instance method. Perhaps you performed your call on the wrong class or variable, or misspelled a method or column name.</p> </li> <li>&quot;Must specify column&quot; <p>You invoked the column_func() method without specifying a column name. Column names are required to create the accessor/mutator function, so it knows what data member of the object to use.</p> </li> <li>&quot;number (of partitions) is required&quot; <p>You attempted to define partitioning for a class without specifying the number of partitions for that class in the &quot;number&quot; member. Perhaps your logic for determining the number of partitions resulted in &quot;undef&quot; or 0.</p> </li> <li>&quot;get_driver is required&quot; <p>You attempted to define partitioning for a class without specifying the function to find the object driver for a partition ID as the &quot;get_driver&quot; member.</p> </li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>There are no known bugs in this module.</p> <h2>SEE ALSO</h2>
<p>Data::ObjectDriver, Data::ObjectDriver::Driver::DBI, Data::ObjectDriver::Driver::SimplePartition</p> <h2>LICENSE</h2>
<p><i>Data::ObjectDriver</i> is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>Data::ObjectDriver</i> is Copyright 2005-2006 Six Apart, cpan@sixapart.com. All rights reserved.</p>
