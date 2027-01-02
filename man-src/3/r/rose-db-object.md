---
title: "Rose::DB::Object(3)"
name: "rose-db-object"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object/"
description: "Rose::DB::Object – Extensible, high performance object-relational mapper (ORM)."
---

<p>Rose::DB::Object – Extensible, high performance object-relational mapper (ORM).</p> <h2>SYNOPSIS</h2>
<pre><code>  ## For an informal overview of Rose::DB::Object, please
  ## see the Rose::DB::Object::Tutorial documentation.  The
  ## reference documentation follows.
  ## First, set up your Rose::DB data sources, otherwise you
  ## won't be able to connect to the database at all.  See 
  ## the Rose::DB documentation for more information.  For
  ## a quick start, see the Rose::DB::Tutorial documentation.
  ##
  ## Create classes - two possible approaches:
  ##
  #
  # 1. Automatic configuration
  #
  package Category;
  use base qw(Rose::DB::Object);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'categories',
    auto  =&gt; 1,
  );
  ...
  package Price;
  use base qw(Rose::DB::Object);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'prices',
    auto  =&gt; 1,
  );
  ...
  package Product;
  use base qw(Rose::DB::Object);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'products',
    auto  =&gt; 1,
  );
  #
  # 2. Manual configuration
  #
  package Category;
  use base qw(Rose::DB::Object);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'categories',
    columns =&gt;
    [
      id          =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      name        =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      description =&gt; { type =&gt; 'text' },
    ],
    unique_key =&gt; 'name',
  );
  ...
  package Price;
  use base qw(Rose::DB::Object);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'prices',
    columns =&gt;
    [
      id         =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      price      =&gt; { type =&gt; 'decimal' },
      region     =&gt; { type =&gt; 'char', length =&gt; 3 },
      product_id =&gt; { type =&gt; 'int' }
    ],
    unique_key =&gt; [ 'product_id', 'region' ],
  );
  ...
  package Product;
  use base qw(Rose::DB::Object);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'products',
    columns =&gt;
    [
      id          =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      name        =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      description =&gt; { type =&gt; 'text' },
      category_id =&gt; { type =&gt; 'int' },
      status =&gt; 
      {
        type      =&gt; 'varchar', 
        check_in  =&gt; [ 'active', 'inactive' ],
        default   =&gt; 'inactive',
      },
      start_date  =&gt; { type =&gt; 'datetime' },
      end_date    =&gt; { type =&gt; 'datetime' },
      date_created     =&gt; { type =&gt; 'timestamp', default =&gt; 'now' },  
      last_modified    =&gt; { type =&gt; 'timestamp', default =&gt; 'now' },
    ],
    unique_key =&gt; 'name',
    foreign_keys =&gt;
    [
      category =&gt;
      {
        class       =&gt; 'Category',
        key_columns =&gt; { category_id =&gt; 'id' },
      },
    ],
    relationships =&gt;
    [
      prices =&gt;
      {
        type       =&gt; 'one to many',
        class      =&gt; 'Price',
        column_map =&gt; { id =&gt; 'product_id' },
      },
    ],
  );
  ...
  #
  # Example usage
  #
  $product = Product-&gt;new(id          =&gt; 123,
                          name        =&gt; 'GameCube',
                          status      =&gt; 'active',
                          start_date  =&gt; '11/5/2001',
                          end_date    =&gt; '12/1/2007',
                          category_id =&gt; 5);
  $product-&gt;save;
  ...
  $product = Product-&gt;new(id =&gt; 123);
  $product-&gt;load;
  # Load foreign object via "one to one" relationship
  print $product-&gt;category-&gt;name;
  $product-&gt;end_date-&gt;add(days =&gt; 45);
  $product-&gt;save;
  ...
  $product = Product-&gt;new(id =&gt; 456);
  $product-&gt;load;
  # Load foreign objects via "one to many" relationship
  print join ' ', $product-&gt;prices;
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object is a base class for objects that encapsulate a single row in a database table. Rose::DB::Object-derived objects are sometimes simply called &quot;Rose::DB::Object objects&quot; in this documentation for the sake of brevity, but be assured that derivation is the only reasonable way to use this class.</p>
<p>Rose::DB::Object inherits from, and follows the conventions of, Rose::Object. See the Rose::Object documentation for more information.</p>
<p>For an informal overview of this module distribution, consult the Rose::DB::Object::Tutorial.</p> <h3>Restrictions</h3>
<p>Rose::DB::Object objects can represent rows in almost any database table, subject to the following constraints.</p>
<ul> <li>The database server must be supported by Rose::DB.</li> <li>The database table must have a primary key.</li> <li>The primary key must not allow null values in any of its columns.</li>
</ul>
<p>Although the list above contains the only hard and fast rules, there may be other realities that you'll need to work around.</p>
<p>The most common example is the existence of a column name in the database table that conflicts with the name of a method in the Rose::DB::Object API. There are two possible workarounds: either explicitly alias the column, or define a mapping function. See the alias_column and column_name_to_method_name_mapper methods in the Rose::DB::Object::Metadata documentation for more details.</p>
<p>There are also varying degrees of support for data types in each database server supported by Rose::DB. If you have a table that uses a data type not supported by an existing Rose::DB::Object::Metadata::Column-derived class, you will have to write your own column class and then map it to a type name using Rose::DB::Object::Metadata's column_type_class method, yada yada. (Or, of course, you can map the new type to an existing column class.)</p>
<p>The entire framework is extensible. This module distribution contains straight-forward implementations of the most common column types, but there's certainly more that can be done. Submissions are welcome.</p> <h3>Features</h3>
<p>Rose::DB::Object provides the following functions:</p>
<ul> <li>Create a row in the database by saving a newly constructed object.</li> <li>Initialize an object by loading a row from the database.</li> <li>Update a row by saving a modified object back to the database.</li> <li>Delete a row from the database.</li> <li>Fetch an object referred to by a foreign key in the current object. (i.e., &quot;one to one&quot; and &quot;many to one&quot; relationships.)</li> <li>Fetch multiple objects that refer to the current object, either directly through foreign keys or indirectly through a mapping table. (i.e., &quot;one to many&quot; and &quot;many to many&quot; relationships.)</li> <li>Load an object along with &quot;foreign objects&quot; that are related through any of the supported relationship types.</li>
</ul>
<p>Objects can be loaded based on either a primary key or a unique key. Since all tables fronted by Rose::DB::Objects must have non-null primary keys, insert, update, and delete operations are done based on the primary key.</p>
<p>In addition, its sibling class, Rose::DB::Object::Manager, can do the following:</p>
<ul> <li>Fetch multiple objects from the database using arbitrary query conditions, limits, and offsets.</li> <li>Iterate over a list of objects, fetching from the database in response to each step of the iterator.</li> <li>Fetch objects along with &quot;foreign objects&quot; (related through any of the supported relationship types) in a single query by automatically generating the appropriate SQL join(s).</li> <li>Count the number of objects that match a complex query.</li> <li>Update objects that match a complex query.</li> <li>Delete objects that match a complex query.</li>
</ul>
<p>Rose::DB::Object::Manager can be subclassed and used separately (the recommended approach), or it can create object manager methods within a Rose::DB::Object subclass. See the Rose::DB::Object::Manager documentation for more information.</p>
<p>Rose::DB::Object can parse, coerce, inflate, and deflate column values on your behalf, providing the most convenient possible data representations on the Perl side of the fence, while allowing the programmer to completely forget about the ugly details of the data formats required by the database. Default implementations are included for most common column types, and the framework is completely extensible.</p>
<p>Finally, the Rose::DB::Object::Loader can be used to automatically create a suite of Rose::DB::Object and Rose::DB::Object::Manager subclasses based on the contents of the database.</p> <h3>Configuration</h3>
<p>Before Rose::DB::Object can do any useful work, you must register at least one Rose::DB data source. By default, Rose::DB::Object instantiates a Rose::DB object by passing no arguments to its constructor. (See the db method.) If you register a Rose::DB data source using the default type and domain, this will work fine. Otherwise, you must override the meta method in your Rose::DB::Object subclass and have it return the appropriate Rose::DB-derived object.</p>
<p>To define your own Rose::DB::Object-derived class, you must describe the table that your class will act as a front-end for. This is done through the Rose::DB::Object::Metadata object associated with each Rose::DB::Object-derived class. The metadata object is accessible via Rose::DB::Object's meta method.</p>
<p>Metadata objects can be populated manually or automatically. Both techniques are shown in the synopsis above. The automatic mode works by asking the database itself for the information. There are some caveats to this approach. See the auto-initialization section of the Rose::DB::Object::Metadata documentation for more information.</p> <h3>Serial and Auto-Incremented Columns</h3>
<p>Most databases provide a way to use a series of arbitrary integers as primary key column values. Some support a native &quot;SERIAL&quot; column data type. Others use a special auto-increment column attribute.</p>
<p>Rose::DB::Object supports at least one such serial or auto-incremented column type in each supported database. In all cases, the Rose::DB::Object-derived class setup is the same:</p>

