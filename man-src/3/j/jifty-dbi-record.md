---
title: "Jifty::DBI::Record(3)"
name: "jifty-dbi-record"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-record/"
description: "Jifty::DBI::Record – Superclass for records loaded by Jifty::DBI::Collection"
---

<p>Jifty::DBI::Record – Superclass for records loaded by Jifty::DBI::Collection</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyRecord;
  use base qw/Jifty::DBI::Record/;</code></pre><h2>DESCRIPTION</h2>
<p>Jifty::DBI::Record encapsulates records and tables as part of the Jifty::DBI object-relational mapper.</p> <h2>METHODS</h2> <h3>new ARGS</h3>
<p>Instantiate a new, empty record object.</p>
<p>ARGS is a hash used to pass parameters to the &quot;_init()&quot; function.</p>
<p>Unless it is overloaded, the <b>_init()</b> function expects one key of 'handle' with a value containing a reference to a Jifty::DBI::Handle object.</p> <h3>id</h3>
<p>Returns this row's primary key.</p> <h3>primary_keys</h3>
<p>Return a hash of the values of our primary keys for this function.</p> <h3>_accessible COLUMN ATTRIBUTE</h3>
<p>Private method.</p>
<p>DEPRECATED</p>
<p>Returns undef unless &quot;COLUMN&quot; has a true value for &quot;ATTRIBUTE&quot;.</p>
<p>Otherwise returns &quot;COLUMN&quot;'s value for that attribute.</p> <h3>_primary_keys</h3>
<p>Return our primary keys. (Subclasses should override this, but our default is that we have one primary key, named 'id'.)</p> <h3>_init_columns</h3>
<p>Sets up the primary key columns.</p> <h3>_init_methods_for_columns</h3>
<p>This is an internal method responsible for calling &quot;_init_methods_for_column&quot; for each column that has been configured.</p> <h3>schema_version</h3>
<p>If present, this method must return a string in '1.2.3' format to be used to determine which columns are currently active in the schema. That is, this value is used to determine which columns are defined, based upon comparison to values set in &quot;till&quot; and &quot;since&quot;.</p>
<p>If no implementation is present, the &quot;latest&quot; schema version is assumed, meaning that any column defining a &quot;till&quot; is not active and all others are.</p> <h3>_init_methods_for_column COLUMN</h3>
<p>This method is used internally to update the symbol table for the record class to include an accessor and mutator for each column based upon the column's name.</p>
<p>In addition, if your record class defines the method &quot;schema_version&quot;, it will automatically generate methods according to whether the column currently exists for the current application schema version returned by that method. The &quot;schema_version&quot; method must return a value in the same form used by &quot;since&quot; and &quot;till&quot;.</p>
<p>If the column doesn't currently exist, it will create the methods, but they will die with an error message stating that the column does not exist for the current version of the application. If it does exist, a normal accessor and mutator will be created.</p>
<p>See also &quot;active&quot; in Jifty::DBI::Column, &quot;since&quot; in Jifty::DBI::Schema, &quot;till&quot; in Jifty::DBI::Schema for more information.</p> <h3>null_reference</h3>
<p>By default, Jifty::DBI::Record will return &quot;undef&quot; for non-existent foreign references which don't exist. That is, if each Employee &quot;refers_to&quot; a Department, but isn't required to, &quot;&lt;$model-&quot;department&gt;&gt; will return &quot;undef&quot; for employees not in a department.</p>
<p>Overriding this method to return 0 will cause it to return a record with no id. That is, &quot;&lt;$model-&quot;department&gt;&gt; will return a Department object, but &quot;&lt;$model-&quot;department-&gt;id&gt;&gt; will be &quot;undef&quot;.</p> <h3>_to_record COLUMN VALUE</h3>
<p>This <b>PRIVATE</b> method takes a column name and a value for that column.</p>
<p>It returns &quot;undef&quot; unless &quot;COLUMN&quot; is a valid column for this record that refers to another record class.</p>
<p>If it is valid, this method returns a new record object with an id of &quot;VALUE&quot;.</p> <h3>prefetched NAME</h3>
<p>Returns the prefetched value for column of property &quot;NAME&quot;, if it exists.</p> <h3>add_column</h3> <h3>column</h3>
<pre>    my $column = $self-&gt;column($column_name);
</pre>
<p>Returns the Jifty::DBI::Column object of the specified column name.</p> <h3>columns</h3>
<pre>    my @columns = $record-&gt;columns;
</pre>
<p>Returns a sorted list of a $record's @columns.</p> <h3>all_columns</h3>
<pre>  my @all_columns = $record-&gt;all_columns;
</pre>
<p>Returns all the columns for the table, even those that are inactive.</p> <h3>readable_attributes</h3>
<p>Returns the list of this table's readable columns. They are first sorted so that primary keys come first, and then they are sorted in alphabetical order.</p> <h3>serialize_metadata</h3>
<p>Returns a hash which describes how this class is stored in the database. Right now, the keys are &quot;class&quot;, &quot;table&quot;, and &quot;columns&quot;. &quot;class&quot; and &quot;table&quot; return simple scalars, but &quot;columns&quot; returns a hash of &quot;name =&amp;gt; value&quot; pairs for all the columns in this model. See &quot;Jifty::DBI::Column/serialize_metadata&quot; for the format of that hash.</p> <h3>writable_attributes</h3>
<p>Returns a list of this table's writable columns</p> <h3>record values</h3>
<p>As you've probably already noticed, &quot;Jifty::DBI::Record&quot; automatically creates methods for your standard get/set accessors. It also provides you with some hooks to massage the values being loaded or stored.</p>
<p>When you fetch a record value by calling &quot;$my_record-&gt;some_field&quot;, &quot;Jifty::DBI::Record&quot; provides the following hook</p>
<dl> 
<dt>after_<i>column_name</i></dt> 
<dd>This hook is called with a reference to the value returned by Jifty::DBI. Its return value is discarded.</dd>
</dl>
<p>When you set a value, &quot;Jifty::DBI&quot; provides the following hooks</p>
<dl> 
<dt>before_set_<i>column_name</i> PARAMHASH</dt> 
<dd>&quot;Jifty::DBI::Record&quot; passes this function a reference to a paramhash composed of:</dd>
</dl> <dl> 
<dt>column</dt> 
<dd>The name of the column we're updating.</dd> 
<dt>value</dt> 
<dd>The new value for <i>column</i>.</dd> 
<dt>is_sql_function</dt> 
<dd>A boolean that, if true, indicates that <i>value</i> is an SQL function, not just a value.</dd>
</dl> <p>If before_set_<i>column_name</i> returns false, the new value isn't set.</p> <dl> 
<dt>before_set PARAMHASH</dt> 
<dd>This is identical to the &quot;before_set_<i>column_name</i>&quot;, but is called for every column set.</dd> 
<dt>after_set_<i>column_name</i> PARAMHASH</dt> 
<dd>This hook will be called after a value is successfully set in the database. It will be called with a reference to a paramhash that contains &quot;column&quot;, &quot;value&quot;, and &quot;old_value&quot; keys. If &quot;value&quot; was a SQL function, it will now contain the actual value that was set. If &quot;column&quot; has filters on it, &quot;value&quot; will be the result of going through an encode and decode cycle. <p>This hook's return value is ignored.</p> </dd> 
<dt>after_set PARAMHASH</dt> 
<dd>This is identical to the &quot;after_set_<i>column_name</i>&quot;, but is called for every column set.</dd> 
<dt>validate_<i>column_name</i> VALUE</dt> 
<dd>This hook is called just before updating the database. It expects the actual new value you're trying to set <i>column_name</i> to. It returns two values. The first is a boolean with truth indicating success. The second is an optional message. Note that validate_<i>column_name</i> may be called outside the context of a <i>set</i> operation to validate a potential value. (The Jifty application framework uses this as part of its AJAX validation system.)</dd>
</dl> <h3>_value</h3>
<p>_value takes a single column name and returns that column's value for this row. Subclasses can override _value to insert custom access control.</p> <h3>__raw_value</h3>
<p>Takes a column name and returns that column's raw value. Subclasses should never override __raw_value.</p> <h3>resolve_column</h3>
<p>given a column name, resolve it, even if it's actually an alias return the column object.</p> <h3>__value</h3>
<p>Takes a column name and returns that column's value. Subclasses should never override __value.</p> <h3>as_hash</h3>
<p>Returns a version of this record's readable columns rendered as a hash of key =&gt; value pairs</p> <h3>_set</h3>
<p>_set takes a single column name and a single unquoted value. It updates both the in-memory value of this column and the in-database copy. Subclasses can override _set to insert custom access control.</p> <h3>load</h3>
<p>&quot;load&quot; can be called as a class or object method.</p>
<p>Takes a single argument, $id. Calls load_by_cols to retrieve the row whose primary key is $id.</p> <h3>load_by_cols</h3>
<p>&quot;load_by_cols&quot; can be called as a class or object method.</p>
<p>Takes a hash of columns and values. Loads the first record that matches all keys.</p>
<p>The hash's keys are the columns to look at.</p>
<p>The hash's values are either: scalar values to look for OR hash references which contain 'operator', 'value', 'case_sensitive' or 'function'</p>
<p>To load something case sensitively on a case insensitive database, you can do:</p>

