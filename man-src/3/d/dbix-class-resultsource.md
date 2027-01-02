---
title: "DBIx::Class::ResultSource(3)"
name: "dbix-class-resultsource"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-resultsource/"
description: "DBIx::Class::ResultSource – Result source object"
---

<p>DBIx::Class::ResultSource – Result source object</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create a table based result source, in a result class.
  package MyApp::Schema::Result::Artist;
  use base qw/DBIx::Class::Core/;
  __PACKAGE__-&gt;table('artist');
  __PACKAGE__-&gt;add_columns(qw/ artistid name /);
  __PACKAGE__-&gt;set_primary_key('artistid');
  __PACKAGE__-&gt;has_many(cds =&gt; 'MyApp::Schema::Result::CD');
  1;
  # Create a query (view) based result source, in a result class
  package MyApp::Schema::Result::Year2000CDs;
  use base qw/DBIx::Class::Core/;
  __PACKAGE__-&gt;load_components('InflateColumn::DateTime');
  __PACKAGE__-&gt;table_class('DBIx::Class::ResultSource::View');
  __PACKAGE__-&gt;table('year2000cds');
  __PACKAGE__-&gt;result_source_instance-&gt;is_virtual(1);
  __PACKAGE__-&gt;result_source_instance-&gt;view_definition(
      "SELECT cdid, artist, title FROM cd WHERE year ='2000'"
      );</code></pre><h2>DESCRIPTION</h2>
<p>A ResultSource is an object that represents a source of data for querying.</p>
<p>This class is a base class for various specialised types of result sources, for example DBIx::Class::ResultSource::Table. Table is the default result source type, so one is created for you when defining a result class as described in the synopsis above.</p>
<p>More specifically, the DBIx::Class::Core base class pulls in the DBIx::Class::ResultSourceProxy::Table component, which defines the table method. When called, &quot;table&quot; creates and stores an instance of DBIx::Class::ResultSource::Table. Luckily, to use tables as result sources, you don't need to remember any of this.</p>
<p>Result sources representing select queries, or views, can also be created, see DBIx::Class::ResultSource::View for full details.</p> <h3>Finding result source objects</h3>
<p>As mentioned above, a result source instance is created and stored for you when you define a Result Class.</p>
<p>You can retrieve the result source at runtime in the following ways:</p>
<dl> 
<dt>From a Schema object:</dt> 
<dd> <pre>   $schema-&gt;source($source_name);
    </pre> </dd> 
<dt>From a Result object:</dt> 
<dd> <pre>   $result-&gt;result_source;
    </pre> </dd> 
<dt>From a ResultSet object:</dt> 
<dd> <pre>   $rs-&gt;result_source;
    </pre> </dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<pre>  $class-&gt;new();
  $class-&gt;new({attribute_name =&gt; value});
</pre>
<p>Creates a new ResultSource object. Not normally called directly by end users.</p> <h3>add_columns</h3>
<dl> 
<dt>Arguments: @columns</dt> 
 
<dt>Return Value: $result_source</dt> 

</dl>

<pre>  $source-&gt;add_columns(qw/col1 col2 col3/);
  $source-&gt;add_columns('col1' =&gt; \%col1_info, 'col2' =&gt; \%col2_info, ...);
  $source-&gt;add_columns(
    'col1' =&gt; { data_type =&gt; 'integer', is_nullable =&gt; 1, ... },
    'col2' =&gt; { data_type =&gt; 'text',    is_auto_increment =&gt; 1, ... },
  );
</pre>
<p>Adds columns to the result source. If supplied colname =&gt; hashref pairs, uses the hashref as the &quot;column_info&quot; for that column. Repeated calls of this method will add more columns, not replace them.</p>
<p>The column names given will be created as accessor methods on your Result objects. You can change the name of the accessor by supplying an &quot;accessor&quot; in the column_info hash.</p>
<p>If a column name beginning with a plus sign ('+col1') is provided, the attributes provided will be merged with any existing attributes for the column, with the new attributes taking precedence in the case that an attribute already exists. Using this without a hashref (&quot;$source-&gt;add_columns(qw/+col1 +col2/)&quot;) is legal, but useless -- it does the same thing it would do without the plus.</p>
<p>The contents of the column_info are not set in stone. The following keys are currently recognised/used by DBIx::Class:</p>
<dl> 
<dt>accessor</dt> 
<dd> <pre>   { accessor =&gt; '_name' }
   # example use, replace standard accessor with one of your own:
   sub name {
       my ($self, $value) = @_;
       die &quot;Name cannot contain digits!&quot; if($value =~ /\d/);
       $self-&gt;_name($value);
       return $self-&gt;_name();
   }
    </pre> <p>Use this to set the name of the accessor method for this column. If unset, the name of the column will be used.</p> </dd> 