<pre>    package My::DB::Object;
    ...
    __PACKAGE__-&gt;meta-&gt;setup
    (
      columns =&gt;
      [
        id =&gt; { type =&gt; 'serial', primary_key =&gt; 1, not_null =&gt; 1 },
        ...
      ],
      ...
    );
</pre>
<p>(Note that the column doesn't have to be named &quot;id&quot;; it can be named anything.)</p>
<p>If the database column uses big integers, use &quot;bigserial&quot; column &quot;type&quot; instead.</p>
<p>Given the column metadata definition above, Rose::DB::Object will automatically generate and/or retrieve the primary key column value when an object is <b>save()</b>d. Example:</p>

<pre>    $o = My::DB::Object-&gt;new(name =&gt; 'bud'); # no id specified
    $o-&gt;save; # new id value generated here
    print &quot;Generated new id value: &quot;, $o-&gt;id;
</pre>
<p>This will only work, however, if the corresponding column definition in the database is set up correctly. The exact technique varies from vendor to vendor. Below are examples of primary key column definitions that provide auto-generated values. There's one example for each of the databases supported by Rose::DB.</p>
<ul> <li>PostgreSQL  <pre>    CREATE TABLE mytable
    (
      id   SERIAL PRIMARY KEY,
      ...
    );
    </pre> </li> <li>MySQL  <pre>    CREATE TABLE mytable
    (
      id   INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
      ...
    );
    </pre> </li> <li>SQLite  <pre>    CREATE TABLE mytable
    (
      id   INTEGER PRIMARY KEY AUTOINCREMENT,
      ...
    );
    </pre> </li> <li>Informix  <pre>    CREATE TABLE mytable
    (
      id   SERIAL NOT NULL PRIMARY KEY,
      ...
    );
    </pre> </li> <li>Oracle <p>Since Oracle does not natively support a serial or auto-incremented column data type, an explicit sequence and trigger must be created to simulate the behavior. The sequence should be named according to this convention: &quot;&lt;table&gt;_&lt;column&gt;_seq&quot;. For example, if the table is named &quot;mytable&quot; and the column is named &quot;id&quot;, then the sequence should be named &quot;mytable_id_seq&quot;. Here's an example database setup.</p>  <pre>    CREATE TABLE mytable
    (
      id   INT NOT NULL PRIMARY KEY,
      ...
    );
    CREATE SEQUENCE mytable_id_seq;
    CREATE TRIGGER mytable_insert BEFORE INSERT ON mytable
    FOR EACH ROW
    BEGIN
       IF :new.id IS NULL THEN
           :new.id := mytable_id_seq.nextval;   
       END IF;
    END;
    </pre> <p>Note the conditional that checks if &quot;:new.id&quot; is null, which allows the value of the &quot;id&quot; column to be set explicitly. If a non-NULL value for the &quot;id&quot; column is provided, then a new value is not pulled from the sequence.</p> <p>If the sequence is not named according to the &quot;&lt;table&gt;_&lt;column&gt;_seq&quot; convention, you can specify the sequence name explicitly in the column metadata. Example:</p>  <pre>    columns =&gt;
    [
      id =&gt; { type =&gt; 'serial', primary_key =&gt; 1, not_null =&gt; 1,
              sequence =&gt; 'some_other_seq' },
      ...
    </pre> </li>
</ul>
<p>If the table has a multi-column primary key or does not use a column type that supports auto-generated values, you can define a custom primary key generator function using the primary_key_generator method of the Rose::DB::Object::Metadata-derived object that contains the metadata for this class. Example:</p>

<pre>    package MyDBObject;
    use base qw(Rose::DB::Object);
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table =&gt; 'mytable',
      columns =&gt;
      [
        k1   =&gt; { type =&gt; 'int', not_null =&gt; 1 },
        k2   =&gt; { type =&gt; 'int', not_null =&gt; 1 },
        name =&gt; { type =&gt; 'varchar', length =&gt; 255 },
        ...
      ],
      primary_key_columns =&gt; [ 'k1', 'k2' ],
      primary_key_generator =&gt; sub
      {
        my($meta, $db) = @_;
        # Generate primary key values somehow
        my $k1 = ...;
        my $k2 = ...;
        return $k1, $k2;
      },
    );
</pre>
<p>See the Rose::DB::Object::Metadata documentation for more information on custom primary key generators.</p> <h3>Inheritance</h3>
<p>Simple, single inheritance between Rose::DB::Object-derived classes is supported. (Multiple inheritance is not currently supported.) The first time the metadata object for a given class is accessed, it is created by making a one-time &quot;deep copy&quot; of the base class's metadata object (as long that the base class has one or more columns set). This includes all columns, relationships, foreign keys, and other metadata from the base class. From that point on, the subclass may add to or modify its metadata without affecting any other class.</p>
<p><b>Tip:</b> When using perl 5.8.0 or later, the Scalar::Util::Clone module is highly recommended. If it's installed, it will be used to more efficiently clone base-class metadata objects.</p>
<p>If the base class has already been initialized, the subclass must explicitly specify whether it wants to create a new set of column and relationship methods, or merely inherit the methods from the base class. If the subclass contains any metadata modifications that affect method creation, then it must create a new set of methods to reflect those changes.</p>
<p>Finally, note that column types cannot be changed &quot;in-place.&quot; To change a column type, delete the old column and add a new one with the same name. This can be done in one step with the replace_column method.</p>
<p>Example:</p>

<pre>  package BaseClass;
  use base 'Rose::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'objects',
    columns =&gt;
    [
      id    =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      start =&gt; { type =&gt; 'scalar' },
    ],
  );
  ...
  package SubClass;
  use base 'BaseClass';
  # Set a default value for this column.
  __PACKAGE__-&gt;meta-&gt;column('id')-&gt;default(123);
  # Change the &quot;start&quot; column into a datetime column.
  __PACKAGE__-&gt;meta-&gt;replace_column(start =&gt; { type =&gt; 'datetime' });
  # Initialize, replacing any inherited methods with newly created ones
  __PACKAGE__-&gt;meta-&gt;initialize(replace_existing =&gt; 1);
  ...
  $b = BaseClass-&gt;new;
  $id = $b-&gt;id; # undef
  $b-&gt;start('1/2/2003');
  print $b-&gt;start; # '1/2/2003' (plain string)
  $s = SubClass-&gt;new;
  $id = $s-&gt;id; # 123
  $b-&gt;start('1/2/2003'); # Value is converted to a DateTime object
  print $b-&gt;start-&gt;strftime('%B'); # 'January'