<pre>  $record-&gt;load_by_cols( column =&gt; { operator =&gt; '=',
                                     value =&gt; 'Foo',
                                     case_sensitive =&gt; 1 } );
</pre> <h3>load_by_primary_keys</h3>
<p>Loads records with a given set of primary keys.</p> <h3>load_from_hash</h3>
<p>Takes a hashref, such as created by Jifty::DBI and populates this record's loaded values hash.</p> <h3>_load_from_sql QUERYSTRING @BIND_VALUES</h3>
<p>Load a record as the result of an SQL statement</p> <h3>create PARAMHASH</h3>
<p>&quot;create&quot; can be called as either a class or object method</p>
<p>This method creates a new record with the values specified in the PARAMHASH.</p>
<p>This method calls two hooks in your subclass:</p>
<dl> 
<dt>before_create</dt> 
<dd>When adding the &quot;before_create&quot; trigger, you can determine whether the trigger may cause an abort or not by passing the &quot;abortable&quot; parameter to the &quot;add_trigger&quot; method. If this is not set, then the return value is ignored regardless.  <pre>  sub before_create {
      my $self = shift;
      my $args = shift;
      # Do any checks and changes on $args here.
      $args-&gt;{first_name} = ucfirst $args-&gt;{first_name};
      return;      # false return vallue will abort the create
      return 1;    # true return value will allow create to continue
  }
    </pre> <p>This method is called before trying to create our row in the database. It's handed a reference to your paramhash. (That means it can modify your parameters on the fly). &quot;before_create&quot; returns a true or false value. If it returns &quot;undef&quot; and the trigger has been added as &quot;abortable&quot;, the create is aborted.</p> </dd> 