<dt>data_type</dt> 
<dd> <pre>   { data_type =&gt; 'integer' }
    </pre> <p>This contains the column type. It is automatically filled if you use the SQL::Translator::Producer::DBIx::Class::File producer, or the DBIx::Class::Schema::Loader module.</p> <p>Currently there is no standard set of values for the data_type. Use whatever your database supports.</p> </dd> 
<dt>size</dt> 
<dd> <pre>   { size =&gt; 20 }
    </pre> <p>The length of your column, if it is a column type that can have a size restriction. This is currently only used to create tables from your schema, see &quot;deploy&quot; in DBIx::Class::Schema.</p>  <pre>   { size =&gt; [ 9, 6 ] }
    </pre> <p>For decimal or float values you can specify an ArrayRef in order to control precision, assuming your database's SQL::Translator::Producer supports it.</p> </dd> 
<dt>is_nullable</dt> 
<dd> <pre>   { is_nullable =&gt; 1 }
    </pre> <p>Set this to a true value for a column that is allowed to contain NULL values, default is false. This is currently only used to create tables from your schema, see &quot;deploy&quot; in DBIx::Class::Schema.</p> </dd> 
<dt>is_auto_increment</dt> 
<dd> <pre>   { is_auto_increment =&gt; 1 }
    </pre> <p>Set this to a true value for a column whose value is somehow automatically set, defaults to false. This is used to determine which columns to empty when cloning objects using &quot;copy&quot; in DBIx::Class::Row. It is also used by &quot;deploy&quot; in DBIx::Class::Schema.</p> </dd> 
<dt>is_numeric</dt> 
<dd> <pre>   { is_numeric =&gt; 1 }
    </pre> <p>Set this to a true or false value (not &quot;undef&quot;) to explicitly specify if this column contains numeric data. This controls how set_column decides whether to consider a column dirty after an update: if &quot;is_numeric&quot; is true a numeric comparison &quot;!=&quot; will take place instead of the usual &quot;eq&quot;</p> <p>If not specified the storage class will attempt to figure this out on first access to the column, based on the column &quot;data_type&quot;. The result will be cached in this attribute.</p> </dd> 
<dt>is_foreign_key</dt> 
<dd> <pre>   { is_foreign_key =&gt; 1 }
    </pre> <p>Set this to a true value for a column that contains a key from a foreign table, defaults to false. This is currently only used to create tables from your schema, see &quot;deploy&quot; in DBIx::Class::Schema.</p> </dd> 
<dt>default_value</dt> 
<dd> <pre>   { default_value =&gt; \'now()' }
    </pre> <p>Set this to the default value which will be inserted into a column by the database. Can contain either a value or a function (use a reference to a scalar e.g. &quot;\'now()'&quot; if you want a function). This is currently only used to create tables from your schema, see &quot;deploy&quot; in DBIx::Class::Schema.</p> <p>See the note on &quot;new&quot; in DBIx::Class::Row for more information about possible issues related to db-side default values.</p> </dd> 
<dt>sequence</dt> 
<dd> <pre>   { sequence =&gt; 'my_table_seq' }
    </pre> <p>Set this on a primary key column to the name of the sequence used to generate a new key value. If not specified, DBIx::Class::PK::Auto will attempt to retrieve the name of the sequence from the database automatically.</p> </dd> 
<dt>retrieve_on_insert</dt> 
<dd> <pre>  { retrieve_on_insert =&gt; 1 }
    </pre> <p>For every column where this is set to true, DBIC will retrieve the RDBMS-side value upon a new row insertion (normally only the autoincrement PK is retrieved on insert). &quot;INSERT ... RETURNING&quot; is used automatically if supported by the underlying storage, otherwise an extra SELECT statement is executed to retrieve the missing data.</p> </dd> 
