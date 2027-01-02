---
title: "Rose::DB::Object::Helpers(3)"
name: "rose-db-object-helpers"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-helpers/"
description: "Rose::DB::Object::Helpers – A mix-in class containing convenience methods for Rose::DB::Object."
---

<p>Rose::DB::Object::Helpers – A mix-in class containing convenience methods for Rose::DB::Object.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyDBObject;
  use Rose::DB::Object;
  our @ISA = qw(Rose::DB::Object);
  use Rose::DB::Object::Helpers 'clone', 
    { load_or_insert =&gt; 'find_or_create' };
  ...
  $obj = MyDBObject-&gt;new(id =&gt; 123);
  $obj-&gt;find_or_create();
  $obj2 = $obj-&gt;clone;</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::Helpers provides convenience methods from use with Rose::DB::Object-derived classes. These methods do not exist in Rose::DB::Object in order to keep the method namespace clean. (Each method added to Rose::DB::Object is another potential naming conflict with a column accessor.)</p>
<p>This class inherits from Rose::Object::MixIn. See the Rose::Object::MixIn documentation for a full explanation of how to import methods from this class. The helper methods themselves are described below.</p> <h2>FUNCTIONS VS. METHODS</h2>
<p>Due to the &quot;wonders&quot; of Perl 5's object system, any helper method described here can also be used as a Rose::DB::Object::Util-style utility <i>function</i> that takes a Rose::DB::Object-derived object as its first argument. Example:</p>

<pre>  # Import two helpers
  use Rose::DB::Object::Helpers qw(clone_and_reset traverse_depth_first);
  $o = My::DB::Object-&gt;new(...);
  clone_and_reset($o); # Imported helper &quot;method&quot; called as function
  # Imported helper &quot;method&quot; with arguments called as function
  traverse_depth_first($o, handlers =&gt; { ... }, max_depth =&gt; 2);
</pre>
<p>Why, then, the distinction between Rose::DB::Object::Helpers methods and Rose::DB::Object::Util functions? It's simply a matter of context. The functions in Rose::DB::Object::Util are most useful in the context of the internals (e.g., writing your own column method-maker) whereas Rose::DB::Object::Helpers methods are most often added to a common Rose::DB::Object-derived base class and then called as object methods by all classes that inherit from it.</p>
<p>The point is, these are just conventions. Use any of these subroutines as functions or as methods as you see fit. Just don't forget to pass a Rose::DB::Object-derived object as the first argument when calling as a function.</p> <h2>OBJECT METHODS</h2> <h3>as_json [PARAMS]</h3>
<p>Returns a JSON-formatted string created from the object tree as created by the as_tree method. PARAMS are the same as for the as_tree method, except that the &quot;deflate&quot; parameter is ignored (it is always set to true).</p>
<p>You must have the JSON module version 2.12 or later installed in order to use this helper method. If you have the JSON::XS module version 2.2222 or later installed, this method will work a lot faster.</p> <h3>as_tree [PARAMS]</h3>
<p>Returns a reference to a hash of name/value pairs representing the column values of this object as well as any nested sub-objects. The PARAMS name/value pairs dictate the details of the sub-object traversal. Valid parameters are:</p>
<dl> 
<dt><b>allow_loops BOOL</b></dt> 
<dd>If true, allow loops during the traversal (e.g., A -&gt; B -&gt; C -&gt; A). The default value is false.</dd> 
<dt><b>deflate BOOL</b></dt> 
<dd>If true, the values in the tree will be simple scalars suitable for storage in the database (e.g., a date string like &quot;2005-12-31&quot; instead of a DateTime object). The default is true.</dd> 
<dt><b>exclude CODEREF</b></dt> 
<dd>A reference to a subroutine that is called on each Rose::DB::Object-derived object encountered during the traversal. It is passed the object, the parent object (undef, if none), and the Rose::DB::Object::Metadata::Relationship-derived object (undef, if none) that led to this object. If the subroutine returns true, then this object is not processed. Example:  <pre>    exclude =&gt; sub
    {
      my($object, $parent, $rel_meta) = @_;
      ...
      return 1  if($should_exclude);
      return 0;
    },
    </pre> </dd> 