</pre>
<p>To preserve all inherited methods in a subclass, do this instead:</p>

<pre>  package SubClass;
  use base 'BaseClass';
  __PACKAGE__-&gt;meta-&gt;initialize(preserve_existing =&gt; 1);
</pre> <h3>Error Handling</h3>
<p>Error handling for Rose::DB::Object-derived objects is controlled by the error_mode method of the Rose::DB::Object::Metadata object associated with the class (accessible via the meta method). The default setting is &quot;fatal&quot;, which means that Rose::DB::Object methods will croak if they encounter an error.</p>
<p><b>PLEASE NOTE:</b> The error return values described in the object method documentation are only relevant when the error mode is set to something &quot;non-fatal.&quot; In other words, if an error occurs, you'll never see any of those return values if the selected error mode dies or croaks or otherwise throws an exception when an error occurs.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Returns a new Rose::DB::Object constructed according to PARAMS, where PARAMS are name/value pairs. Any object method is a valid parameter name.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>init_db</b></dt> 
<dd>Returns the Rose::DB-derived object used to access the database in the absence of an explicit db value. The default implementation simply calls Rose::DB-&gt;<b>new()</b> with no arguments. <p>Override this method in your subclass in order to use a different default data source. <b>Note:</b> This method must be callable as both an object method and a class method.</p> </dd> 
<dt><b>meta</b></dt> 
<dd>Returns the Rose::DB::Object::Metadata-derived object associated with this class. This object describes the database table whose rows are fronted by this class: the name of the table, its columns, unique keys, foreign keys, etc. <p>See the Rose::DB::Object::Metadata documentation for more information.</p> </dd> 
<dt><b>meta_class</b></dt> 
<dd>Return the name of the Rose::DB::Object::Metadata-derived class used to store this object's metadata. Subclasses should override this method if they want to use a custom Rose::DB::Object::Metadata subclass. (See the source code for Rose::DB::Object::Std for an example of this.)</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>db [DB]</b></dt> 
<dd>Get or set the Rose::DB object used to access the database that contains the table whose rows are fronted by the Rose::DB::Object-derived class. <p>If it does not already exist, this object is created with a simple, argument-less call to &quot;Rose::DB-&gt;new()&quot;. To override this default in a subclass, override the init_db method and return the Rose::DB to be used as the new default.</p> </dd> 
<dt><b>init_db</b></dt> 
<dd>Returns the Rose::DB-derived object used to access the database in the absence of an explicit db value. The default implementation simply calls Rose::DB-&gt;<b>new()</b> with no arguments. <p>Override this method in your subclass in order to use a different default data source. <b>Note:</b> This method must be callable as both an object method and a class method.</p> </dd> 
<dt><b>dbh [DBH]</b></dt> 
<dd>Get or set the DBI database handle contained in db.</dd> 
<dt><b>delete [PARAMS]</b></dt> 
<dd>Delete the row represented by the current object. The object must have been previously loaded from the database (or must otherwise have a defined primary key value) in order to be deleted. Returns true if the row was deleted or did not exist, false otherwise. <p>PARAMS are optional name/value pairs. Valid PARAMS are:</p> </dd>
</dl> <dl> 
<dt><b>cascade TYPE</b></dt> 
<dd>Also process related rows. TYPE must be &quot;delete&quot;, &quot;null&quot;, or &quot;1&quot;. The value &quot;1&quot; is an alias for &quot;delete&quot;. Passing an illegal TYPE value will cause a fatal error. <p>For each &quot;one to many&quot; relationship, all of the rows in the foreign (&quot;many&quot;) table that reference the current object (&quot;one&quot;) will be deleted in &quot;delete&quot; mode, or will have the column(s) that reference the current object set to NULL in &quot;null&quot; mode.</p> <p>For each &quot;many to many&quot; relationship, all of the rows in the &quot;mapping table&quot; that reference the current object will deleted in &quot;delete&quot; mode, or will have the columns that reference the two tables that the mapping table maps between set to NULL in &quot;null&quot; mode.</p> <p>For each &quot;one to one&quot; relationship or foreign key with a &quot;one to one&quot; relationship type, all of the rows in the foreign table that reference the current object will deleted in &quot;delete&quot; mode, or will have the column(s) that reference the current object set to NULL in &quot;null&quot; mode.</p> <p>In all modes, if the db is not currently in a transaction, a new transaction is started. If any part of the cascaded delete fails, the transaction is rolled back.</p> </dd> 
<dt><b>prepare_cached BOOL</b></dt> 
<dd>If true, then DBI's prepare_cached method will be used (instead of the prepare method) when preparing the SQL statement that will delete the object. If omitted, the default value is determined by the metadata object's dbi_prepare_cached class method.</dd>
</dl> <p>The cascaded delete feature described above plays it safe by only deleting rows that are not referenced by any other rows (according to the metadata provided by each Rose::DB::Object-derived class). I <b>strongly recommend</b> that you implement &quot;cascaded delete&quot; in the database itself, rather than using this feature. It will undoubtedly be faster and more robust than doing it &quot;client-side.&quot; You may also want to cascade only to certain tables, or otherwise deviate from the &quot;safe&quot; plan. If your database supports automatic cascaded delete and/or triggers, please consider using these features.</p> <dl> 
<dt><b>error</b></dt> 
<dd>Returns the text message associated with the last error that occurred.</dd> 
<dt><b>insert [PARAMS]</b></dt> 
<dd>Insert the current object to the database table. This method should only be used when you're absolutely sure that you want to <b>force</b> the current object to be inserted, rather than updated. It is recommended that you use the save method instead of this one in most circumstances. The save method will &quot;do the right thing,&quot; executing an insert or update as appropriate for the current situation. <p>PARAMS are optional name/value pairs. Valid PARAMS are:</p> </dd>
</dl> <dl> 
<dt><b>changes_only BOOL</b></dt> 
<dd>If true, then only the columns whose values have been modified will be included in the insert query. Otherwise, all columns will be included. Note that any column that has a default value set in its column metadata is considered &quot;modified&quot; during an insert operation. <p>If omitted, the default value of this parameter is determined by the metadata object's default_insert_changes_only class method, which returns false by default.</p> </dd> 
<dt><b>prepare_cached BOOL</b></dt> 
<dd>If true, then DBI's prepare_cached method will be used (instead of the prepare method) when preparing the SQL statement that will insert the object. If omitted, the default value is determined by the metadata object's dbi_prepare_cached class method.</dd>
</dl> <p>Returns true if the row was inserted successfully, false otherwise. The true value returned on success will be the object itself. If the object overloads its boolean value such that it is not true, then a true value will be returned instead of the object itself.</p> <dl> 
<dt><b>load [PARAMS]</b></dt> 
<dd>Load a row from the database table, initializing the object with the values from that row. An object can be loaded based on either a primary key or a unique key. <p>Returns true if the row was loaded successfully, undef if the row could not be loaded due to an error, or zero (0) if the row does not exist. The true value returned on success will be the object itself. If the object overloads its boolean value such that it is not true, then a true value will be returned instead of the object itself.</p> <p>When loading based on a unique key, unique keys are considered in the order in which they were defined in the metadata for this class. If the object has defined values for every column in a unique key, then that key is used. If no such key is found, then the first key for which the object has at least one defined value is used.</p> <p>PARAMS are optional name/value pairs. Valid PARAMS are:</p> </dd>
</dl> <dl> 
<dt><b>for_update BOOL</b></dt> 
<dd>If true, this parameter is translated to be the equivalent of passing the lock parameter and setting the &quot;type&quot; to &quot;for update&quot;. For example, these are both equivalent:  <pre>    $object-&gt;load(for_update =&gt; 1);
    $object-&gt;load(lock =&gt; { type =&gt; 'for update' });
    </pre> <p>See the lock parameter below for more information.</p> </dd> 
