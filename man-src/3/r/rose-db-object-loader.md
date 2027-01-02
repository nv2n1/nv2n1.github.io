---
title: "Rose::DB::Object::Loader(3)"
name: "rose-db-object-loader"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-loader/"
description: "Rose::DB::Object::Loader – Automatically create Rose::DB::Object subclasses based on database table definitions."
---

<p>Rose::DB::Object::Loader – Automatically create Rose::DB::Object subclasses based on database table definitions.</p> <h2>SYNOPSIS</h2>
<p>Sample database schema:</p><pre><code>  CREATE TABLE vendors
  (
    id    SERIAL NOT NULL PRIMARY KEY,
    name  VARCHAR(255) NOT NULL,
    UNIQUE(name)
  );
  CREATE TABLE products
  (
    id      SERIAL NOT NULL PRIMARY KEY,
    name    VARCHAR(255) NOT NULL,
    price   DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    vendor_id  INT REFERENCES vendors (id),
    status  VARCHAR(128) NOT NULL DEFAULT 'inactive' 
              CHECK(status IN ('inactive', 'active', 'defunct')),
    date_created  TIMESTAMP NOT NULL DEFAULT NOW(),
    release_date  TIMESTAMP,
    UNIQUE(name)
  );
  CREATE TABLE prices
  (
    id          SERIAL NOT NULL PRIMARY KEY,
    product_id  INT NOT NULL REFERENCES products (id),
    region      CHAR(2) NOT NULL DEFAULT 'US',
    price       DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    UNIQUE(product_id, region)
  );
  CREATE TABLE colors
  (
    id    SERIAL NOT NULL PRIMARY KEY,
    name  VARCHAR(255) NOT NULL,
    UNIQUE(name)
  );
  CREATE TABLE product_color_map
  (
    product_id  INT NOT NULL REFERENCES products (id),
    color_id    INT NOT NULL REFERENCES colors (id),
    PRIMARY KEY(product_id, color_id)
  );</code></pre><p>To start, make a Rose::DB::Object::Loader object, specifying the database connection information and an optional class name prefix.</p><pre><code>  $loader = 
    Rose::DB::Object::Loader-&gt;new(
      db_dsn       =&gt; 'dbi:Pg:dbname=mydb;host=localhost',
      db_username  =&gt; 'someuser',
      db_password  =&gt; 'mysecret',
      db_options   =&gt; { AutoCommit =&gt; 1, ChopBlanks =&gt; 1 },
      class_prefix =&gt; 'My::Corp');</code></pre><p>It's even easier to specify the database information if you've set up Rose::DB (say, by following the instructions in Rose::DB::Tutorial). Just pass a Rose::DB-derived object pointing to the database you're interested in.</p><pre><code>  $loader = 
    Rose::DB::Object::Loader-&gt;new(
      db           =&gt; My::Corp::DB-&gt;new('main'),
      class_prefix =&gt; 'My::Corp');</code></pre><p>Finally, automatically create Rose::DB::Object subclasses for all the tables in the database. All it takes is one method call.</p><pre><code>  $loader-&gt;make_classes;</code></pre><p>Here's what you get for your effort.</p><pre><code>  $p = My::Corp::Product-&gt;new(name =&gt; 'Sled');
  $p-&gt;vendor(name =&gt; 'Acme');
  $p-&gt;prices({ price =&gt; 1.23, region =&gt; 'US' },
             { price =&gt; 4.56, region =&gt; 'UK' });
  $p-&gt;colors({ name =&gt; 'red'   }, 
             { name =&gt; 'green' });
  $p-&gt;save;
  $products = 
    My::Corp::Product::Manager-&gt;get_products_iterator(
      query           =&gt; [ name =&gt; { like =&gt; '%le%' } ],
      with_objects    =&gt; [ 'prices' ],
      require_objects =&gt; [ 'vendor' ],
      sort_by         =&gt; 'vendor.name');
  $p = $products-&gt;next;
  print $p-&gt;vendor-&gt;name; # Acme
  # US: 1.23, UK: 4.56
  print join(', ', map { $_-&gt;region . ': ' . $_-&gt;price } $p-&gt;prices);</code></pre><p>See the Rose::DB::Object and Rose::DB::Object::Manager documentation for learn more about the features these classes provide.</p><p>The contents of the database now look like this.</p><pre><code>  mydb=# select * from products;
   id |  name  | price | vendor_id |  status  |       date_created
  ----+--------+-------+-----------+----------+-------------------------
    1 | Sled 3 |  0.00 |         1 | inactive | 2005-11-19 22:09:20.7988 
  mydb=# select * from vendors;
   id |  name  
  ----+--------
    1 | Acme 3
  mydb=# select * from prices;
   id | product_id | region | price 
  ----+------------+--------+-------
    1 |          1 | US     |  1.23
    2 |          1 | UK     |  4.56
  mydb=# select * from colors;
   id | name  
  ----+-------
    1 | red
    2 | green
  mydb=# select * from product_color_map;
   product_id | color_id 
  ------------+----------
            1 |        1
            1 |        2</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::Loader will automatically create Rose::DB::Object subclasses for all the tables in a database. It will configure column data types, default values, primary keys, unique keys, and foreign keys. It can also discover and set up inter-table relationships. It uses Rose::DB::Object's auto-initialization capabilities to do all of this.</p>