<dt><b>force_load BOOL</b></dt> 
<dd>If true, related sub-objects will be loaded from the database. If false, then only the sub-objects that have already been loaded from the database will be traversed. The default is false.</dd> 
<dt><b>max_depth DEPTH</b></dt> 
<dd>Do not descend past DEPTH levels. Depth is an integer starting from 0 for the object that the as_tree method was called on and increasing with each level of related objects. The default value is 100.</dd> 
<dt><b>persistent_columns_only BOOL</b></dt> 
<dd>If true, non-persistent columns will not be included in the tree. The default is false.</dd> 
<dt><b>prune CODEREF</b></dt> 
<dd>A reference to a subroutine that is called on each Rose::DB::Object::Metadata::Relationship-derived object encountered during traversal. It is passed the relationship object, the parent object, and the depth. If the subroutine returns true, then the entire sub-tree below this relationship will not be traversed. Example:  <pre>    prune =&gt; sub
    {
      my($rel_meta, $object, $depth) = @_;
      ...
      return 1  if($should_prune);
      return 0;
    },
    </pre> </dd>
</dl>
<p><b>Caveats</b>: Currently, you cannot have a relationship and a column with the same name in the same class. This should not happen without explicit action on the part of the class creator, but it is technically possible. The result of serializing such an object using as_tree is undefined. This limitation may be removed in the future.</p>
<p>The exact format of the &quot;tree&quot; data structure returned by this method is not public and may change in the future (e.g., to overcome the limitation described above).</p> <h3>as_yaml [PARAMS]</h3>
<p>Returns a YAML-formatted string created from the object tree as created by the as_tree method. PARAMS are the same as for the as_tree method, except that the &quot;deflate&quot; parameter is ignored (it is always set to true).</p>
<p>You must have the YAML::Syck module installed in order to use this helper method.</p> <h3>clone</h3>
<p>Returns a new object initialized with the column values of the existing object. For example, imagine a &quot;Person&quot; class with three columns, &quot;id&quot;, &quot;name&quot;, and &quot;age&quot;.</p>

<pre>    $a = Person-&gt;new(id =&gt; 123, name =&gt; 'John', age =&gt; 30);
</pre>
<p>This use of the clone() method:</p>

<pre>    $b = $a-&gt;clone;
</pre>
<p>is equivalent to this:</p>

<pre>    $b = Person-&gt;new(id =&gt; $a-&gt;id, name =&gt; $a-&gt;name, age =&gt; $a-&gt;age);
</pre> <h3>clone_and_reset</h3>
<p>This is the same as the clone method described above, except that it also sets all of the primary and unique key columns to undef. If the cloned object has a db attribute, then it is copied to the clone object as well.</p>
<p>For example, imagine a &quot;Person&quot; class with three columns, &quot;id&quot;, &quot;name&quot;, and &quot;age&quot;, where &quot;id&quot; is the primary key and &quot;name&quot; is a unique key.</p>

<pre>    $a = Person-&gt;new(id =&gt; 123, name =&gt; 'John', age =&gt; 30, db =&gt; $db);
</pre>
<p>This use of the clone_and_reset() method:</p>

<pre>    $b = $a-&gt;clone_and_reset;
</pre>
<p>is equivalent to this:</p>

<pre>    $b = Person-&gt;new(id =&gt; $a-&gt;id, name =&gt; $a-&gt;name, age =&gt; $a-&gt;age);
    $b-&gt;id(undef);   # reset primary key
    $b-&gt;name(undef); # reset unique key
    $b-&gt;db($a-&gt;db);  # copy db