<dt>auto_nextval</dt> 
<dd> <pre>   { auto_nextval =&gt; 1 }
    </pre> <p>Set this to a true value for a column whose value is retrieved automatically from a sequence or function (if supported by your Storage driver.) For a sequence, if you do not use a trigger to get the nextval, you have to set the &quot;sequence&quot; value as well.</p> <p>Also set this for MSSQL columns with the 'uniqueidentifier' data_type whose values you want to automatically generate using NEWID(), unless they are a primary key in which case this will be done anyway.</p> </dd> 
<dt>extra</dt> 
<dd>This is used by &quot;deploy&quot; in DBIx::Class::Schema and SQL::Translator to add extra non-generic data to the column. For example: &quot;extra =&gt; { unsigned =&gt; 1}&quot; is used by the MySQL producer to set an integer column to unsigned. For more details, see SQL::Translator::Producer::MySQL.</dd>
</dl> <h3>add_column</h3>
<dl> 
<dt>Arguments: $colname, \%columninfo?</dt> 
 
<dt>Return Value: 1/0 (true/false)</dt> 

</dl>

<pre>  $source-&gt;add_column('col' =&gt; \%info);
</pre>
<p>Add a single column and optional column info. Uses the same column info keys as &quot;add_columns&quot;.</p> <h3>has_column</h3>
<dl> 
<dt>Arguments: $colname</dt> 
 
<dt>Return Value: 1/0 (true/false)</dt> 

</dl>

<pre>  if ($source-&gt;has_column($colname)) { ... }
</pre>
<p>Returns true if the source has a column of this name, false otherwise.</p> <h3>column_info</h3>
<dl> 
<dt>Arguments: $colname</dt> 
 
<dt>Return Value: Hashref of info</dt> 

</dl>

<pre>  my $info = $source-&gt;column_info($col);
</pre>
<p>Returns the column metadata hashref for a column, as originally passed to &quot;add_columns&quot;. See &quot;add_columns&quot; above for information on the contents of the hashref.</p> <h3>columns</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: Ordered list of column names</dt> 

</dl>

<pre>  my @column_names = $source-&gt;columns;
</pre>
<p>Returns all column names in the order they were declared to &quot;add_columns&quot;.</p> <h3>columns_info</h3>
<dl> 
<dt>Arguments: \@colnames ?</dt> 
 
<dt>Return Value: Hashref of column name/info pairs</dt> 

</dl>

<pre>  my $columns_info = $source-&gt;columns_info;
</pre>
<p>Like &quot;column_info&quot; but returns information for the requested columns. If the optional column-list arrayref is omitted it returns info on all columns currently defined on the ResultSource via &quot;add_columns&quot;.</p> <h3>remove_columns</h3>
<dl> 
<dt>Arguments: @colnames</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>

<pre>  $source-&gt;remove_columns(qw/col1 col2 col3/);
</pre>
<p>Removes the given list of columns by name, from the result source.</p>
<p><b>Warning</b>: Removing a column that is also used in the sources primary key, or in one of the sources unique constraints, <b>will</b> result in a broken result source.</p> <h3>remove_column</h3>
<dl> 
<dt>Arguments: $colname</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>

<pre>  $source-&gt;remove_column('col');
</pre>
<p>Remove a single column by name from the result source, similar to &quot;remove_columns&quot;.</p>
<p><b>Warning</b>: Removing a column that is also used in the sources primary key, or in one of the sources unique constraints, <b>will</b> result in a broken result source.</p> <h3>set_primary_key</h3>
<dl> 
<dt>Arguments: @cols</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>
<p>Defines one or more columns as primary key for this source. Must be called after &quot;add_columns&quot;.</p>
<p>Additionally, defines a unique constraint named &quot;primary&quot;.</p>
<p>Note: you normally do want to define a primary key on your sources <b>even if the underlying database table does not have a primary key</b>. See &quot;The Significance and Importance of Primary Keys&quot; in DBIx::Class::Manual::Intro for more info.</p> <h3>primary_columns</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: Ordered list of primary column names</dt> 