<p>To do its work, the loader needs to know how to connect to the database. This information can be provided in several ways. The recommended practice is to set up Rose::DB according to the instructions in the Rose::DB::Tutorial, and then pass a Rose::DB-derived object or class name to the loader. The loader will also accept traditional DBI-style connection information: DSN, username, password, etc.</p>
<p>Once the loader object is configured, the make_classes method does all the work. It takes a few options specifying which tables to make classes for, whether or not to make manager classes for each table, and a few other options. The convention manager is used to convert table names to class names, generate foreign key and relationship method names, and so on. The result of this process is a suite of Rose::DB::Object (and Rose::DB::Object::Manager) subclasses ready for use.</p>
<p>Rose::DB::Object::Loader inherits from, and follows the conventions of, Rose::Object. See the Rose::Object documentation for more information.</p> <h2>GOTCHAS</h2>
<p>Database schema information is extracted using DBI's schema interrogation methods, which dutifully report exactly how the database describes itself. In some cases, what the database reports about a particular table may not exactly match what you specified in your table definition.</p>
<p>The most egregious offender is (surprise!) MySQL, which, to give just one example, tends to offer up empty string default values for non-null character columns. That is, if you write a table definition like this:</p>

<pre>    CREATE TABLE widgets
    (
      id   INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
      name VARCHAR(64) NOT NULL
    );