<dt><b>lock [ TYPE | HASHREF ]</b></dt> 
<dd>Load the object using some form of locking. These lock directives have database-specific behavior and not all directives are supported by all databases. The value should be a reference to a hash or a TYPE string, which is equivalent to setting the value of the &quot;type&quot; key in the hash reference form. For example, these are both equivalent:  <pre>    $object-&gt;load(lock =&gt; 'for update');
    $object-&gt;load(lock =&gt; { type =&gt; 'for update' });
    </pre> <p>Valid hash keys are:</p> </dd>
</dl> <dl> 
<dt><b>columns ARRAYREF</b></dt> 
<dd>A reference to an array of column names to lock. References to scalars will be de-referenced and used as-is, included literally in the SQL locking clause.</dd> 
<dt>&quot;nowait BOOL&quot;</dt> 
<dd>If true, do not wait to acquire the lock. If supported, this is usually by adding a &quot;NOWAIT&quot; directive to the SQL.</dd> 
<dt>&quot;type TYPE&quot;</dt> 
<dd>The lock type. Valid values for TYPE are &quot;for update&quot; and &quot;shared&quot;. This parameter is required unless the for_update parameter was passed with a true value.</dd> 
<dt>&quot;wait TIME&quot;</dt> 
<dd>Wait for the specified TIME (generally seconds) before giving up acquiring the lock. If supported, this is usually by adding a &quot;WAIT ...&quot; clause to the SQL.</dd>
</dl> 
<dl> 
<dt><b>nonlazy BOOL</b></dt> 
<dd>If true, then all columns will be fetched from the database, even lazy columns. If omitted, the default is false.</dd> 
<dt><b>prepare_cached BOOL</b></dt> 
<dd>If true, then DBI's prepare_cached method will be used (instead of the prepare method) when preparing the SQL query that will load the object. If omitted, the default value is determined by the metadata object's dbi_prepare_cached class method.</dd> 
<dt><b>speculative BOOL</b></dt> 
<dd>If this parameter is passed with a true value, and if the load failed because the row was not found, then the error_mode setting is ignored and zero (0) is returned. In the absence of an explicitly set value, this parameter defaults to the value returned my the metadata object's default_load_speculative method.</dd> 
<dt><b>use_key KEY</b></dt> 
<dd>Use the unique key named KEY to load the object. This overrides the unique key selection process described above. The key must have a defined value in at least one of its columns.</dd> 
<dt><b>with OBJECTS</b></dt> 
<dd>Load the object and the specified &quot;foreign objects&quot; simultaneously. OBJECTS should be a reference to an array of foreign key or relationship names.</dd>
</dl> <p><b>SUBCLASS NOTE:</b> If you are going to override the load method in your subclass, you <i>must</i> pass an <i>alias to the actual object</i> as the first argument to the method, rather than passing a copy of the object reference. Example:</p>