</dl>
<p>Read-only accessor which returns the list of primary keys, supplied by &quot;set_primary_key&quot;.</p> <h3>sequence</h3>
<p>Manually define the correct sequence for your table, to avoid the overhead associated with looking up the sequence automatically. The supplied sequence will be applied to the &quot;column_info&quot; of each primary_key</p>
<dl> 
<dt>Arguments: $sequence_name</dt> 
 
<dt>Return Value: not defined</dt> 

</dl> <h3>add_unique_constraint</h3>
<dl> 
<dt>Arguments: $name?, \@colnames</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>
<p>Declare a unique constraint on this source. Call once for each unique constraint.</p>

<pre>  # For UNIQUE (column1, column2)
  __PACKAGE__-&gt;add_unique_constraint(
    constraint_name =&gt; [ qw/column1 column2/ ],
  );
</pre>
<p>Alternatively, you can specify only the columns:</p>

<pre>  __PACKAGE__-&gt;add_unique_constraint([ qw/column1 column2/ ]);
</pre>
<p>This will result in a unique constraint named &quot;table_column1_column2&quot;, where &quot;table&quot; is replaced with the table name.</p>
<p>Unique constraints are used, for example, when you pass the constraint name as the &quot;key&quot; attribute to &quot;find&quot; in DBIx::Class::ResultSet. Then only columns in the constraint are searched.</p>
<p>Throws an error if any of the given column names do not yet exist on the result source.</p> <h3>add_unique_constraints</h3>
<dl> 
<dt>Arguments: @constraints</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>
<p>Declare multiple unique constraints on this source.</p>

<pre>  __PACKAGE__-&gt;add_unique_constraints(
    constraint_name1 =&gt; [ qw/column1 column2/ ],
    constraint_name2 =&gt; [ qw/column2 column3/ ],
  );
</pre>
<p>Alternatively, you can specify only the columns:</p>

<pre>  __PACKAGE__-&gt;add_unique_constraints(
    [ qw/column1 column2/ ],
    [ qw/column3 column4/ ]
  );
</pre>
<p>This will result in unique constraints named &quot;table_column1_column2&quot; and &quot;table_column3_column4&quot;, where &quot;table&quot; is replaced with the table name.</p>
<p>Throws an error if any of the given column names do not yet exist on the result source.</p>
<p>See also &quot;add_unique_constraint&quot;.</p> <h3>name_unique_constraint</h3>
<dl> 
<dt>Arguments: \@colnames</dt> 
 
<dt>Return Value: Constraint name</dt> 

</dl>

<pre>  $source-&gt;table('mytable');
  $source-&gt;name_unique_constraint(['col1', 'col2']);
  # returns
  'mytable_col1_col2'
</pre>
<p>Return a name for a unique constraint containing the specified columns. The name is created by joining the table name and each column name, using an underscore character.</p>
<p>For example, a constraint on a table named &quot;cd&quot; containing the columns &quot;artist&quot; and &quot;title&quot; would result in a constraint name of &quot;cd_artist_title&quot;.</p>
<p>This is used by &quot;add_unique_constraint&quot; if you do not specify the optional constraint name.</p> <h3>unique_constraints</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: Hash of unique constraint data</dt> 

</dl>

<pre>  $source-&gt;unique_constraints();
</pre>
<p>Read-only accessor which returns a hash of unique constraints on this source.</p>
<p>The hash is keyed by constraint name, and contains an arrayref of column names as values.</p> <h3>unique_constraint_names</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: Unique constraint names</dt> 

</dl>

<pre>  $source-&gt;unique_constraint_names();
</pre>
<p>Returns the list of unique constraint names defined on this source.</p> <h3>unique_constraint_columns</h3>
<dl> 
<dt>Arguments: $constraintname</dt> 
 
<dt>Return Value: List of constraint columns</dt> 

</dl>

<pre>  $source-&gt;unique_constraint_columns('myconstraint');
</pre>
<p>Returns the list of columns that make up the specified unique constraint.</p> <h3>sqlt_deploy_callback</h3>
<dl> 
<dt>Arguments: $callback_name | \&amp;callback_code</dt> 
 