</pre> <h3>column_values_as_json</h3>
<p>Returns a string containing a JSON representation of the object's column values. You must have the JSON module version 2.12 or later installed in order to use this helper method. If you have the JSON::XS module version 2.2222 or later installed, this method will work a lot faster.</p> <h3>column_values_as_yaml</h3>
<p>Returns a string containing a YAML representation of the object's column values. You must have the YAML::Syck module installed in order to use this helper method.</p> <h3>column_accessor_value_pairs</h3>
<p>Returns a hash (in list context) or reference to a hash (in scalar context) of column accessor method names and column values. The keys of the hash are the accessor method names for the columns. The values are retrieved by calling the accessor method for each column.</p> <h3>column_mutator_value_pairs</h3>
<p>Returns a hash (in list context) or reference to a hash (in scalar context) of column mutator method names and column values. The keys of the hash are the mutator method names for the columns. The values are retrieved by calling the accessor method for each column.</p> <h3>column_value_pairs</h3>
<p>Returns a hash (in list context) or reference to a hash (in scalar context) of column name and value pairs. The keys of the hash are the names of the columns. The values are retrieved by calling the accessor method for each column.</p> <h3>dirty_columns [ NAMES | COLUMNS ]</h3>
<p>Given a list of column names or Rose::DB::Object::Metadata::Column-derived objects, mark each column in the invoking object as modifed.</p>
<p>If passed no arguments, returns a list of all modified columns in list context or the number of modified columns in scalar context.</p> <h3>forget_related [ NAME | PARAMS ]</h3>
<p>Given a foreign key or relationship name, forget any previously loaded objects related by the specified foreign key or relationship. Normally, any objects loaded by the default accessor methods for relationships and foreign keys are fetched from the database only the first time they are asked for, and simply returned thereafter. Asking them to be &quot;forgotten&quot; causes them to be fetched anew from the database the next time they are asked for.</p>
<p>If the related object name is passed as a plain string NAME, then a foreign key with that name is looked up. If no such foreign key exists, then a relationship with that name is looked up. If no such relationship or foreign key exists, a fatal error will occur. Example:</p>

<pre>    $foo-&gt;forget_related('bar');
</pre>
<p>It's generally not a good idea to add a foreign key and a relationship with the same name, but it is technically possible. To specify the domain of the name, pass the name as the value of a &quot;foreign_key&quot; or &quot;relationship&quot; parameter. Example:</p>

<pre>    $foo-&gt;forget_related(foreign_key =&gt; 'bar');
    $foo-&gt;forget_related(relationship =&gt; 'bar');
</pre> <h3>has_loaded_related [ NAME | PARAMS ]</h3>
<p>Given a foreign key or relationship name, return true if one or more related objects have been loaded into the current object, false otherwise.</p>
<p>If the name is passed as a plain string NAME, then a foreign key with that name is looked up. If no such foreign key exists, then a relationship with that name is looked up. If no such relationship or foreign key exists, a fatal error will occur. Example:</p>

<pre>    $foo-&gt;has_loaded_related('bar');
</pre>
<p>It's generally not a good idea to add a foreign key and a relationship with the same name, but it is technically possible. To specify the domain of the name, pass the name as the value of a &quot;foreign_key&quot; or &quot;relationship&quot; parameter. Example:</p>

<pre>    $foo-&gt;has_loaded_related(foreign_key =&gt; 'bar');
    $foo-&gt;has_loaded_related(relationship =&gt; 'bar');
</pre> <h3>init_with_column_value_pairs [ HASH | HASHREF ]</h3>
<p>Initialize an object with a hash or reference to a hash of column/value pairs. This differs from the inherited init method in that it accepts column names rather than method names. A column name may not be the same as its mutator method name if the column is aliased, for example.</p>