<pre>    # This is the CORRECT way to override load() while still
    # calling the base class version of the method.
    sub load
    {
      my $self = $_[0]; # Copy, not shift
      ... # Do your stuff
      shift-&gt;SUPER::load(@_); # Call superclass
    }
</pre>
<p>Now here's the wrong way:</p>

<pre>    # This is the WRONG way to override load() while still
    # calling the base class version of the method.
    sub load
    {
      my $self = shift; # WRONG! The alias to the object is now lost!
      ... # Do your stuff
      $self-&gt;SUPER::load(@_); # This won't work right!
    }
</pre>
<p>This requirement exists in order to preserve some sneaky object-replacement optimizations in the base class implementation of load. At some point, those optimizations may change or go away. But if you follow these guidelines, your code will continue to work no matter what.</p> <dl> 
<dt><b>not_found</b></dt> 
<dd>Returns true if the previous call to load failed because a row in the database table with the specified primary or unique key did not exist, false otherwise.</dd> 
<dt><b>meta</b></dt> 
<dd>Returns the Rose::DB::Object::Metadata object associated with this class. This object describes the database table whose rows are fronted by this class: the name of the table, its columns, unique keys, foreign keys, etc. <p>See the Rose::DB::Object::Metadata documentation for more information.</p> </dd> 
<dt><b>save [PARAMS]</b></dt> 
<dd>Save the current object to the database table. In the absence of PARAMS, if the object was previously loaded from the database, the row will be updated. Otherwise, a new row will be inserted. PARAMS are name/value pairs. Valid PARAMS are listed below. <p>Actions associated with sub-objects that were added or deleted using one of the &quot;*_on_save&quot; relationship or foreign key method types are also performed when this method is called. If there are any such actions to perform, a new transaction is started if the db is not already in one, and <b>rollback()</b> is called if any of the actions fail during the <b>save()</b>. Example:</p>  <pre>    $product = Product-&gt;new(name =&gt; 'Sled');
    $vendor  = Vendor-&gt;new(name =&gt; 'Acme');  
    $product-&gt;vendor($vendor);
    # Product and vendor records created and linked together,
    # all within a single transaction.
    $product-&gt;save;
    </pre> <p>See the &quot;making methods&quot; sections of the Rose::DB::Object::Metadata::Relationship and Rose::DB::Object::Metadata::ForeignKey documentation for a description of the &quot;method map&quot; associated with each relationship and foreign key. Only the actions initiated through one of the &quot;*_on_save&quot; method types are handled when <b>save()</b> is called. See the documentation for each individual &quot;*_on_save&quot; method type for more specific information.</p> <p>Valid parameters to <b>save()</b> are:</p> </dd>