<dt>Return Value: $callback_name | \&amp;callback_code</dt> 

</dl>

<pre>  __PACKAGE__-&gt;sqlt_deploy_callback('mycallbackmethod');
   or
  __PACKAGE__-&gt;sqlt_deploy_callback(sub {
    my ($source_instance, $sqlt_table) = @_;
    ...
  } );
</pre>
<p>An accessor to set a callback to be called during deployment of the schema via &quot;create_ddl_dir&quot; in DBIx::Class::Schema or &quot;deploy&quot; in DBIx::Class::Schema.</p>
<p>The callback can be set as either a code reference or the name of a method in the current result class.</p>
<p>Defaults to &quot;default_sqlt_deploy_hook&quot;.</p>
<p>Your callback will be passed the $source object representing the ResultSource instance being deployed, and the SQL::Translator::Schema::Table object being created from it. The callback can be used to manipulate the table object or add your own customised indexes. If you need to manipulate a non-table object, use the &quot;sqlt_deploy_hook&quot; in DBIx::Class::Schema.</p>
<p>See &quot;Adding Indexes And Functions To Your SQL&quot; in DBIx::Class::Manual::Cookbook for examples.</p>
<p>This sqlt deployment callback can only be used to manipulate SQL::Translator objects as they get turned into SQL. To execute post-deploy statements which SQL::Translator does not currently handle, override &quot;deploy&quot; in DBIx::Class::Schema in your Schema class and call dbh_do.</p> <h3>default_sqlt_deploy_hook</h3>
<p>This is the default deploy hook implementation which checks if your current Result class has a &quot;sqlt_deploy_hook&quot; method, and if present invokes it <b>on the Result class directly</b>. This is to preserve the semantics of &quot;sqlt_deploy_hook&quot; which was originally designed to expect the Result class name and the $sqlt_table instance of the table being deployed.</p> <h3>result_class</h3>
<dl> 
<dt>Arguments: $classname</dt> 
 
<dt>Return Value: $classname</dt> 

</dl>

<pre> use My::Schema::ResultClass::Inflator;
 ...
 use My::Schema::Artist;
 ...
 __PACKAGE__-&gt;result_class('My::Schema::ResultClass::Inflator');
</pre>
<p>Set the default result class for this source. You can use this to create and use your own result inflator. See &quot;result_class&quot; in DBIx::Class::ResultSet for more details.</p>
<p>Please note that setting this to something like DBIx::Class::ResultClass::HashRefInflator will make every result unblessed and make life more difficult. Inflators like those are better suited to temporary usage via &quot;result_class&quot; in DBIx::Class::ResultSet.</p> <h3>resultset</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>
<p>Returns a resultset for the given source. This will initially be created on demand by calling</p>

<pre>  $self-&gt;resultset_class-&gt;new($self, $self-&gt;resultset_attributes)
</pre>
<p>but is cached from then on unless resultset_class changes.</p> <h3>resultset_class</h3>
<dl> 
<dt>Arguments: $classname</dt> 
 
<dt>Return Value: $classname</dt> 

</dl>

<pre>  package My::Schema::ResultSet::Artist;
  use base 'DBIx::Class::ResultSet';
  ...
  # In the result class
  __PACKAGE__-&gt;resultset_class('My::Schema::ResultSet::Artist');
  # Or in code
  $source-&gt;resultset_class('My::Schema::ResultSet::Artist');
</pre>
<p>Set the class of the resultset. This is useful if you want to create your own resultset methods. Create your own class derived from DBIx::Class::ResultSet, and set it here. If called with no arguments, this method returns the name of the existing resultset class, if one exists.</p> <h3>resultset_attributes</h3>
<dl> 
<dt>Arguments: \%attrs</dt> 
 
<dt>Return Value: \%attrs</dt> 

</dl>

<pre>  # In the result class
  __PACKAGE__-&gt;resultset_attributes({ order_by =&gt; [ 'id' ] });
  # Or in code
  $source-&gt;resultset_attributes({ order_by =&gt; [ 'id' ] });