</pre>
<p>and then interrogate it using DBI, you will find that the &quot;name&quot; column has a default value (as reflected in the &quot;COLUMN_DEF&quot; column returned by DBI's <b>column_info()</b> method) of '' (i.e., an empty string). In other words, it's as if your table definition was this instead:</p>

<pre>    CREATE TABLE widgets
    (
      id   INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
      name VARCHAR(64) NOT NULL DEFAULT ''
    );
</pre>
<p>MySQL is full of such surprises, and it's not the only database to do such things. Consult the documentation for your database (or do a Google search for &quot;&lt;mydbname&gt; gotchas&quot;) for the gory details.</p>
<p>To work around these kinds of problems, try the pre_init_hook feature. For example, in your pre_init_hook subroutine you could walk over the list of columns for each class, eliminating all the empty string default values (i.e., changing them to undef instead).</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Returns a new Rose::DB::Object::Loader constructed according to PARAMS, where PARAMS are name/value pairs. Any object method is a valid parameter name.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>base_class CLASS</b></dt> 
<dd>This is an alias for the base_classes method.</dd> 
<dt><b>base_classes [ CLASS | ARRAYREF ]</b></dt> 
<dd>Get or set the list of base classes to use for the Rose::DB::Object subclasses created by the make_classes method. The argument may be a class name or a reference to an array of class names. At least one of the classes should inherit from Rose::DB::Object. <p>Returns a list (in list context) or reference to an array (in scalar context) of base class names. Defaults to a dynamically-generated Rose::DB::Object subclass name.</p> </dd> 
<dt><b>class_prefix [PREFIX]</b></dt> 
<dd>Get or set the prefix affixed to all class names created by the make_classes method. If PREFIX doesn't end in &quot;::&quot;, it will be added automatically.</dd> 
<dt><b>convention_manager [ CLASS | MANAGER ]</b></dt> 
<dd>Get or set the Rose::DB::Object::ConventionManager-derived class name or object to be used during the auto-initialization process for each class created by the make_classes method. Returns a Rose::DB::Object::ConventionManager-derived object, which defaults to a new Rose::DB::Object::ConventionManager object. <p>Unless this attribute is explicitly set or fetched before the call to the make_classes method, the convention manager object used by make_classes will be produced by calling the convention_manager method of the metadata object of the first (left-most) base class.</p> </dd> 
<dt><b>db [DB]</b></dt> 
<dd>Get or set the Rose::DB-derived object used to connect to the database. This object will be used by the make_classes method when extracting information from the database. It will also be used as the prototype for the db object used by each Rose::DB::Object subclass to connect to the database. <p>Setting this attribute also sets the db_class attributes, overwriting any previously existing value, and sets the db_dsn value to undef.</p> </dd> 
<dt><b>db_catalog [CATALOG]</b></dt> 
<dd>Get or set the catalog for the database connection.</dd> 
<dt><b>db_class [CLASS]</b></dt> 
<dd>Get or set the name of the Rose::DB-derived class used by the make_classes method to construct a db object if one has not been set via the method of the same name. <p>Setting this attribute sets the db attribute to undef unless its class is the same as CLASS.</p> </dd> 
<dt><b>db_dsn [DSN]</b></dt> 
<dd>Get or set the DBI-style Data Source Name (DSN) used to connect to the database. This will be used by the make_classes method when extracting information from the database. The Rose::DB-derived objects used by each Rose::DB::Object subclass to connect to the database will be initialized with this DSN. <p>Setting this attribute immediately sets the dsn of the db attribute, if it is defined.</p> </dd> 
<dt><b>db_options [HASHREF]</b></dt> 
<dd>Get or set the options used to connect to the database.</dd> 
<dt><b>db_password [PASSWORD]</b></dt> 
<dd>Get or set the password used to connect to the database.</dd> 
<dt><b>db_schema [SCHEMA]</b></dt> 
<dd>Get or set the schema for the database connection.</dd> 
<dt><b>db_username [USERNAME]</b></dt> 
<dd>Get or set the username used to connect to the database.</dd> 
<dt><b>exclude_tables [ REGEX | ARRAYREF ]</b></dt> 
<dd>Get or set a regular expression or reference to an array of table names to exclude. Table names that match REGEX or are contained in ARRAYREF will be skipped by default during calls to the make_classes method. Tables without primary keys are automatically (and always) skipped. <p>Table names are compared to REGEX and the names in ARRAYREF in a case-insensitive manner. To override this in the case of the REGEX, add &quot;(?-i)&quot; to the front of the REGEX. Otherwise, use the filter_tables method instead.</p> </dd> 
<dt><b>filter_tables CODEREF</b></dt> 
<dd>Get or set a reference to a subroutine that takes a single table name argument and returns true if the table should be processed by default during calls to the make_classes method, false if the table should be skipped. The $_ variable will also be set to the table name before the call to CODEREF. <p>This attribute should not be combined with the exclude_tables or include_tables attributes.</p> </dd> 
<dt><b>force_lowercase [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not metadata entity names should be forced to lowercase even when the related entity (e.g., table or column name) is uppercase or mixed case. (&quot;Metadata entities&quot; are thing like columns, relationships, and foreign keys.) The default value undef.</dd> 
<dt><b>generate_manager_class_name CLASS [, CM]</b></dt> 
<dd>Given the name of a Rose::DB::Object-derived class, returns a class name for a Rose::DB::Object::Manager-derived class to manage such objects. The default implementation calls the auto_manager_class_name method on the convention manager object passed as the optional CM argument, or returned from the convention_manager method if a CM argument is not passed.</dd> 
<dt><b>include_tables [ REGEX | ARRAYREF ]</b></dt> 
<dd>Get or set a regular expression or reference to an array of table names to include. Table names that do not match REGEX or are not contained in ARRAYREF will be skipped by default during calls to the make_classes method. Tables without primary keys are automatically (and always) skipped. <p>Table names are compared to REGEX and the names in ARRAYREF in a case-insensitive manner. To override this in the case of the REGEX, add &quot;(?-i)&quot; to the front of the REGEX. Otherwise, use the filter_tables method instead.</p> </dd> 
<dt><b>include_predicated_unique_indexes BOOL</b></dt> 
<dd>Get or set a boolean value that will be assigned to the include_predicated_unique_indexes attribute of the Rose::DB::Object::Metadata object for each class created by the make_classes method. The default value is false.</dd> 
<dt><b>include_views BOOL</b></dt> 
<dd>If true, database views will also be processed by default during calls to the make_classes method. Defaults to false.</dd> 
<dt><b>make_classes [PARAMS]</b></dt> 
<dd>Automatically create Rose::DB::Object and (optionally) Rose::DB::Object::Manager subclasses for some or all of the tables in a database. The class creation process is controlled by the loader object's attributes. Optional name/value pairs passed to this method may override some of those values. Valid PARAMS are:</dd>
</dl> <dl> 
<dt><b>db [DB]</b></dt> 
<dd>The Rose::DB-derived object used to connect to the database. This object will also be used as the prototype for the db object used by each Rose::DB::Object subclass created by this call to make_classes. Defaults to the value of the loader object's db attribute.</dd> 
<dt><b>db_class [CLASS]</b></dt> 
<dd>The name of the Rose::DB-derived class used to construct a db object if one has not been set via the parameter or object attribute of the same name. Defaults to the value of the loader object's db_class attribute.</dd> 
<dt><b>include_tables [ REGEX | ARRAYREF ]</b></dt> 
<dd>Table names that do not match REGEX or are not contained in ARRAYREF will be skipped. Defaults to the value of the loader object's include_tables attribute. Tables without primary keys are automatically (and always) skipped. <p>Table names are compared to REGEX and the names in ARRAYREF in a case-insensitive manner. To override this in the case of the REGEX, add &quot;(?-i)&quot; to the front of the REGEX. Otherwise, use the &quot;filter_tables&quot; parameter instead.</p> </dd> 
<dt><b>exclude_tables [ REGEX | ARRAYREF ]</b></dt> 
<dd>Table names that match REGEX or are contained in ARRAYREF will be skipped. Defaults to the value of the loader object's exclude_tables attribute. Tables without primary keys are automatically (and always) skipped. <p>Table names are compared to REGEX and the names in ARRAYREF in a case-insensitive manner. To override this in the case of the REGEX, add &quot;(?-i)&quot; to the front of the REGEX. Otherwise, use the &quot;filter_tables&quot; parameter instead.</p> </dd> 
<dt><b>filter_tables CODEREF</b></dt> 
<dd>A reference to a subroutine that takes a single table name argument and returns true if the table should be processed, false if it should be skipped. The $_ variable will also be set to the table name before the call. This parameter cannot be combined with the &quot;exclude_tables&quot; or &quot;include_tables&quot; options. <p>Defaults to the value of the loader object's filter_tables attribute, provided that both the &quot;exclude_tables&quot; and &quot;include_tables&quot; values are undefined. Tables without primary keys are automatically skipped.</p> </dd> 
<dt><b>force_lowercase BOOL</b></dt> 
<dd>A boolean value that indicates whether or not metadata entity names should be forced to lowercase even when the related entity is uppercase or mixed case. (&quot;Metadata entities&quot; are thing like columns, relationships, and foreign keys.) <p>If this parameter is omitted and if the loader object's force_lowercase attribute is not defined, then the value is chosen based on the database currently being examined. If the database is Oracle, then it defaults to true. Otherwise, it defaults to false.</p> <p>The final value is propagated to the convention manager attribute of the same name.</p> </dd> 
<dt><b>include_predicated_unique_indexes BOOL</b></dt> 
<dd>This value will be assigned to the include_predicated_unique_indexes attribute of the Rose::DB::Object::Metadata object for each class created by this method. Defaults to the value of the loader object's include_predicated_unique_indexes attribute.</dd> 
<dt><b>include_views BOOL</b></dt> 
<dd>If true, database views will also be processed. Defaults to the value of the loader object's include_views attribute.</dd> 
<dt><b>post_init_hook [ CODEREF | ARRAYREF ]</b></dt> 
<dd>A reference to a subroutine or a reference to an array of code references that will be called just after each Rose::DB::Object-derived class is initialized. Each referenced subroutine will be passed the class's metadata object plus any arguments to the initialize method. Defaults to the value of the loader object's post_init_hook attribute.</dd> 
<dt><b>pre_init_hook [ CODEREF | ARRAYREF ]</b></dt> 
<dd>A reference to a subroutine or a reference to an array of code references that will be called just before each Rose::DB::Object-derived class is initialized. Each referenced subroutine will be passed the class's metadata object plus any arguments to the initialize method. Defaults to the value of the loader object's pre_init_hook attribute.</dd> 
<dt><b>require_primary_key BOOL</b></dt> 
<dd>If true, then any table that does not have a primary key will be skipped. Defaults to the value of the loader object's require_primary_key attribute. Note that a Rose::DB::Object-derived class based on a table with no primary key will not function correctly in all circumstances. Use this feature at your own risk.</dd> 
<dt><b>warn_on_missing_pk BOOL</b></dt> 
<dd>This is an alias for the &quot;warn_on_missing_primary_key&quot; parameter.</dd> 
<dt><b>warn_on_missing_primary_key BOOL</b></dt> 
<dd>If true, then any table that does not have a primary key will trigger a warning. <p>If &quot;require_primary_key&quot; is false and the loader object's warn_on_missing_primary_key attribute is undefined, or if the &quot;warn_on_missing_primary_key&quot; parameter is set to an undefined value or is not passed to the make_classes call at all, then &quot;warn_on_missing_primary_key&quot; is set to false. Otherwise, it defaults to the value of the loader object's warn_on_missing_primary_key attribute. Note that a Rose::DB::Object-derived class based on a table with no primary key will not function correctly in all circumstances.</p> <p>These complicated defaults are intended to honor the intentions of the &quot;require_primary_key&quot; attribute/parameter. If not requiring primary keys and no explicit decision has been made about whether to warn about missing primary keys, either in the parameters to the make_classes call or in the loader object itself, then we don't warn about missing primary keys. The idea is that not requiring primary keys is a strong indication that their absence is not worth a warning.</p> </dd> 
<dt><b>with_foreign_keys BOOL</b></dt> 
<dd>If true, set up foreign key metadata for each Rose::DB::Object-derived. Defaults to the value of the loader object's with_foreign_keys attribute.</dd> 
<dt><b>with_managers BOOL</b></dt> 
<dd>If true, create Rose::DB::Object::Manager-derived manager classes for each Rose::DB::Object subclass. Defaults to the value of the loader object's with_managers attribute. <p>The manager class name is determined by passing the Rose::DB::Object-derived class name to the generate_manager_class_name method.</p> <p>The Rose::DB::Object subclass's metadata object's make_manager_class method will be used to create the manager class. It will be passed the return value of the convention manager's auto_manager_base_name method as an argument.</p> </dd> 
<dt><b>with_relationships [ BOOL | ARRAYREF ]</b></dt> 
<dd>A boolean value or a reference to an array of relationship type names. If set to a simple boolean value, then all types of relationships will be considered when making classes. If set to a list of relationship type names, then only relationships of those types will be considered. Defaults to the value of the loader object's with_relationships attribute.</dd> 
<dt><b>with_unique_keys BOOL</b></dt> 
<dd>If true, set up unique key metadata for each Rose::DB::Object-derived. Defaults to the value of the loader object's with_unique_keys attribute.</dd>
</dl> <p>Any remaining name/value parameters will be passed on to the call to auto_initialize used to set up each class. For example, to ask the loader not to create any relationships, pass the &quot;with_relationships&quot; parameter with a false value.</p>

<pre>    $loader-&gt;make_classes(with_relationships =&gt; 0);
</pre>
<p>This parameter will be passed on to the auto_initialize method, which, in turn, will pass the parameter on to its own call to the auto_init_relationships method. See the Rose::DB::Object::Metadata documentation for more information on these methods.</p>
<p>Each Rose::DB::Object subclass will be created according to the &quot;best practices&quot; described in the Rose::DB::Object::Tutorial. If a base class is not provided, one (with a dynamically generated name) will be created automatically. The same goes for the db object. If one is not set, then a new (again, dynamically named) subclass of Rose::DB, with its own private data source registry, will be created automatically.</p>
<p>This method returns a list (in list context) or a reference to an array (in scalar context) of the names of all the classes that were created. (This list will include manager class names as well, if any were created.)</p> <dl> 
<dt><b>make_modules [PARAMS]</b></dt> 
<dd>Automatically create Rose::DB::Object and (optionally) Rose::DB::Object::Manager subclasses for some or all of the tables in a database, then create Perl module (*.pm) files for each class. <p>This method calls make_classes to make the actual classes.</p> <p><b>Note:</b> If you are trying to regenerate a set of module files that already exist in the target &quot;module_dir&quot;, please make sure that this &quot;module_dir&quot; is <i>not</i> in your @INC path. (That is, make sure it is not in the set of paths that perl will search when looking for module files in response to a &quot;use&quot; or &quot;require&quot; statement.) More generally, you must make sure that existing versions of the modules you are attempting to generate are not in your @INC path.</p> <p>(If you do not do this, when make_classes makes a class and looks for a related class, it will find and load the previously generated &quot;.pm&quot; file, which will then cause make_classes to skip that class later when it sees that it already exists in memory. And if make_classes skips it, make_modules will never see it and therefore will never regenerate the &quot;.pm&quot; file.)</p> <p>This method takes all of the same parameters as make_classes, with several additions:</p> </dd>
</dl> <dl> 
<dt><b>module_dir DIR</b></dt> 
<dd>The path to the directory where the Perl module files will be created. For example, given a DIR of &quot;/home/john/lib&quot;, the Perl module file for the class &quot;My::DB::Object&quot; would be located at &quot;/home/john/lib/My/DB/Object.pm&quot;. <p>Defaults to the value of the loader object's module_dir attribute. If the module_dir attribute is also undefined, then the current working directory (as determined by a call to <b>cwd()</b>) is used instead.</p> </dd> 
<dt><b>module_preamble [ SCALAR | CODE ]</b></dt> 
<dd>If defined as a scalar, inserts the contents of the variable into the auto-generated file before any of the auto-generated class information. If provided as a code ref, calls the indicated function, passing the metadata object as a parameter. (The metadata object that belongs to the &quot;object_class&quot; and the Rose::DB::Object::Manager-derived class name are passed if the module is a Rose::DB::Object::Manager-derived class.) The returned value of the function is inserted as the preamble text. <p>Defaults to the value of the loader object's module_preamble attribute.</p> </dd> 
<dt><b>module_postamble [ SCALAR | CODE ]</b></dt> 
<dd>If defined as a scalar, inserts the contents of the variable into the auto-generated file after any of the auto-generated class information. If provided as a code ref, calls the indicated function, passing the metadata object as a parameter. (The metadata object that belongs to the &quot;object_class&quot; and the Rose::DB::Object::Manager-derived class name are passed if the module is a Rose::DB::Object::Manager-derived class.) The returned value of the function is inserted as the postamble text. <p>Defaults to the value of the loader object's module_postamble attribute.</p> </dd>
</dl> 
<dl> 
<dt><b>module_dir [DIR]</b></dt> 
<dd>Get or set the path to the directory where make_modules will create its Perl modules files. For example, given a DIR of &quot;/home/john/lib&quot;, make_modules would create the file &quot;/home/john/lib/My/DB/Object.pm&quot; for the class &quot;My::DB::Object&quot;.</dd> 
<dt><b>module_preamble [ SCALAR | CODE ]</b></dt> 
<dd>If defined as a scalar, inserts the contents of the variable into the auto-generated file before any of the auto-generated class information. If provided as a code ref, calls the indicated function, passing the metadata object as a parameter. (The metadata object that belongs to the &quot;object_class&quot; and the Rose::DB::Object::Manager-derived class name are passed if the module is a Rose::DB::Object::Manager-derived class.) The returned value of the function is inserted as the preamble text.</dd> 
<dt><b>module_postamble [ SCALAR | CODE ]</b></dt> 
<dd>If defined as a scalar, inserts the contents of the variable into the auto-generated file after any of the auto-generated class information. If provided as a code ref, calls the indicated function, passing the metadata object as a parameter. (The metadata object that belongs to the &quot;object_class&quot; and the Rose::DB::Object::Manager-derived class name are passed if the module is a Rose::DB::Object::Manager-derived class.) The returned value of the function is inserted as the postamble text.</dd> 
<dt><b>pre_init_hook [CODE]</b></dt> 
<dd>Get or set a reference to a subroutine to be called just before each Rose::DB::Object-derived class is initializeed within the make_classes method. The subroutine will be passed the class's metdata object as an argument.</dd> 
<dt><b>require_primary_key BOOL</b></dt> 
<dd>Get or set a boolean value that determines whether or not the make_classes method will skip any table that does not have a primary key will be skipped. Defaults to true. <p>Note that a Rose::DB::Object-derived class based on a table with no primary key will not function correctly in all circumstances. Use this feature at your own risk.</p> </dd> 
<dt><b>warn_on_missing_pk BOOL</b></dt> 
<dd>This is an alias for the warn_on_missing_primary_key method.</dd> 
<dt><b>warn_on_missing_primary_key BOOL</b></dt> 
<dd>Get or set a boolean value that determines whether or not the make_classes method will emit a warning when it encounters a table that does not have a primary key. Defaults to undefined.</dd> 
<dt><b>with_foreign_keys BOOL</b></dt> 
<dd>If true, the make_classes method will set up foreign key metadata for each Rose::DB::Object-derived class it creates. Defaults to true.</dd> 
<dt><b>with_managers [BOOL]</b></dt> 
<dd>If true, the make_classes method will create Rose::DB::Object::Manager-derived manager classes for each Rose::DB::Object subclass by default. Defaults to true. <p>The manager class name is determined by passing the Rose::DB::Object-derived class name to the generate_manager_class_name method.</p> <p>The Rose::DB::Object subclass's metadata object's make_manager_class method will be used to create the manager class. It will be passed the return value of the convention manager's auto_manager_base_name method as an argument.</p> </dd> 
<dt><b>with_relationships [ BOOL | ARRAYREF ]</b></dt> 
<dd>A boolean value or a reference to an array of relationship type names. If set to a simple boolean value, then the make_classes method will consider all types of relationships when making classes. If set to a list of relationship type names, then only relationships of those types will be considered by make_classes. Defaults to true.</dd> 
<dt><b>with_unique_keys BOOL</b></dt> 
<dd>If true, the make_classes method will set up unique key metadata for each Rose::DB::Object-derived class it creates. Defaults to true.</dd> 
<dt><b>manager_base_class CLASS</b></dt> 
<dd>This is an alias for the manager_base_classes method.</dd> 
<dt><b>manager_base_classes [ CLASS | ARRAYREF ]</b></dt> 
<dd>Get or set the list of base classes to use for the Rose::DB::Object::Manager subclasses created by the make_classes method. The argument may be a class name or a reference to an array of class names. At least one of the classes should inherit from Rose::DB::Object::Manager. <p>Returns a list (in list context) or reference to an array (in scalar context) of base class names. Defaults to Rose::DB::Object::Manager.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