</dl> <dl> 
<dt><b>cascade BOOL</b></dt> 
<dd>If true, then sub-objects related to this object through a foreign key or relationship that have been previously loaded using methods called on this object and that contain unsaved changes will be saved after the parent object is saved. This proceeds recursively through all sub-objects. (All other parameters to the original call to save are also passed on when saving sub-objects.) <p>All database operations are done within a single transaction. If the db is not currently in a transaction, a new transaction is started. If any part of the cascaded save fails, the transaction is rolled back.</p> <p>If omitted, the default value of this parameter is determined by the metadata object's default_cascade_save class method, which returns false by default.</p> <p>Example:</p>  <pre>    $p = Product-&gt;new(id =&gt; 123)-&gt;load;
    print join(', ', $p-&gt;colors); # related Color objects loaded
    $p-&gt;colors-&gt;[0]-&gt;code('zzz'); # one Color object is modified
    # The Product object and the modified Color object are saved
    $p-&gt;save(cascade =&gt; 1);
    </pre> </dd> 
<dt><b>changes_only BOOL</b></dt> 
<dd>If true, then only the columns whose values have been modified will be included in the insert or update query. Otherwise, all eligible columns will be included. Note that any column that has a default value set in its column metadata is considered &quot;modified&quot; during an insert operation. <p>If omitted, the default value of this parameter is determined by the metadata object's default_update_changes_only class method on update, and the default_insert_changes_only class method on insert, both of which return false by default.</p> </dd> 
<dt><b>insert BOOL</b></dt> 
<dd>If set to a true value, then an insert is attempted, regardless of whether or not the object was previously loaded from the database.</dd> 
<dt><b>prepare_cached BOOL</b></dt> 
<dd>If true, then DBI's prepare_cached method will be used (instead of the prepare method) when preparing the SQL statement that will save the object. If omitted, the default value is determined by the metadata object's dbi_prepare_cached class method.</dd> 
<dt><b>update BOOL</b></dt> 
<dd>If set to a true value, then an update is attempted, regardless of whether or not the object was previously loaded from the database.</dd>
</dl> <p>It is an error to pass both the &quot;insert&quot; and &quot;update&quot; parameters in a single call.</p>
<p>Returns true if the row was inserted or updated successfully, false otherwise. The true value returned on success will be the object itself. If the object overloads its boolean value such that it is not true, then a true value will be returned instead of the object itself.</p>
<p>If an insert was performed and the primary key is a single column that supports auto-generated values, then the object accessor for the primary key column will contain the auto-generated value. See the Serial and Auto-Incremented Columns section for more information.</p> <dl> 
<dt><b>update [PARAMS]</b></dt> 
<dd>Update the current object in the database table. This method should only be used when you're absolutely sure that you want to <b>force</b> the current object to be updated, rather than inserted. It is recommended that you use the save method instead of this one in most circumstances. The save method will &quot;do the right thing,&quot; executing an insert or update as appropriate for the current situation. <p>PARAMS are optional name/value pairs. Valid PARAMS are:</p> </dd>
</dl> <dl> 
<dt><b>changes_only BOOL</b></dt> 
<dd>If true, then only the columns whose values have been modified will be updated. Otherwise, all columns whose values have been loaded from the database will be updated. If omitted, the default value of this parameter is determined by the metadata object's default_update_changes_only class method, which returns false by default.</dd> 
<dt><b>prepare_cached BOOL</b></dt> 
<dd>If true, then DBI's prepare_cached method will be used (instead of the prepare method) when preparing the SQL statement that will insert the object. If omitted, the default value of this parameter is determined by the metadata object's dbi_prepare_cached class method.</dd>
</dl> <p>Returns true if the row was updated successfully, false otherwise. The true value returned on success will be the object itself. If the object overloads its boolean value such that it is not true, then a true value will be returned instead of the object itself.</p> <h2>RESERVED METHODS</h2>
<p>As described in the Rose::DB::Object::Metadata documentation, each column in the database table has an associated get/set accessor method in the Rose::DB::Object. Since the Rose::DB::Object API already defines many methods (load, save, meta, etc.), accessor methods for columns that share the name of an existing method pose a problem. The solution is to alias such columns using Rose::DB::Object::Metadata's alias_column method.</p>
<p>Here is a list of method names reserved by the Rose::DB::Object API. If you have a column with one of these names, you must alias it.</p>