</pre>
<p>Store a collection of resultset attributes, that will be set on every DBIx::Class::ResultSet produced from this result source.</p>
<p><b>CAVEAT</b>: &quot;resultset_attributes&quot; comes with its own set of issues and bugs! While &quot;resultset_attributes&quot; isn't deprecated per se, its usage is not recommended!</p>
<p>Since relationships use attributes to link tables together, the &quot;default&quot; attributes you set may cause unpredictable and undesired behavior. Furthermore, the defaults cannot be turned off, so you are stuck with them.</p>
<p>In most cases, what you should actually be using are project-specific methods:</p>

<pre>  package My::Schema::ResultSet::Artist;
  use base 'DBIx::Class::ResultSet';
  ...
  # BAD IDEA!
  #__PACKAGE__-&gt;resultset_attributes({ prefetch =&gt; 'tracks' });
  # GOOD IDEA!
  sub with_tracks { shift-&gt;search({}, { prefetch =&gt; 'tracks' }) }
  # in your code
  $schema-&gt;resultset('Artist')-&gt;with_tracks-&gt;...
</pre>
<p>This gives you the flexibility of not using it when you don't need it.</p>
<p>For more complex situations, another solution would be to use a virtual view via DBIx::Class::ResultSource::View.</p> <h3>name</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Result value: $name</dt> 

</dl>
<p>Returns the name of the result source, which will typically be the table name. This may be a scalar reference if the result source has a non-standard name.</p> <h3>source_name</h3>
<dl> 
<dt>Arguments: $source_name</dt> 
 
<dt>Result value: $source_name</dt> 

</dl>
<p>Set an alternate name for the result source when it is loaded into a schema. This is useful if you want to refer to a result source by a name other than its class name.</p>

<pre>  package ArchivedBooks;
  use base qw/DBIx::Class/;
  __PACKAGE__-&gt;table('books_archive');
  __PACKAGE__-&gt;source_name('Books');
  # from your schema...
  $schema-&gt;resultset('Books')-&gt;find(1);
</pre> <h3>from</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: FROM clause</dt> 

</dl>

<pre>  my $from_clause = $source-&gt;from();
</pre>
<p>Returns an expression of the source to be supplied to storage to specify retrieval from this source. In the case of a database, the required FROM clause contents.</p> <h3>source_info</h3>
<p>Stores a hashref of per-source metadata. No specific key names have yet been standardized, the examples below are purely hypothetical and don't actually accomplish anything on their own:</p>

<pre>  __PACKAGE__-&gt;source_info({
    &quot;_tablespace&quot; =&gt; 'fast_disk_array_3',
    &quot;_engine&quot; =&gt; 'InnoDB',
  });
</pre> <h3>schema</h3>
<dl> 
<dt>Arguments: $schema?</dt> 
 
<dt>Return Value: $schema</dt> 

</dl>

<pre>  my $schema = $source-&gt;schema();
</pre>
<p>Sets and/or returns the DBIx::Class::Schema object to which this result source instance has been attached to.</p> <h3>storage</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $storage</dt> 

</dl>

<pre>  $source-&gt;storage-&gt;debug(1);
</pre>
<p>Returns the storage handle for the current schema.</p> <h3>add_relationship</h3>
<dl> 
<dt>Arguments: $rel_name, $related_source_name, \%cond, \%attrs?</dt> 
 
<dt>Return Value: 1/true if it succeeded</dt> 

</dl>

<pre>  $source-&gt;add_relationship('rel_name', 'related_source', $cond, $attrs);
</pre>
<p>DBIx::Class::Relationship describes a series of methods which create pre-defined useful types of relationships. Look there first before using this method directly.</p>
<p>The relationship name can be arbitrary, but must be unique for each relationship attached to this result source. 'related_source' should be the name with which the related result source was registered with the current schema. For example:</p>

<pre>  $schema-&gt;source('Book')-&gt;add_relationship('reviews', 'Review', {
    'foreign.book_id' =&gt; 'self.id',
  });
</pre>
<p>The condition $cond needs to be an SQL::Abstract::Classic-style representation of the join between the tables. For example, if you're creating a relation from Author to Book,</p>

<pre>  { 'foreign.author_id' =&gt; 'self.id' }
</pre>
<p>will result in the JOIN clause</p>