<pre>    $p = Person-&gt;new; # assume &quot;type&quot; column is aliased to &quot;person_type&quot;
    # init() takes method/value pairs
    $p-&gt;init(person_type =&gt; 'cool', age =&gt; 30);
    # Helper takes a hashref of column/value pairs
    $p-&gt;init_with_column_value_pairs({ type =&gt; 'cool', age =&gt; 30 });
    # ...or a hash of column/value pairs
    $p-&gt;init_with_column_value_pairs(type =&gt; 'cool', age =&gt; 30);
</pre> <h3>init_with_json JSON</h3>
<p>Initialize the object with a JSON-formatted string. The JSON string must be in the format returned by the as_json (or column_values_as_json) method. Example:</p>

<pre>    $p1 = Person-&gt;new(name =&gt; 'John', age =&gt; 30);
    $json = $p1-&gt;as_json;
    $p2 = Person-&gt;new;
    $p2-&gt;init_with_json($json);
    print $p2-&gt;name; # John
    print $p2-&gt;age;  # 30
</pre> <h3>init_with_deflated_tree TREE</h3>
<p>This is the same as the init_with_tree method, except that it expects all the values to be simple scalars suitable for storage in the database (e.g., a date string like &quot;2005-12-31&quot; instead of a DateTime object). In other words, the TREE should be in the format generated by the as_tree method called with the &quot;deflate&quot; parameter set to true. Initializing objects in this way is slightly more efficient.</p> <h3>init_with_tree TREE</h3>
<p>Initialize the object with a Perl data structure in the format returned from the as_tree method. Example:</p>

<pre>    $p1 = Person-&gt;new(name =&gt; 'John', age =&gt; 30);
    $tree = $p1-&gt;as_tree;
    $p2 = Person-&gt;new;
    $p2-&gt;init_with_tree($tree);
    print $p2-&gt;name; # John
    print $p2-&gt;age;  # 30
</pre> <h3>init_with_yaml YAML</h3>
<p>Initialize the object with a YAML-formatted string. The YAML string must be in the format returned by the as_yaml (or column_values_as_yaml) method. Example:</p>

<pre>    $p1 = Person-&gt;new(name =&gt; 'John', age =&gt; 30);
    $yaml = $p1-&gt;as_yaml;
    $p2 = Person-&gt;new;
    $p2-&gt;init_with_yaml($yaml);
    print $p2-&gt;name; # John
    print $p2-&gt;age;  # 30
</pre> <h3>insert_or_update [PARAMS]</h3>
<p>If the object already exists in the database, then update it. Otherwise, insert it. Any PARAMS are passed on to the call to save (which is supplied with the appropriate &quot;insert&quot; or &quot;update&quot; boolean parameter).</p>
<p>This method differs from the standard save method in that save decides to insert or update based solely on whether or not the object was previously loaded. This method will take the extra step of actually attempting to load the object to see whether or not it's in the database.</p>
<p>The return value of the save method is returned.</p> <h3>insert_or_update_on_duplicate_key [PARAMS]</h3>
<p>Update or insert a row with a single SQL statement, depending on whether or not a row with the same primary or unique key already exists. Any PARAMS are passed on to the call to save (which is supplied with the appropriate &quot;insert&quot; or &quot;update&quot; boolean parameter).</p>
<p>If the current database does not support the &quot;ON DUPLICATE KEY UPDATE&quot; SQL extension, then this method simply calls the insert_or_update method, passing all PARAMS.</p>
<p>Currently, the only database that supports &quot;ON DUPLICATE KEY UPDATE&quot; is MySQL, and only in version 4.1.0 or later. You can read more about the feature here:</p>
<p>&lt;http://dev.mysql.com/doc/refman/5.1/en/insert-on-duplicate.html&gt;</p>
<p>Here's a quick example of the SQL syntax:</p>

<pre>    INSERT INTO table (a, b, c) VALUES (1, 2, 3) 
      ON DUPLICATE KEY UPDATE a = 1, b = 2, c = 3;