<dt>after_create</dt> 
<dd>When adding the &quot;after_create&quot; trigger, you can determine whether the trigger may cause an abort or not by passing the &quot;abortable&quot; parameter to the &quot;add_trigger&quot; method. If this is not set, then the return value is ignored regardless.  <pre>  sub after_create {
      my $self                    = shift;
      my $insert_return_value_ref = shift;
      return unless $$insert_return_value_ref;    # bail if insert failed
      $self-&gt;load($$insert_return_value_ref);     # load ourselves from db
      # Do whatever needs to be done here
      return;   # aborts the create, possibly preventing a load
      return 1; # continue normally
  }
    </pre> <p>This method is called after attempting to insert the record into the database. It gets handed a reference to the return value of the insert. That will either be a true value or a Class::ReturnValue.</p> <p>Aborting the trigger merely causes &quot;create&quot; to return a false (undefined) value even thought he create may have succeeded. This prevents the loading of the record that would normally be returned.</p> </dd>
</dl> <h3>delete</h3>
<p>Delete this record from the database. On failure return a Class::ReturnValue with the error. On success, return 1;</p>
<p>This method has two hooks:</p>
<dl> 
<dt>before_delete</dt> 
<dd>This method is called before the record deletion, if it exists. On failure it returns a Class::ReturnValue with the error. On success it returns 1. <p>If this method returns an error, it causes the delete to abort and return the return value from this hook.</p> </dd> 
<dt>after_delete</dt> 
<dd>This method is called after deletion, with a reference to the return value from the delete operation.</dd>
</dl> <h3>table</h3>
<p>This method returns this class's default table name. It uses Lingua::EN::Inflect to pluralize the class's name as we believe that class names for records should be in the singular and table names should be plural.</p>
<p>If your class name is &quot;My::App::Rhino&quot;, your table name will default to &quot;rhinos&quot;. If your class name is &quot;My::App::RhinoOctopus&quot;, your default table name will be &quot;rhino_octopuses&quot;. Not perfect, but arguably correct.</p> <h3>collection_class</h3>
<p>Returns the collection class which this record belongs to; override this to subclass. If you haven't specified a collection class, this returns a best guess at the name of the collection class for this collection.</p>
<p>It uses a simple heuristic to determine the collection class name -- It appends &quot;Collection&quot; to its own name. If you want to name your records and collections differently, go right ahead, but don't say we didn't warn you.</p> <h3>_guess_table_name</h3>
<p>Guesses a table name based on the class's last part.</p> <h3>_handle</h3>
<p>Returns or sets the current Jifty::DBI::Handle object</p> <h3>PRIVATE refers_to</h3>
<p>used for the declarative syntax</p> <h3>is_distinct COLUMN_NAME, VALUE</h3>
<p>Checks to see if there is already a record in the database where COLUMN_NAME equals VALUE. If no such record exists then the COLUMN_NAME and VALUE pair is considered distinct and it returns 1. If a value is already present the test is considered to have failed and it returns a Class::ReturnValue with the error.</p> <h3>run_canonicalization_for_column column =&gt; 'COLUMN', value =&gt; 'VALUE'</h3>
<p>Runs all canonicalizers for the specified column.</p> <h3>has_canonicalizer_for_column COLUMN</h3>
<p>Returns true if COLUMN has a canonicalizer, otherwise returns undef.</p> <h3>run_validation_for_column column =&gt; 'COLUMN', value =&gt; 'VALUE' [extra =&gt; \@ARGS]</h3>
<p>Runs all validators for the specified column.</p> <h3>has_validator_for_column COLUMN</h3>
<p>Returns true if COLUMN has a validator, otherwise returns undef.</p> <h3>unload_value COLUMN</h3>
<p>Purges the cached value of COLUMN from the object, forcing it to be fetched from the database next time it is queried.</p> <h2>AUTHOR</h2>
<p>Jesse Vincent &lt;jesse@bestpractical.com&gt;, Alex Vandiver &lt;alexmv@bestpractical.com&gt;, David Glasser &lt;glasser@bestpractical.com&gt;, Ruslan Zakirov &lt;ruslan.zakirov@gmail.com&gt;</p>
<p>Based on DBIx::SearchBuilder::Record, whose credits read:</p>

<pre> Jesse Vincent, &lt;jesse@fsck.com&gt; 
 Enhancements by Ivan Kohler, &lt;ivan-rt@420.am&gt;
 Docs by Matt Knopp &lt;mhat@netlag.com&gt;
</pre> <h2>SEE ALSO</h2>
<p>Jifty::DBI, Jifty::DBI::Handle, Jifty::DBI::Collection.</p>