<pre>    db
    dbh
    delete
    DESTROY
    error
    init_db
    _init_db
    insert
    load
    meta
    meta_class
    not_found
    save
    update
</pre>
<p>Note that not all of these methods are public. These methods do not suddenly become public just because you now know their names! Remember the stated policy of the Rose web application framework: if a method is not documented, it does not exist. (And no, the list of method names above does not constitute &quot;documentation.&quot;)</p> <h2>DEVELOPMENT POLICY</h2>
<p>The Rose development policy applies to this, and all &quot;Rose::*&quot; modules. Please install Rose from CPAN and then run &quot;&quot;perldoc Rose&quot;&quot; for more information.</p> <h2>SUPPORT</h2>
<p>For an informal overview of Rose::DB::Object, consult the Rose::DB::Object::Tutorial.</p>

<pre>    perldoc Rose::DB::Object::Tutorial
</pre>
<p>Any Rose::DB::Object questions or problems can be posted to the Rose::DB::Object mailing list. To subscribe to the list or view the archives, go here:</p>
<p>&lt;http://groups.google.com/group/rose-db-object&gt;</p>
<p>Although the mailing list is the preferred support mechanism, you can also email the author (see below) or file bugs using the CPAN bug tracking system:</p>
<p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Rose-DB-Object&gt;</p>
<p>There's also a wiki and other resources linked from the Rose project home page:</p>
<p>&lt;http://rosecode.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Bradley C Bailey, Graham Barr, Kostas Chatzikokolakis, David Christensen, Lucian Dragus, Justin Ellison, Perrin Harkins, Cees Hek, Benjamin Hitz, Dave Howorth, Peter Karman, Ed Loehr, Adam Mackler, Michael Reece, Thomas Whaples, Douglas Wilson, Teodor Zlatanov</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