</pre>
<p>Note that there are two sets of columns and values in the statement. This presents a choice: which columns to put in the &quot;INSERT&quot; part, and which to put in the &quot;UPDATE&quot; part.</p>
<p>When using this method, if the object was previously loaded from the database, then values for all columns are put in both the &quot;INSERT&quot; and &quot;UPDATE&quot; portions of the statement.</p>
<p>Otherwise, all columns are included in both clauses <i>except</i> those belonging to primary keys or unique keys which have only undefined values. This is important because it allows objects to be updated based on a single primary or unique key, even if other possible keys exist, but do not have values set. For example, consider this table with the following data:</p>

<pre>    CREATE TABLE parts
    (
      id      INT PRIMARY KEY,
      code    CHAR(3) NOT NULL,
      status  CHAR(1),
      UNIQUE(code)
    );
    INSERT INTO parts (id, code, status) VALUES (1, 'abc', 'x');
</pre>
<p>This code will update part id 1, setting its &quot;status&quot; column to &quot;y&quot;.</p>

<pre>    $p = Part-&gt;new(code =&gt; 'abc', status =&gt; 'y');
    $p-&gt;insert_or_update_on_duplicate_key;
</pre>
<p>The resulting SQL:</p>

<pre>    INSERT INTO parts (code, status) VALUES ('abc', 'y') 
      ON DUPLICATE KEY UPDATE code = 'abc', status = 'y';
</pre>
<p>Note that the &quot;id&quot; column is omitted because it has an undefined value. The SQL statement will detect the duplicate value for the unique key &quot;code&quot; and then run the &quot;UPDATE&quot; portion of the query, setting &quot;status&quot; to &quot;y&quot;.</p>
<p>This method returns true if the row was inserted or updated successfully, false otherwise. The true value returned on success will be the object itself. If the object overloads its boolean value such that it is not true, then a true value will be returned instead of the object itself.</p>
<p>Yes, this method name is very long. Remember that you can rename methods on import. It is expected that most people will want to rename this method to &quot;insert_or_update&quot;, using it in place of the normal insert_or_update helper method:</p>

<pre>    package My::DB::Object;
    ...
    use Rose::DB::Object::Helpers 
      { insert_or_update_on_duplicate_key =&gt; 'insert_or_update' };
</pre> <h3>load_or_insert [PARAMS]</h3>
<p>Try to load the object, passing PARAMS to the call to the <b>load()</b> method. The parameter &quot;speculative =&gt; 1&quot; is automatically added to PARAMS. If no such object is found, then the object is inserted.</p>
<p>Example:</p>

<pre>    # Get object id 123 if it exists, otherwise create it now.
    $obj = MyDBObject-&gt;new(id =&gt; 123)-&gt;load_or_insert;
</pre> <h3>load_or_save [PARAMS]</h3>
<p>Try to load the object, passing PARAMS to the call to the <b>load()</b> method. The parameter &quot;speculative =&gt; 1&quot; is automatically added to PARAMS. If no such object is found, then the object is saved.</p>
<p>This methods differs from load_or_insert in that the save method will also save sub-objects. See the documentation for Rose::DB::Object's save method for more information.</p>
<p>Example:</p>

<pre>    @perms = (Permission-&gt;new(...), Permission-&gt;new(...));
    # Get person id 123 if it exists, otherwise create it now
    # along with permission sub-objects.
    $person = Person-&gt;new(id =&gt; 123, perms =&gt; \@perms)-&gt;load_or_save;
</pre> <h3>load_speculative [PARAMS]</h3>
<p>Try to load the object, passing PARAMS to the call to the <b>load()</b> method along with the &quot;speculative =&gt; 1&quot; parameter. See the documentation for Rose::DB::Object's load method for more information.</p>
<p>Example:</p>

<pre>    $obj = MyDBObject-&gt;new(id =&gt; 123);
    if($obj-&gt;load_speculative)
    {
      print &quot;Found object id 123\n&quot;;
    }
    else
    {
      print &quot;Object id 123 not found\n&quot;;
    }