<pre>  author me JOIN book foreign ON foreign.author_id = me.id
</pre>
<p>You can specify as many foreign =&gt; self mappings as necessary.</p>
<p>Valid attributes are as follows:</p>
<dl> 
<dt>join_type</dt> 
<dd>Explicitly specifies the type of join to use in the relationship. Any SQL join type is valid, e.g. &quot;LEFT&quot; or &quot;RIGHT&quot;. It will be placed in the SQL command immediately before &quot;JOIN&quot;.</dd> 
<dt>proxy</dt> 
<dd>An arrayref containing a list of accessors in the foreign class to proxy in the main class. If, for example, you do the following:  <pre>  CD-&gt;might_have(liner_notes =&gt; 'LinerNotes', undef, {
    proxy =&gt; [ qw/notes/ ],
  });
    </pre> <p>Then, assuming LinerNotes has an accessor named notes, you can do:</p>  <pre>  my $cd = CD-&gt;find(1);
  # set notes -- LinerNotes object is created if it doesn't exist
  $cd-&gt;notes('Notes go here');
    </pre> </dd> 
<dt>accessor</dt> 
<dd>Specifies the type of accessor that should be created for the relationship. Valid values are &quot;single&quot; (for when there is only a single related object), &quot;multi&quot; (when there can be many), and &quot;filter&quot; (for when there is a single related object, but you also want the relationship accessor to double as a column accessor). For &quot;multi&quot; accessors, an add_to_* method is also created, which calls &quot;create_related&quot; for the relationship.</dd>
</dl>
<p>Throws an exception if the condition is improperly supplied, or cannot be resolved.</p> <h3>relationships</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: @rel_names</dt> 

</dl>

<pre>  my @rel_names = $source-&gt;relationships();
</pre>
<p>Returns all relationship names for this source.</p> <h3>relationship_info</h3>
<dl> 
<dt>Arguments: $rel_name</dt> 
 
<dt>Return Value: \%rel_data</dt> 

</dl>
<p>Returns a hash of relationship information for the specified relationship name. The keys/values are as specified for &quot;add_relationship&quot; in DBIx::Class::Relationship::Base.</p> <h3>has_relationship</h3>
<dl> 
<dt>Arguments: $rel_name</dt> 
 
<dt>Return Value: 1/0 (true/false)</dt> 

</dl>
<p>Returns true if the source has a relationship of this name, false otherwise.</p> <h3>reverse_relationship_info</h3>
<dl> 
<dt>Arguments: $rel_name</dt> 
 
<dt>Return Value: \%rel_data</dt> 

</dl>
<p>Looks through all the relationships on the source this relationship points to, looking for one whose condition is the reverse of the condition on this relationship.</p>
<p>A common use of this is to find the name of the &quot;belongs_to&quot; relation opposing a &quot;has_many&quot; relation. For definition of these look in DBIx::Class::Relationship.</p>
<p>The returned hashref is keyed by the name of the opposing relationship, and contains its data in the same manner as &quot;relationship_info&quot;.</p> <h3>related_source</h3>
<dl> 
<dt>Arguments: $rel_name</dt> 
 
<dt>Return Value: $source</dt> 

</dl>
<p>Returns the result source object for the given relationship.</p> <h3>related_class</h3>
<dl> 
<dt>Arguments: $rel_name</dt> 
 
<dt>Return Value: $classname</dt> 

</dl>
<p>Returns the class name for objects in the given relationship.</p> <h3>handle</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $source_handle</dt> 

</dl>
<p>Obtain a new result source handle instance for this source. Used as a serializable pointer to this resultsource, as it is not easy (nor advisable) to serialize CODErefs which may very well be present in e.g. relationship definitions.</p> <h3>throw_exception</h3>
<p>See &quot;throw_exception&quot; in DBIx::Class::Schema.</p> <h3>column_info_from_storage</h3>
<dl> 
<dt>Arguments: 1/0 (default: 0)</dt> 
 
<dt>Return Value: 1/0</dt> 

</dl>

<pre>  __PACKAGE__-&gt;column_info_from_storage(1);
</pre>
<p>Enables the on-demand automatic loading of the above column metadata from storage as necessary. This is *deprecated*, and should not be used. It will be removed before 1.0.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