</pre> <h3>new_from_json JSON</h3>
<p>The method is the equivalent of creating a new object and then calling the init_with_json method on it, passing JSON as an argument. See the init_with_json method for more information.</p> <h3>new_from_deflated_tree TREE</h3>
<p>The method is the equivalent of creating a new object and then calling the init_with_deflated_tree method on it, passing TREE as an argument. See the init_with_deflated_tree method for more information.</p> <h3>new_from_tree TREE</h3>
<p>The method is the equivalent of creating a new object and then calling the init_with_tree method on it, passing TREE as an argument. See the init_with_tree method for more information.</p> <h3>new_from_yaml YAML</h3>
<p>The method is the equivalent of creating a new object and then calling the init_with_yaml method on it, passing YAML as an argument. See the init_with_yaml method for more information.</p> <h3>strip [PARAMS]</h3>
<p>This method prepares an object for serialization by stripping out internal structures known to contain code references or other values that do not survive serialization. The object itself is returned, now stripped.</p>
<p><b>Note:</b> Operations that were scheduled to happen &quot;on <b>save()</b>&quot; will <i>also</i> be stripped out by this method. Examples include the databsae update or insertion of any child objects attached to the parent object using &quot;get_set_on_save&quot;, &quot;add_on_save&quot;, or &quot;delete_on_save&quot; methods. If such operations exist, an exception will be thrown unless the &quot;strip_on_save_ok&quot; parameter is true.</p>
<p>If your object has these kinds of pending changes, either <b>save()</b> first and then <b>strip()</b>, or <b>clone()</b> and then <b>strip()</b> the clone.</p>
<p>By default, the db object and all sub-objects (foreign keys or relationships) are removed. PARAMS are optional name/value pairs. Valid PARAMS are:</p>
<dl> 
<dt><b>leave [ NAME | ARRAYREF ]</b></dt> 
<dd>This parameter specifies which items to leave un-stripped. The value may be an item name or a reference to an array of item names. Valid names are:</dd>
</dl> <dl> 
<dt><b>db</b></dt> 
<dd>Do not remove the db object. The db object will have its DBI database handle (dbh) removed, however.</dd> 
<dt><b>foreign_keys</b></dt> 
<dd>Do not removed sub-objects that have already been loaded by this object through foreign keys.</dd> 
<dt><b>relationships</b></dt> 
<dd>Do not removed sub-objects that have already been loaded by this object through relationships.</dd> 
<dt><b>related_objects</b></dt> 
<dd>Do not remove any sub-objects (foreign keys or relationships) that have already been loaded by this object. This option is the same as specifying both the &quot;foreign_keys&quot; and &quot;relationships&quot; names.</dd>
</dl> 
<dl> 
<dt><b>strip_on_save_ok BOOL</b></dt> 
<dd>If true, do not throw an exception when pending &quot;on-save&quot; changes exist in the object; just strip them. (See description above for details.)</dd>
</dl> <h3><b>traverse_depth_first [ CODEREF | PARAMS ]</b></h3>
<p>Do a depth-first traversal of the Rose::DB::Object-derived object that this method is called on, descending into related objects. If a reference to a subroutine is passed as the sole argument, it is taken as the value of the &quot;object&quot; key to the &quot;handlers&quot; parameter hash (see below). Otherwise, PARAMS name/value pairs are expected. Valid parameters are:</p>
<dl> 
<dt><b>allow_loops BOOL</b></dt> 
<dd>If true, allow loops during the traversal (e.g., A -&gt; B -&gt; C -&gt; A). The default value is false.</dd> 
<dt><b>context SCALAR</b></dt> 
<dd>An arbitrary context variable to be passed along to (and possibly modified by) each handler routine (see &quot;handlers&quot; parameter below). The context may be any scalar value (e.g., an object, a reference to a hash, etc.)</dd> 
<dt><b>exclude CODEREF</b></dt> 
<dd>A reference to a subroutine that is called on each Rose::DB::Object-derived object encountered during the traversal. It is passed the object, the parent object (undef, if none), and the Rose::DB::Object::Metadata::Relationship-derived object (undef, if none) that led to this object. If the subroutine returns true, then this object is not processed. Example:  <pre>    exclude =&gt; sub
    {
      my($object, $parent, $rel_meta) = @_;
      ...
      return 1  if($should_exclude);
      return 0;
    },
    </pre> </dd> 
<dt><b>force_load BOOL</b></dt> 
<dd>If true, related sub-objects will be loaded from the database. If false, then only the sub-objects that have already been loaded from the database will be traversed. The default is false.</dd> 
<dt><b>handlers HASHREF</b></dt> 
<dd>A reference to a hash of handler subroutines. Valid keys, calling context, and the arguments passed to the referenced subroutines are as follows.</dd>
</dl> <dl> 
<dt><b>object</b></dt> 
<dd>This handler is called whenever a Rose::DB::Object-derived object is encountered. This includes the object that traverse_depth_first was called on as well as any sub-objects. The handler is passed the object, the &quot;context&quot;, the parent object (undef, if none), the Rose::DB::Object::Metadata::Relationship-derived object through which this object was arrived at (undef if none), and the depth. <p>The handler <i>must</i> return the value to be used as the &quot;context&quot; during the traversal of any related sub-objects. The context returned may be different than the context passed in. Example:</p>  <pre>    handlers =&gt;
    {
      object =&gt; sub
      {
        my($object, $context, $parent, $rel_meta, $depth) = @_;
        ...
        return $context; # Important!
      }
      ...
    }
    </pre> </dd> 
<dt><b>relationship</b></dt> 
<dd>This handler is called just before a Rose::DB::Object::Metadata::Relationship-derived object is descended into (i.e., just before the sub-objectes related through this relationship are processed). The handler is passed the object that contains the relationship, the &quot;context&quot;, the &quot;context&quot;, and the relationship object itself. <p>The handler <i>must</i> return the value to be used as the &quot;context&quot; during the traversal of the objects related through this relationship. (If you do not define this handler, then the current context object will be used.) The context returned may be different than the context passed in. Example:</p>  <pre>    handlers =&gt;
    {
      relationship =&gt; sub
      {
        my($object, $context, $rel_meta) = @_;
        ...
        return $context; # Important!
      }
      ...
    }
    </pre> </dd> 
<dt><b>loop_avoided</b></dt> 
<dd>This handler is called after the traversal refuses to process a sub-object in order to avoid a loop. (This only happens if the &quot;allow_loops&quot; is parameter is false, obviously.) The handler is passed the object that was not processed, the &quot;context&quot;, the parent object, the <i>previous</i> &quot;context&quot;, and the Rose::DB::Object::Metadata::Relationship-derived object through which the sub-object was related. Example:  <pre>    handlers =&gt;
    {
      loop_avoided =&gt; sub
      {
        my($object, $context, $parent, $prev_context, $rel_meta) = @_;
        ...
      }
      ...
    }
    </pre> </dd>
</dl> 
<dl> 
<dt><b>max_depth DEPTH</b></dt> 
<dd>Do not descend past DEPTH levels. Depth is an integer starting from 0 for the object that the traverse_depth_first method was called on and increasing with each level of related objects. The default value is 100.</dd> 
<dt><b>prune CODEREF</b></dt> 
<dd>A reference to a subroutine that is called on each Rose::DB::Object::Metadata::Relationship-derived object encountered during traversal. It is passed the relationship object, the parent object, and the depth. If the subroutine returns true, then the entire sub-tree below this relationship will not be traversed. Example:  <pre>    prune =&gt; sub
    {
      my($rel_meta, $object, $depth) = @_;
      ...
      return 1  if($should_prune);
      return 0;
    },
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
