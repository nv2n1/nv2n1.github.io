---
title: "Rose::DB::Object::Metadata(3)"
name: "rose-db-object-metadata"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata/"
description: "Rose::DB::Object::Metadata – Database object metadata."
---

<p>Rose::DB::Object::Metadata – Database object metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata;
  $meta = Rose::DB::Object::Metadata-&gt;new(class =&gt; 'Product');
  # ...or...
  $meta = Rose::DB::Object::Metadata-&gt;for_class('Product');
  #
  # Auto-initialization
  #
  $meta-&gt;table('products'); # optional if class name ends with "::Product"
  $meta-&gt;auto_initialize;
  #
  # ...or manual setup
  #
  $meta-&gt;setup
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
      date_created  =&gt; { type =&gt; 'timestamp', default =&gt; 'now' },  
      last_modified =&gt; { type =&gt; 'timestamp', default =&gt; 'now' },
    ],
    unique_key =&gt; 'name',
    foreign_keys =&gt;
    [
      category =&gt;
      {
        class       =&gt; 'Category',
        key_columns =&gt;
        {
          category_id =&gt; 'id',
        }
      },
    ],
    relationships =&gt;
    [
      prices =&gt;
      {
        type       =&gt; 'one to many',
        class      =&gt; 'Price',
        column_map =&gt; { id =&gt; 'id_product' },
      },
    ],
  );
  #
  # ...or even more verbose manual setup (old-style, not recommended)
  #
  $meta-&gt;table('products');
  $meta-&gt;columns
  (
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
    date_created  =&gt; { type =&gt; 'timestamp', default =&gt; 'now' },  
    last_modified =&gt; { type =&gt; 'timestamp', default =&gt; 'now' },
  );
  $meta-&gt;unique_key('name');
  $meta-&gt;foreign_keys
  (
    category =&gt;
    {
      class       =&gt; 'Category',
      key_columns =&gt;
      {
        category_id =&gt; 'id',
      }
    },
  );
  $meta-&gt;relationships
  (
    prices =&gt;
    {
      type       =&gt; 'one to many',
      class      =&gt; 'Price',
      column_map =&gt; { id =&gt; 'id_product' },
    },
  );
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::Metadata objects store information about a single table in a database: the name of the table, the names and types of columns, any foreign or unique keys, etc. These metadata objects are also responsible for supplying information to, and creating object methods for, the Rose::DB::Object-derived objects to which they belong.</p>
<p>Rose::DB::Object::Metadata objects also store information about the Rose::DB::Objects that front the database tables they describe. What might normally be thought of as &quot;class data&quot; for the Rose::DB::Object is stored in the metadata object instead, in order to keep the method namespace of the Rose::DB::Object-derived class uncluttered.</p>
<p>Rose::DB::Object::Metadata objects are per-class singletons; there is one Rose::DB::Object::Metadata object for each Rose::DB::Object-derived class. Metadata objects are almost never explicitly instantiated. Rather, there are automatically created and accessed through Rose::DB::Object-derived objects' meta method.</p>
<p>Once created, metadata objects can be populated manually or automatically. Both techniques are shown in the synopsis above. The automatic mode works by asking the database itself for the information. There are some caveats to this approach. See the auto-initialization section for more information.</p>
<p>Rose::DB::Object::Metadata objects contain three categories of objects that are responsible for creating object methods in Rose::DB::Object-derived classes: columns, foreign keys, and relationships.</p>
<p>Column objects are subclasses of Rose::DB::Object::Metadata::Column. They are intended to store as much information as possible about each column. The particular class of the column object created for a database column is determined by a mapping table. The column class, in turn, is responsible for creating the accessor/mutator method(s) for the column. When it creates these methods, the column class can use (or ignore) any information stored in the column object.</p>
<p>Foreign key objects are of the class Rose::DB::Object::Metadata::ForeignKey. They store information about columns that refer to columns in other tables that are fronted by their own Rose::DB::Object-derived classes. A foreign key object is responsible for creating accessor method(s) to fetch the foreign object from the foreign table.</p>
<p>Relationship objects are subclasses of Rose::DB::Object::Metadata::Relationship. They store information about a table's relationship to other tables that are fronted by their own Rose::DB::Object-derived classes. The particular class of the relationship object created for each relationship is determined by a mapping table. A relationship object is responsible for creating accessor method(s) to fetch the foreign objects from the foreign table.</p> <h2>AUTO-INITIALIZATION</h2>
<p>Manual population of metadata objects can be tedious and repetitive. Nearly all of the information stored in a Rose::DB::Object::Metadata object exists in the database in some form. It's reasonable to consider simply extracting this information from the database itself, rather than entering it all manually. This automatic metadata extraction and subsequent Rose::DB::Object::Metadata object population is called &quot;auto-initialization.&quot;</p>
<p>The example of auto-initialization in the synopsis above is the most succinct variant:</p>

<pre>    $meta-&gt;auto_initialize;
</pre>
<p>As you can read in the documentation for the auto_initialize method, that's shorthand for individually auto-initializing each part of the metadata object: columns, the primary key, unique keys, and foreign keys. But this brevity comes at a price. There are many caveats to auto-initialization.</p> <h3>Caveats</h3>
<p><i>Start-Up Cost</i></p>
<p>In order to retrieve the information required for auto-initialization, a database connection must be opened and queries must be run. Sometimes these queries include complex joins. All of these queries must be successfully completed before the Rose::DB::Object-derived objects that the Rose::DB::Object::Metadata is associated with can be used.</p>
<p>In an environment like mod_perl, server start-up time is precisely when you want to do any expensive operations. But in a command-line script or other short-lived process, the overhead of auto-initializing many metadata objects may become prohibitive.</p>
<p>Also, don't forget that auto-initialization requires a database connection. Rose::DB::Object-derived objects can sometimes be useful even without a database connection (e.g., to temporarily store information that will never go into the database, or to synthesize data using object methods that have no corresponding database column). When using auto-initialization, this is not possible because the Rose::DB::Object-derived class won't even load if auto-initialization fails because it could not connect to the database.</p>
<p><i>Detail</i></p>
<p>First, auto-initialization cannot generate information that exists only in the mind of the programmer. The most common example is a relationship between two database tables that is either ambiguous or totally unexpressed by the database itself.</p>
<p>For example, if a foreign key constraint does not exist, the relationship between rows in two different tables cannot be extracted from the database, and therefore cannot be auto-initialized.</p>
<p>Even within the realm of information that, by all rights, should be available in the database, there are limitations. Although there is a handy DBI API for extracting metadata from databases, unfortunately, very few DBI drivers support it fully. Some don't support it at all. In almost all cases, some manual work is required to (often painfully) extract information from the database's &quot;system tables&quot; or &quot;catalog.&quot;</p>
<p>More troublingly, databases do not always provide all the metadata that a human could extract from the series of SQL statement that created the table in the first place. Sometimes, the information just isn't in the database to be extracted, having been lost in the process of table creation. Here's just one example. Consider this MySQL table definition:</p>

<pre>    CREATE TABLE mytable
    (
      id    INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
      code  CHAR(6),
      flag  BOOLEAN NOT NULL DEFAULT 1,
      bits  BIT(5) NOT NULL DEFAULT '00101',
      name  VARCHAR(64)
    );
</pre>
<p>Now look at the metadata that MySQL 4 stores internally for this table:</p>

<pre>    mysql&gt; describe mytable;
    +-------+------------------+------+-----+---------+----------------+
    | Field | Type             | Null | Key | Default | Extra          |
    +-------+------------------+------+-----+---------+----------------+
    | id    | int(10) unsigned |      | PRI | NULL    | auto_increment |
    | code  | varchar(6)       | YES  |     | NULL    |                |
    | flag  | tinyint(1)       |      |     | 1       |                |
    | bits  | tinyint(1)       |      |     | 101     |                |
    | name  | varchar(64)      | YES  |     | NULL    |                |
    +-------+------------------+------+-----+---------+----------------+
</pre>
<p>Note the following divergences from the &quot;CREATE TABLE&quot; statement.</p>
<ul> <li><b>The &quot;code&quot; column has changed from CHAR(6) to VARCHAR(6).</b> This is troublesome if you want the traditional semantics of a CHAR type, namely the padding with spaces of values that are less than the column length.</li> <li><b>The &quot;flag&quot; column has changed from BOOLEAN to TINYINT(1).</b> The default accessor method created for boolean columns has value coercion and formatting properties that are important to this data type. The default accessor created for integer columns lacks these constraints. The metadata object has no way of knowing that &quot;flag&quot; was supposed to be a boolean column, and thus makes the wrong kind of accessor method. It is thus possible to store, say, a value of &quot;7&quot; in the &quot;flag&quot; column. Oops.</li> <li><b>The &quot;bits&quot; column has changed from BIT(5) to TINYINT(1).</b> As in the case of the &quot;flag&quot; column above, this type change prevents the correct accessor method from being created. The default bitfield accessor method auto-inflates column values into Bit::Vector objects, which provide convenient methods for bit manipulation. The default accessor created for integer columns does no such thing.</li>
</ul>
<p>Remember that the auto-initialization process can only consider the metadata actually stored in the database. It has no access to the original &quot;create table&quot; statement. Thus, the semantics implied by the original table definition are effectively lost.</p>
<p>Again, this is just one example of the kind of detail that can be lost in the process of converting your table definition into metadata that is stored in the database. Admittedly, MySQL is perhaps the worst case-scenario, having a well-deserved reputation for disregarding the wishes of table definitions. (The use of implicit default values for &quot;NOT NULL&quot; columns is yet another example.)</p>
<p>Thankfully, there is a solution to this dilemma. Remember that auto-initialization is actually a multi-step process hiding behind that single call to the auto_initialize method. To correct the sins of the database, simply break the auto-initialization process into its components. For example, here's how to correctly auto-initialize the &quot;mytable&quot; example above:</p>

<pre>    # Make a first pass at column setup
    $meta-&gt;auto_init_columns;
    # Account for inaccuracies in DBD::mysql's column info by
    # replacing incorrect column definitions with new ones.
    # Fix CHAR(6) column that shows up as VARCHAR(6) 
    $meta-&gt;column(code =&gt; { type =&gt; 'char', length =&gt; 6 });
    # Fix BIT(5) column that shows up as TINYINT(1)
    $meta-&gt;column(bits =&gt; { type =&gt; 'bits', bits =&gt; 5, default =&gt; 101 });
    # Fix BOOLEAN column that shows up as TINYINT(1)
    $meta-&gt;column(flag =&gt; { type =&gt; 'boolean', default =&gt; 1 });
    # Do everything else
    $meta-&gt;auto_initialize;
</pre>
<p>Note that auto_initialize was called at the end. Without the &quot;replace_existing&quot; parameter, this call will preserve any existing metadata, rather than overwriting it, so our &quot;corrections&quot; are safe.</p>
<p><i>Maintenance</i></p>
<p>The price of auto-initialization is eternal vigilance. &quot;What does that mean? Isn't auto-initialization supposed to save time and effort?&quot; Well, yes, but at a cost. In addition to the caveats described above, consider what happens when a table definition changes.</p>
<p>&quot;Ah ha!&quot; you say, &quot;My existing class will automatically pick up the changes the next time it's loaded! Auto-initialization at its finest!&quot; But is it? What if you added a &quot;NOT NULL&quot; column with no default value? Yes, your existing auto-initialized class will pick up the change, but your existing code will no longer be able to save one these objects. Or what if you're using MySQL and your newly added column is one of the types described above that requires manual tweaking in order to get the desired semantics. Will you always remember to make this change?</p>
<p>Auto-initialization is not a panacea. Every time you make a change to your database schema, you must also revisit each affected Rose::DB::Object-derived class to at least consider whether or not the metadata needs to be corrected or updated.</p>
<p>The trade-off may be well worth it, but it's still something to think about. There is, however, a hybrid solution that might be even better. Continue on to the next section to learn more.</p> <h3>Code Generation</h3>
<p>As described in the section above, auto-initializing metadata at runtime by querying the database has many caveats. An alternate approach is to query the database for metadata just once, and then generate the equivalent Perl code which can be pasted directly into the class definition in place of the call to auto_initialize.</p>
<p>Like the auto-initialization process itself, perl code generation has a convenient wrapper method as well as separate methods for the individual parts. All of the perl code generation methods begin with &quot;perl_&quot;, and they support some rudimentary code formatting options to help the code conform to you preferred style. Examples can be found with the documentation for each perl_* method.</p>
<p>This hybrid approach to metadata population strikes a good balance between upfront effort and ongoing maintenance. Auto-generating the Perl code for the initial class definition saves a lot of tedious typing. From that point on, manually correcting and maintaining the definition is a small price to pay for the decreased start-up cost, the ability to use the class in the absence of a database connection, and the piece of mind that comes from knowing that your class is stable, and won't change behind your back in response to an &quot;action at a distance&quot; (i.e., a database schema update).</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>auto_prime_caches [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not the prime_caches method will be called from within the initialize method. The default is true if the &quot;MOD_PERL&quot; environment variable ($ENV{'MOD_PERL'}) is set to a true value, false otherwise.</dd> 
<dt><b>clear_all_dbs</b></dt> 
<dd>Clears the db attribute of the metadata object for each registered class.</dd> 
<dt><b>column_type_class TYPE [, CLASS]</b></dt> 
<dd>Given the column type string TYPE, return the name of the Rose::DB::Object::Metadata::Column-derived class used to store metadata and create the accessor method(s) for columns of that type. If a CLASS is passed, the column type TYPE is mapped to CLASS. In both cases, the TYPE argument is automatically converted to lowercase.</dd> 
<dt><b>column_type_classes [MAP]</b></dt> 
<dd>Get or set the hash that maps column type strings to the names of the Rose::DB::Object::Metadata::Column-derived classes used to store metadata and create accessor method(s) for columns of that type. <p>This hash is class data. If you want to modify it, I suggest making your own subclass of Rose::DB::Object::Metadata and then setting that as the meta_class of your Rose::DB::Object subclass.</p> <p>If passed MAP (a list of type/class pairs or a reference to a hash of the same) then MAP replaces the current column type mapping. Returns a list of type/class pairs (in list context) or a reference to the hash of type/class mappings (in scalar context).</p> <p>The default mapping of type names to class names is:</p>  <pre>  scalar    =&gt; Rose::DB::Object::Metadata::Column::Scalar
  char      =&gt; Rose::DB::Object::Metadata::Column::Character
  character =&gt; Rose::DB::Object::Metadata::Column::Character
  varchar   =&gt; Rose::DB::Object::Metadata::Column::Varchar
  varchar2  =&gt; Rose::DB::Object::Metadata::Column::Varchar
  nvarchar  =&gt; Rose::DB::Object::Metadata::Column::Varchar
  nvarchar2 =&gt; Rose::DB::Object::Metadata::Column::Varchar
  string    =&gt; Rose::DB::Object::Metadata::Column::Varchar
  text      =&gt; Rose::DB::Object::Metadata::Column::Text
  blob      =&gt; Rose::DB::Object::Metadata::Column::Blob
  bytea     =&gt; Rose::DB::Object::Metadata::Column::Pg::Bytea
  bits      =&gt; Rose::DB::Object::Metadata::Column::Bitfield
  bitfield  =&gt; Rose::DB::Object::Metadata::Column::Bitfield
  bool      =&gt; Rose::DB::Object::Metadata::Column::Boolean
  boolean   =&gt; Rose::DB::Object::Metadata::Column::Boolean
  int       =&gt; Rose::DB::Object::Metadata::Column::Integer
  integer   =&gt; Rose::DB::Object::Metadata::Column::Integer
  tinyint   =&gt; Rose::DB::Object::Metadata::Column::Integer
  smallint  =&gt; Rose::DB::Object::Metadata::Column::Integer
  mediumint =&gt; Rose::DB::Object::Metadata::Column::Integer
  bigint    =&gt; Rose::DB::Object::Metadata::Column::BigInt
  
  serial    =&gt; Rose::DB::Object::Metadata::Column::Serial
  bigserial =&gt; Rose::DB::Object::Metadata::Column::BigSerial
  enum      =&gt; Rose::DB::Object::Metadata::Column::Enum
  num       =&gt; Rose::DB::Object::Metadata::Column::Numeric
  numeric   =&gt; Rose::DB::Object::Metadata::Column::Numeric
  decimal   =&gt; Rose::DB::Object::Metadata::Column::Numeric
  float     =&gt; Rose::DB::Object::Metadata::Column::Float
  float8    =&gt; Rose::DB::Object::Metadata::Column::DoublePrecision
  'double precision' =&gt;
    Rose::DB::Object::Metadata::Column::DoublePrecision
  time      =&gt; Rose::DB::Object::Metadata::Column::Time
  interval  =&gt; Rose::DB::Object::Metadata::Column::Interval
  date      =&gt; Rose::DB::Object::Metadata::Column::Date
  datetime  =&gt; Rose::DB::Object::Metadata::Column::Datetime
  timestamp =&gt; Rose::DB::Object::Metadata::Column::Timestamp
  timestamptz =&gt;
    Rose::DB::Object::Metadata::Column::TimestampWithTimeZone
  'timestamp with time zone' =&gt;
    Rose::DB::Object::Metadata::Column::TimestampWithTimeZone
  'datetime year to fraction' =&gt; 
    Rose::DB::Object::Metadata::Column::DatetimeYearToFraction
  'datetime year to fraction(1)' =&gt;
    Rose::DB::Object::Metadata::Column::DatetimeYearToFraction1
  'datetime year to fraction(2)' =&gt;
    Rose::DB::Object::Metadata::Column::DatetimeYearToFraction2
  'datetime year to fraction(3)' =&gt;
    Rose::DB::Object::Metadata::Column::DatetimeYearToFraction3
  'datetime year to fraction(4)' =&gt;
    Rose::DB::Object::Metadata::Column::DatetimeYearToFraction4
  'datetime year to fraction(5)' =&gt;
    Rose::DB::Object::Metadata::Column::DatetimeYearToFraction5
  'timestamp with time zone' =&gt;
    Rose::DB::Object::Metadata::Column::Timestamp
  'timestamp without time zone' =&gt;
    Rose::DB::Object::Metadata::Column::Timestamp
  'datetime year to second' =&gt;
    Rose::DB::Object::Metadata::Column::DatetimeYearToSecond
  'datetime year to minute' =&gt;
    Rose::DB::Object::Metadata::Column::DatetimeYearToMinute
  'datetime year to month' =&gt;
    Rose::DB::Object::Metadata::Column::DatetimeYearToMonth
  'epoch'       =&gt; Rose::DB::Object::Metadata::Column::Epoch
  'epoch hires' =&gt; Rose::DB::Object::Metadata::Column::Epoch::HiRes
  array     =&gt; Rose::DB::Object::Metadata::Column::Array
  set       =&gt; Rose::DB::Object::Metadata::Column::Set
  chkpass   =&gt; Rose::DB::Object::Metadata::Column::Pg::Chkpass
    </pre> </dd> 
<dt><b>column_type_names</b></dt> 
<dd>Returns the list (in list context) or reference to an array (in scalar context) of registered column type names.</dd> 
<dt><b>convention_manager_class NAME [, CLASS]</b></dt> 
<dd>Given the string NAME, return the name of the Rose::DB::Object::ConventionManager-derived class mapped to that name. <p>If a CLASS is passed, then NAME is mapped to CLASS.</p> </dd> 
<dt><b>convention_manager_classes [MAP]</b></dt> 
<dd>Get or set the hash that maps names to Rose::DB::Object::ConventionManager-derived class names. <p>This hash is class data. If you want to modify it, I suggest making your own subclass of Rose::DB::Object::Metadata and then setting that as the meta_class of your Rose::DB::Object subclass.</p> <p>If passed MAP (a list of name/class pairs or a reference to a hash of the same) then MAP replaces the current mapping. Returns a list of name/class pairs (in list context) or a reference to the hash of name/class mappings (in scalar context).</p> <p>The default mapping of names to classes is:</p>  <pre>  default =&gt; Rose::DB::Object::ConventionManager
  null    =&gt; Rose::DB::Object::ConventionManager::Null
    </pre> </dd> 
<dt><b>dbi_prepare_cached [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not the Rose::DB::Object-derived class will use DBI's prepare_cached method by default (instead of the prepare method) when loading, saving, and deleting objects. The default value is true.</dd> 
<dt><b>default_column_undef_overrides_default [BOOL]</b></dt> 
<dd>Get or set the default value of the column_undef_overrides_default attribute. Defaults to undef.</dd> 
<dt><b>default_manager_base_class [CLASS]</b></dt> 
<dd>Get or set the default name of the base class used by this metadata class when generating a manager classes. The default value is &quot;Rose::DB::Object::Manager&quot;. See the default_manager_base_class() object method to override this value for a specific metadata object.</dd> 
<dt><b>for_class CLASS</b></dt> 
<dd>Returns (or creates, if needed) the single Rose::DB::Object::Metadata object associated with CLASS, where CLASS is the name of a Rose::DB::Object-derived class.</dd> 
<dt><b>init_column_name_to_method_name_mapper</b></dt> 
<dd>This class method should return a reference to a subroutine that maps column names to method names, or false if it does not want to do any custom mapping. The default implementation returns zero (0). <p>If defined, the subroutine should take four arguments: the metadata object, the column name, the column method type, and the method name that would be used if the mapper subroutine did not exist. It should return a method name.</p> </dd> 
<dt><b>prime_all_caches [PARAMS]</b></dt> 
<dd>Call prime_caches on all registered_classes, passing PARAMS to each call. PARAMS are name/value pairs. Valid parameters are:</dd>
</dl> <dl> 
<dt><b>db DB</b></dt> 
<dd>A Rose::DB-derived object used to determine which data source the cached metadata will be generated on behalf of. (Each data source has its own set of cached metadata.) This parameter is optional. If it is not passed, then the Rose::DB-derived object returned by the init_db method for each class will be used instead.</dd>
</dl> 
<dl> 
<dt><b>relationship_type_class TYPE</b></dt> 
<dd>Given the relationship type string TYPE, return the name of the Rose::DB::Object::Metadata::Relationship-derived class used to store metadata and create the accessor method(s) for relationships of that type.</dd> 
<dt><b>relationship_type_classes [MAP]</b></dt> 
<dd>Get or set the hash that maps relationship type strings to the names of the Rose::DB::Object::Metadata::Relationship-derived classes used to store metadata and create object methods fetch and/or manipulate objects from foreign tables. <p>This hash is class data. If you want to modify it, I suggest making your own subclass of Rose::DB::Object::Metadata and then setting that as the meta_class of your Rose::DB::Object subclass.</p> <p>If passed MAP (a list of type/class pairs or a reference to a hash of the same) then MAP replaces the current relationship type mapping. Returns a list of type/class pairs (in list context) or a reference to the hash of type/class mappings (in scalar context).</p> <p>The default mapping of type names to class names is:</p>  <pre>  'one to one'   =&gt; Rose::DB::Object::Metadata::Relationship::OneToOne
  'one to many'  =&gt; Rose::DB::Object::Metadata::Relationship::OneToMany
  'many to one'  =&gt; Rose::DB::Object::Metadata::Relationship::ManyToOne
  'many to many' =&gt; Rose::DB::Object::Metadata::Relationship::ManyToMany
    </pre> </dd> 
<dt><b>registered_classes</b></dt> 
<dd>Return a list (in list context) or reference to an array (in scalar context) of the names of all Rose::DB::Object-derived classes registered under this metadata class's registry_key.</dd> 
<dt><b>registry_key</b></dt> 
<dd>Returns the string used to group Rose::DB::Object-derived class names in the class registry. The default is &quot;Rose::DB::Object::Metadata&quot;.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Returns (or creates, if needed) the single Rose::DB::Object::Metadata associated with a particular Rose::DB::Object-derived class, modifying or initializing it according to PARAMS, where PARAMS are name/value pairs. <p>Any object method is a valid parameter name, but PARAMS <i>must</i> include a value for the &quot;class&quot; parameter, since that's how Rose::DB::Object::Metadata objects are mapped to their corresponding Rose::DB::Object-derived class.</p> </dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>add_column ARGS</b></dt> 
<dd>This is an alias for the add_columns method.</dd> 
<dt><b>add_columns ARGS</b></dt> 
<dd>Add the columns specified by ARGS to the list of columns for the table. Returns the list of columns added in list context, or a reference to an array of columns added in scalar context. Columns can be specified in ARGS in several ways. <p>If an argument is a subclass of Rose::DB::Object::Metadata::Column, it is added as-is.</p> <p>If an argument is a plain scalar, it is taken as the name of a scalar column. A column object of the class returned by the method call &quot;$obj-&gt;column_type_class('scalar')&quot; is constructed and then added.</p> <p>Otherwise, only name/value pairs are considered, where the name is taken as the column name and the value must be a reference to a hash.</p> <p>If the hash contains the key &quot;primary_key&quot; with a true value, then the column is marked as a primary_key_member and the column name is added to the list of primary key columns by calling the add_primary_key_column method with the column name as its argument.</p> <p>If the hash contains the key &quot;alias&quot;, then the value of that key is used as the alias for the column. This is a shorthand equivalent to explicitly calling the alias_column column method.</p> <p>If the hash contains the key &quot;temp&quot; and its value is true, then the column is actually added to the list of non-persistent columns.</p> <p>If the hash contains a key with the same name as a column trigger event type (e.g., &quot;on_set&quot;, &quot;on_load&quot;, &quot;inflate&quot;) then the value of that key must be a code reference or a reference to an array of code references, which will be added to the list of the column's triggers for the specified event type.</p> <p>If the hash contains the key &quot;methods&quot;, then its value must be a reference to an array or a reference to a hash. The auto_method_types of the column are then set to the values of the referenced array, or the keys of the referenced hash. The values of the referenced hash are used to set the method_name for their corresponding method types.</p> <p>If the hash contains the key &quot;add_methods&quot;, then its value must be a reference to an array or a reference to a hash. The values of the referenced array or the keys of the referenced hash are added to the column's auto_method_types. The values of the referenced hash are used to set the method_name for their corresponding method types.</p> <p>If the &quot;methods&quot; and &quot;add_methods&quot; keys are both set, a fatal error will occur.</p> <p>Then the column_type_class method is called with the value of the &quot;type&quot; hash key as its argument (or &quot;scalar&quot; if that key is missing), returning the name of a column class. Finally, a new column object of that class is constructed and is passed all the remaining pairs in the hash reference, along with the name and type of the column. That column object is then added to the list of columns.</p> <p>This is done until there are no more arguments to be processed, or until an argument does not conform to one of the required formats, in which case a fatal error occurs.</p> <p>Example:</p>  <pre>    $meta-&gt;add_columns
    (
      # Add a scalar column
      'name', 
      # which is roughly equivalent to:
      #
      # $class = $meta-&gt;column_type_class('scalar');
      # $col = $class-&gt;new(name =&gt; 'name');
      # (then add $col to the list of columns)
      # Add by name/hashref pair with explicit method types
      age =&gt; { type =&gt; 'int', default =&gt; 5, methods =&gt; [ 'get', 'set' ] },
      # which is roughly equivalent to:
      #
      # $class = $meta-&gt;column_type_class('int');
      # $col = $class-&gt;new(name    =&gt; 'age',
      #                    type    =&gt; 'int', 
      #                    default =&gt; 5);
      # $col-&gt;auto_method_types('get', 'set');
      # (then add $col to the list of columns)
      # Add by name/hashref pair with additional method type and name
      size =&gt; { type =&gt; 'int', add_methods =&gt; { 'set' =&gt; 'set_my_size' } },
      # which is roughly equivalent to:
      #
      # $class = $meta-&gt;column_type_class('int');
      # $col = $class-&gt;new(name    =&gt; 'size',
      #                    type    =&gt; 'int',);
      # $col-&gt;add_auto_method_types('set');
      # $col-&gt;method_name(set =&gt; 'set_my_size');
      # (then add $col to the list of columns)
      # Add a column object directly
      Rose::DB::Object::Metadata::Column::Date-&gt;new(
        name =&gt; 'start_date'),
    );
    </pre> </dd> 
<dt><b>add_nonpersistent_column ARGS</b></dt> 
<dd>This is an alias for the add_nonpersistent_columns method.</dd> 
<dt><b>add_nonpersistent_columns ARGS</b></dt> 
<dd>This method behaves like the add_columns method, except that it adds to the list of non-persistent columns. See the documentation for the nonpersistent_columns method for more information.</dd> 
<dt><b>add_foreign_keys ARGS</b></dt> 
<dd>Add foreign keys as specified by ARGS. Each foreign key must have a name that is unique among all other foreign keys in this class. <p>Foreign keys can be specified in ARGS in several ways.</p> <p>If an argument is a Rose::DB::Object::Metadata::ForeignKey object (or subclass thereof), it is added as-is.</p> <p>Otherwise, only name/value pairs are considered, where the name is taken as the foreign key name and the value must be a reference to a hash.</p> <p>If the hash contains the key &quot;methods&quot;, then its value must be a reference to an array or a reference to a hash. The auto_method_types of the foreign key are then set to the values of the referenced array, or the keys of the referenced hash. The values of the referenced hash are used to set the method_name for their corresponding method types.</p> <p>If the hash contains the key &quot;add_methods&quot;, then its value must be a reference to an array or a reference to a hash. The values of the referenced array or the keys of the referenced hash are added to the foreign key's auto_method_types. The values of the referenced hash are used to set the method_name for their corresponding method types.</p> <p>If the &quot;methods&quot; and &quot;add_methods&quot; keys are both set, a fatal error will occur.</p> <p>A new Rose::DB::Object::Metadata::ForeignKey object is constructed and is passed all the remaining pairs in the hash reference, along with the name of the foreign key as the value of the &quot;name&quot; parameter. That foreign key object is then added to the list of foreign keys.</p> <p>This is done until there are no more arguments to be processed, or until an argument does not conform to one of the required formats, in which case a fatal error occurs.</p> <p>Example:</p>  <pre>    $meta-&gt;add_foreign_keys
    (      
      # Add by name/hashref pair with explicit method type
      category =&gt; 
      {
        class       =&gt; 'Category', 
        key_columns =&gt; { category_id =&gt; 'id' },
        methods =&gt; [ 'get' ],
      },
      # which is roughly equivalent to:
      #
      # $fk = Rose::DB::Object::Metadata::ForeignKey-&gt;new(
      #         class       =&gt; 'Category', 
      #         key_columns =&gt; { category_id =&gt; 'id' },
      #         name        =&gt; 'category');
      # $fk-&gt;auto_method_types('get');
      # (then add $fk to the list of foreign keys)
      # Add by name/hashref pair with additional method type and name
      color =&gt; 
      {
        class       =&gt; 'Color', 
        key_columns =&gt; { color_id =&gt; 'id' },
        add_methods =&gt; { set =&gt; 'set_my_color' },
      },
      # which is roughly equivalent to:
      #
      # $fk = Rose::DB::Object::Metadata::ForeignKey-&gt;new(
      #         class       =&gt; 'Color', 
      #         key_columns =&gt; { color_id =&gt; 'id' },
      #         name        =&gt; 'color');
      # $fk-&gt;add_auto_method_types('set');
      # $fk-&gt;method_name(set =&gt; 'set_my_color');
      # (then add $fk to the list of foreign keys)
      # Add a foreign key object directly
      Rose::DB::Object::Metadata::ForeignKey-&gt;new(...),
    );
    </pre> <p>For each foreign key added, a corresponding relationship with the same name is added if it does not already exist. The relationship type is determined by the value of the foreign key object's relationship attribute. The default is &quot;many to one&quot;. The class of the relationship is chosen by calling relationship_type_class with the relationship type as an argument.</p> </dd> 
<dt><b>add_primary_key_column COLUMN</b></dt> 
<dd>This method is an alias for add_primary_key_columns.</dd> 
<dt><b>add_primary_key_columns COLUMNS</b></dt> 
<dd>Add COLUMNS to the list of columns that make up the primary key. COLUMNS can be a list or reference to an array of column names.</dd> 
<dt><b>add_relationship ARGS</b></dt> 
<dd>This is an alias for the add_relationships method.</dd> 
<dt><b>add_relationships ARGS</b></dt> 
<dd>Add relationships as specified by ARGS. Each relationship must have a name that is unique among all other relationships in this class. <p>Relationships can be specified in ARGS in several ways.</p> <p>If an argument is a subclass of Rose::DB::Object::Metadata::Relationship, it is added as-is.</p> <p>Otherwise, only name/value pairs are considered, where the name is taken as the relationship name and the value must be a reference to a hash.</p> <p>If the hash contains the key &quot;methods&quot;, then its value must be a reference to an array or a reference to a hash. The auto_method_types of the relationship are then set to the values of the referenced array, or the keys of the referenced hash. The values of the referenced hash are used to set the method_name for their corresponding method types.</p> <p>If the hash contains the key &quot;add_methods&quot;, then its value must be a reference to an array or a reference to a hash. The values of the referenced array or the keys of the referenced hash are added to the relationship's auto_method_types. The values of the referenced hash are used to set the method_name for their corresponding method types.</p> <p>If the &quot;methods&quot; and &quot;add_methods&quot; keys are both set, a fatal error will occur.</p> <p>Then the relationship_type_class method is called with the value of the &quot;type&quot; hash key as its argument, returning the name of a relationship class.</p> <p>Finally, a new relationship object of that class is constructed and is passed all the remaining pairs in the hash reference, along with the name and type of the relationship. That relationship object is then added to the list of relationships.</p> <p>This is done until there are no more arguments to be processed, or until an argument does not conform to one of the required formats, in which case a fatal error occurs.</p> <p>Example:</p>  <pre>    $meta-&gt;add_relationships
    (      
      # Add by name/hashref pair with explicit method type
      category =&gt; 
      {
        type       =&gt; 'many to one',
        class      =&gt; 'Category', 
        column_map =&gt; { category_id =&gt; 'id' },
        methods    =&gt; [ 'get' ],
      },
      # which is roughly equivalent to:
      #
      # $class = $meta-&gt;relationship_type_class('many to one');
      # $rel = $class-&gt;new(class      =&gt; 'Category', 
      #                    column_map =&gt; { category_id =&gt; 'id' },
      #                    name       =&gt; 'category');
      # $rel-&gt;auto_method_types('get');
      # (then add $rel to the list of relationships)
      # Add by name/hashref pair with additional method type and name
      color =&gt; 
      {
        type        =&gt; 'many to one',
        class       =&gt; 'Color', 
        column_map  =&gt; { color_id =&gt; 'id' },
        add_methods =&gt; { set =&gt; 'set_my_color' },
      },
      # which is roughly equivalent to:
      #
      # $class = $meta-&gt;relationship_type_class('many to one');
      # $rel = $class-&gt;new(class      =&gt; 'Color', 
      #                    column_map =&gt; { color_id =&gt; 'id' },
      #                    name       =&gt; 'color');
      # $rel-&gt;add_auto_method_types('set');
      # $fk-&gt;method_name(set =&gt; 'set_my_color');
      # (rel add $fk to the list of foreign keys)
      # Add a relationship object directly
      Rose::DB::Object::Metadata::Relationship::OneToOne-&gt;new(...),
    );
    </pre> </dd> 
<dt><b>add_unique_key KEY</b></dt> 
<dd>This method is an alias for add_unique_keys.</dd> 
<dt><b>add_unique_keys KEYS</b></dt> 
<dd>Add new unique keys specified by KEYS. Unique keys can be specified in KEYS in two ways. <p>If an argument is a Rose::DB::Object::Metadata::UniqueKey object (or subclass thereof), then its parent is set to the metadata object itself, and it is added.</p> <p>Otherwise, an argument must be a single column name or a reference to an array of column names that make up a unique key. A new Rose::DB::Object::Metadata::UniqueKey is created, with its parent set to the metadata object itself, and then the unique key object is added to this list of unique keys for this class.</p> </dd> 
<dt><b>alias_column NAME, ALIAS</b></dt> 
<dd>Set the alias for the column named NAME to ALIAS. It is sometimes necessary to use an alias for a column because the column name conflicts with an existing Rose::DB::Object method name. <p>For example, imagine a column named &quot;save&quot;. The Rose::DB::Object API already defines a method named save, so obviously that name can't be used for the accessor method for the &quot;save&quot; column. To solve this, make an alias:</p>  <pre>    $meta-&gt;alias_column(save =&gt; 'save_flag');
    </pre> <p>See the Rose::DB::Object documentation or call the method_name_is_reserved method to determine if a method name is reserved.</p> </dd> 
<dt><b>allow_inline_column_values [BOOL]</b></dt> 
<dd>Get or set the boolean flag that indicates whether or not the associated Rose::DB::Object-derived class should try to inline column values that DBI does not handle correctly when they are bound to placeholders using bind_columns. The default value is false. <p>Enabling this flag reduces the performance of the update and insert operations on the Rose::DB::Object-derived object. But it is sometimes necessary to enable the flag because some DBI drivers do not (or cannot) always do the right thing when binding values to placeholders in SQL statements. For example, consider the following SQL for the Informix database:</p>  <pre>    CREATE TABLE test (d DATETIME YEAR TO SECOND);
    INSERT INTO test (d) VALUES (CURRENT);
    </pre> <p>This is valid Informix SQL and will insert a row with the current date and time into the &quot;test&quot; table.</p> <p>Now consider the following attempt to do the same thing using DBI placeholders (assume the table was already created as per the CREATE TABLE statement above):</p>  <pre>    $sth = $dbh-&gt;prepare('INSERT INTO test (d) VALUES (?)');
    $sth-&gt;execute('CURRENT'); # Error!
    </pre> <p>What you'll end up with is an error like this:</p>  <pre>    DBD::Informix::st execute failed: SQL: -1262: Non-numeric 
    character in datetime or interval.
    </pre> <p>In other words, DBD::Informix has tried to quote the string &quot;CURRENT&quot;, which has special meaning to Informix only when it is not quoted.</p> <p>In order to make this work, the value &quot;CURRENT&quot; must be &quot;inlined&quot; rather than bound to a placeholder when it is the value of a &quot;DATETIME YEAR TO SECOND&quot; column in an Informix database.</p> </dd> 
<dt><b>auto_load_related_classes [BOOL]</b></dt> 
<dd>Get or set a flag that indicates whether or not classes related to this class through a foreign key or other relationship will be automatically loaded when this class is initialized. The default value is true.</dd> 
<dt><b>cached_objects_expire_in [DURATION]</b></dt> 
<dd>This method is only applicable if this metadata object is associated with a Rose::DB::Object::Cached-derived class. It simply calls the class method of the same name that belongs to the Rose::DB::Object::Cached-derived class associated with this metadata object.</dd> 
<dt><b>catalog [CATALOG]</b></dt> 
<dd>Get or set the database catalog for this class. This setting will <b>override</b> any setting in the db object. Use this method only if you know that the class will always point to a specific catalog, regardless of what the Rose::DB-derived database handle object specifies.</dd> 
<dt><b>class [CLASS]</b></dt> 
<dd>Get or set the Rose::DB::Object-derived class associated with this metadata object. This is the class where the accessor methods for each column will be created (by make_methods).</dd> 
<dt><b>class_for PARAMS</b></dt> 
<dd>Returns the name of the Rose::DB::Object-derived class associated with the &quot;catalog&quot;, &quot;schema&quot;, and &quot;table&quot; specified by the name/value paris in PARAMS. Catalog and/or schema maybe omitted if unknown or inapplicable, and the &quot;best&quot; match will be returned. Returns undef if there is no class name registered under the specified PARAMS. <p>Note: This method may also be called as a class method, but may require explicit &quot;catalog&quot; and/or &quot;schema&quot; arguments when dealing with databases that support these concepts <i>and</i> have default implicit values for them.</p> </dd> 
<dt><b>clear_object_cache</b></dt> 
<dd>This method is only applicable if this metadata object is associated with a Rose::DB::Object::Cached-derived class. It simply calls the class method of the same name that belongs to the Rose::DB::Object::Cached-derived class associated with this metadata object.</dd> 
<dt><b>column NAME [, COLUMN | HASHREF]</b></dt> 
<dd>Get or set the column named NAME. If just NAME is passed, the Rose::DB::Object::Metadata::Column-derived column object for the column of that name is returned. If no such column exists, undef is returned. <p>If both NAME and COLUMN are passed, then COLUMN must be a Rose::DB::Object::Metadata::Column-derived object. COLUMN has its name set to NAME, and is then stored as the column metadata object for NAME, replacing any existing column.</p> <p>If both NAME and HASHREF are passed, then the combination of NAME and HASHREF must form a name/value pair suitable for passing to the add_columns method. The new column specified by NAME and HASHREF replaces any existing column.</p> </dd> 
<dt><b>columns [ARGS]</b></dt> 
<dd>Get or set the full list of columns. If ARGS are passed, the column list is cleared and then ARGS are passed to the add_columns method. <p>Returns a list of column objects in list context, or a reference to an array of column objects in scalar context.</p> </dd> 
<dt><b>column_accessor_method_name NAME</b></dt> 
<dd>Returns the name of the &quot;get&quot; method for the column named NAME. This is just a shortcut for &quot;$meta-&gt;column(NAME)-&gt;accessor_method_name&quot;.</dd> 
<dt><b>column_accessor_method_names</b></dt> 
<dd>Returns a list (in list context) or a reference to the array (in scalar context) of the names of the &quot;set&quot; methods for all the columns, in the order that the columns are returned by column_names.</dd> 
<dt><b>column_aliases [MAP]</b></dt> 
<dd>Get or set the hash that maps column names to their aliases. If passed MAP (a list of name/value pairs or a reference to a hash) then MAP replaces the current alias mapping. Returns a reference to the hash that maps column names to their aliases. <p>Note that modifying this map has no effect if initialize, make_methods, or make_column_methods has already been called for the current class.</p> </dd> 
<dt><b>column_mutator_method_name NAME</b></dt> 
<dd>Returns the name of the &quot;set&quot; method for the column named NAME. This is just a shortcut for &quot;$meta-&gt;column(NAME)-&gt;mutator_method_name&quot;.</dd> 
<dt><b>column_mutator_method_names</b></dt> 
<dd>Returns a list (in list context) or a reference to the array (in scalar context) of the names of the &quot;set&quot; methods for all the columns, in the order that the columns are returned by column_names.</dd> 
<dt><b>column_names</b></dt> 
<dd>Returns a list (in list context) or a reference to an array (in scalar context) of column names.</dd> 
<dt><b>column_name_to_method_name_mapper [CODEREF]</b></dt> 
<dd>Get or set the code reference to the subroutine used to map column names to method names. If undefined, then the init_column_name_to_method_name_mapper class method is called in order to initialize it. If still undefined or false, then the &quot;default&quot; method name is used. <p>If defined, the subroutine should take four arguments: the metadata object, the column name, the column method type, and the method name that would be used if the mapper subroutine did not exist. It should return a method name.</p> </dd> 
<dt><b>column_rw_method_name NAME</b></dt> 
<dd>Returns the name of the &quot;get_set&quot; method for the column named NAME. This is just a shortcut for &quot;$meta-&gt;column(NAME)-&gt;rw_method_name&quot;.</dd> 
<dt><b>column_rw_method_names</b></dt> 
<dd>Returns a list (in list context) or a reference to the array (in scalar context) of the names of the &quot;get_set&quot; methods for all the columns, in the order that the columns are returned by column_names.</dd> 
<dt><b>column_undef_overrides_default [BOOL]</b></dt> 
<dd>Get or set a boolean value that influences the default value of the undef_overrides_default attribute for each column in this class. See the documentation for Rose::DB::Object::Metadata::Column's undef_overrides_default attribute for more information. <p>Defaults to the value returned by the default_column_undef_overrides_default class method.</p> </dd> 
<dt><b>convention_manager [ OBJECT | CLASS | NAME ]</b></dt> 
<dd>Get or set the convention manager for this class. Defaults to the return value of the init_convention_manager method. <p>If undef is passed, then a Rose::DB::Object::ConventionManager::Null object is stored instead.</p> <p>If a Rose::DB::Object::ConventionManager-derived object is passed, its meta attribute set to this metadata object and then it is used as the convention manager for this class.</p> <p>If a Rose::DB::Object::ConventionManager-derived class name is passed, a new object of that class is created with its meta attribute set to this metadata object. Then it is used as the convention manager for this class.</p> <p>If a convention manager name is passed, then the corresponding class is looked up in the convention manager class map, a new object of that class is constructed, its meta attribute set to this metadata object, and it is used as the convention manager for this class. If there is no class mapped to NAME, a fatal error will occur.</p> <p>See the Rose::DB::Object::ConventionManager documentation for more information on convention managers.</p> </dd> 
<dt><b>db</b></dt> 
<dd>Returns the Rose::DB-derived object associated with this metadata object's class. A fatal error will occur if class is undefined or if the Rose::DB object could not be created.</dd> 
<dt><b>default_cascade_save [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not the class associated with this metadata object will save related objects when the parent object is saved. See the documentation for Rose::DB::Object's <b>save()</b> method for details. The default value is false.</dd> 
<dt><b>default_load_speculative [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not the class associated with this metadata object will load speculatively by default. See the documentation for Rose::DB::Object's <b>load()</b> method for details. The default value is false.</dd> 
<dt><b>default_update_changes_only [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not the class associated with this metadata object will update only an object's modified columns by default (instead of updating all columns). See the documentation for Rose::DB::Object's <b>update()</b> method for details. The default value is false.</dd> 
<dt><b>delete_column NAME</b></dt> 
<dd>Delete the column named NAME.</dd> 
<dt><b>delete_columns</b></dt> 
<dd>Delete all of the columns.</dd> 
<dt><b>delete_column_type_class TYPE</b></dt> 
<dd>Delete the type/class mapping entry for the column type TYPE.</dd> 
<dt><b>delete_convention_manager_class NAME</b></dt> 
<dd>Delete the name/class mapping entry for the convention manager class mapped to NAME.</dd> 
<dt><b>delete_nonpersistent_column NAME</b></dt> 
<dd>Delete the non-persistent column named NAME.</dd> 
<dt><b>delete_nonpersistent_columns</b></dt> 
<dd>Delete all of the nonpersistent_columns.</dd> 
<dt><b>delete_relationship NAME</b></dt> 
<dd>Delete the relationship named NAME.</dd> 
<dt><b>delete_relationships</b></dt> 
<dd>Delete all of the relationships.</dd> 
<dt><b>delete_relationship_type_class TYPE</b></dt> 
<dd>Delete the type/class mapping entry for the relationship type TYPE.</dd> 
<dt><b>delete_unique_keys</b></dt> 
<dd>Delete all of the unique key definitions.</dd> 
<dt><b>error_mode [MODE]</b></dt> 
<dd>Get or set the error mode of the Rose::DB::Object that fronts the table described by this Rose::DB::Object::Metadata object. If the error mode is false, then it defaults to the return value of the &quot;init_error_mode&quot; method, which is &quot;fatal&quot; by default. <p>The error mode determines what happens when a Rose::DB::Object method encounters an error. The &quot;return&quot; error mode causes the methods to behave as described in the Rose::DB::Object documentation. All other error modes cause an action to be performed before (possibly) returning as per the documentation (depending on whether or not the &quot;action&quot; is some variation on &quot;throw an exception.&quot;)</p> <p>Valid values of MODE are:</p> </dd>
</dl> <dl> 
<dt>carp</dt> 
<dd>Call Carp::carp with the value of the object error as an argument.</dd> 
<dt>cluck</dt> 
<dd>Call Carp::cluck with the value of the object error as an argument.</dd> 
<dt>confess</dt> 
<dd>Call Carp::confess with the value of the object error as an argument.</dd> 
<dt>croak</dt> 
<dd>Call Carp::croak with the value of the object error as an argument.</dd> 
<dt>fatal</dt> 
<dd>An alias for the &quot;croak&quot; mode.</dd> 
<dt>return</dt> 
<dd>Return a value that indicates that an error has occurred, as described in the documentation for each method.</dd>
</dl> <p>In all cases, the object's error attribute will also contain the error message.</p> <dl> 
<dt><b>first_column</b></dt> 
<dd>Returns the first column, determined by the order that columns were added, or undef if there are no columns.</dd> 
<dt><b>foreign_key NAME [, FOREIGNKEY | HASHREF ]</b></dt> 
<dd>Get or set the foreign key named NAME. NAME should be the name of the thing being referenced by the foreign key, <i>not</i> the name of any of the columns that make up the foreign key. If called with just a NAME argument, the foreign key stored under that name is returned. Undef is returned if there is no such foreign key. <p>If both NAME and FOREIGNKEY are passed, then FOREIGNKEY must be a Rose::DB::Object::Metadata::ForeignKey-derived object. FOREIGNKEY has its name set to NAME, and is then stored, replacing any existing foreign key with the same name.</p> <p>If both NAME and HASHREF are passed, then the combination of NAME and HASHREF must form a name/value pair suitable for passing to the add_foreign_keys method. The new foreign key specified by NAME and HASHREF replaces any existing foreign key with the same name.</p> </dd> 
<dt><b>foreign_keys [ARGS]</b></dt> 
<dd>Get or set the full list of foreign keys. If ARGS are passed, the foreign key list is cleared and then ARGS are passed to the add_foreign_keys method. <p>Returns a list of foreign key objects in list context, or a reference to an array of foreign key objects in scalar context.</p> </dd> 
<dt><b>generate_primary_key_value DB</b></dt> 
<dd>This method is the same as generate_primary_key_values except that it only returns the generated value for the first primary key column, rather than the entire list of values. Use this method only when there is a single primary key column (or not at all).</dd> 
<dt><b>generate_primary_key_values DB</b></dt> 
<dd>Given the Rose::DB-derived object DB, generate and return a list of new primary key column values for the table described by this metadata object. <p>If a primary_key_generator is defined, it will be called (passed this metadata object and the DB) and its value returned.</p> <p>If no primary_key_generator is defined, new primary key values will be generated, if possible, using the native facilities of the current database. Note that this may not be possible for databases that auto-generate such values only after an insertion. In that case, undef will be returned.</p> </dd> 
<dt><b>include_predicated_unique_indexes [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not the auto_init_unique_keys method will create unique keys for unique indexes that have predicates. The default value is false. This feature is currently only supported for PostgreSQL. <p>Here's an example of a unique index that has a predicate:</p>  <pre>    CREATE UNIQUE INDEX my_idx ON mytable (mycolumn) WHERE mycolumn &gt; 123;
    </pre> <p>The predicate in this case is &quot;WHERE mycolumn &gt; 123&quot;.</p> <p>Predicated unique indexes differ semantically from unpredicated unique indexes in that predicates generally cause the index to only apply to part of a table. Rose::DB::Object expects unique indexes to uniquely identify a row within a table. Predicated indexes that fail to do so due to their predicates should therefore not have Rose::DB::Object::Metadata::UniqueKey objects created for them, thus the false default for this attribute.</p> </dd> 
<dt><b>init_convention_manager</b></dt> 
<dd>Returns the default Rose::DB::Object::ConventionManager-derived object used as the convention manager for this class. This object will be of the class returned by convention_manager_class('default'). <p>Override this method in your Rose::DB::Object::Metadata subclass, or re-map the &quot;default&quot; convention manager class, in order to use a different convention manager class. See the tips and tricks section of the Rose::DB::Object::ConventionManager documentation for an example of the subclassing approach.</p> </dd> 
<dt><b>initialize [ARGS]</b></dt> 
<dd>Initialize the Rose::DB::Object-derived class associated with this metadata object by creating accessor methods for each column and foreign key. The table name and the primary_key_columns must be defined or a fatal error will occur. <p>If any column name in the primary key or any of the unique keys does not exist in the list of columns, then that primary or unique key is deleted. (As per the above, this will trigger a fatal error if any column in the primary key is not in the column list.)</p> <p>ARGS, if any, are passed to the call to make_methods that actually creates the methods.</p> <p>If auto_prime_caches is true, then the prime_caches method will be called at the end of the initialization process.</p> </dd> 
<dt><b>is_initialized [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not this class was initialized. A successful call to the initialize method will automatically set this flag to true.</dd> 
<dt><b>make_manager_class [PARAMS | CLASS]</b></dt> 
<dd>This method creates a Rose::DB::Object::Manager-derived class to manage objects of this class. To do so, it simply calls perl_manager_class, passing all arguments, and then evaluates the result. See the perl_manager_class documentation for more information.</dd> 
<dt><b>make_methods [ARGS]</b></dt> 
<dd>Create object methods in class for each column, foreign key, and relationship. This is done by calling make_column_methods, make_nonpersistent_column_methods, make_foreign_key_methods, and make_relationship_methods, in that order. <p>ARGS are name/value pairs which are passed on to the other &quot;make_*_methods&quot; calls. They are all optional. Valid ARGS are:</p> </dd>
</dl> <ul> <li>&quot;preserve_existing&quot; <p>If set to a true value, a method will not be created if there is already an existing method with the same named.</p> </li> <li>&quot;replace_existing&quot; <p>If set to a true value, override any existing method with the same name.</p> </li>
</ul> <p>In the absence of one of these parameters, any method name that conflicts with an existing method name will cause a fatal error.</p> <dl> 
<dt><b>make_column_methods [ARGS]</b></dt> 
<dd>Create accessor/mutator methods in class for each column. ARGS are name/value pairs, and are all optional. Valid ARGS are:</dd>
</dl> <ul> <li>&quot;preserve_existing&quot; <p>If set to a true value, a method will not be created if there is already an existing method with the same named.</p> </li> <li>&quot;replace_existing&quot; <p>If set to a true value, override any existing method with the same name.</p> </li>
</ul> <p>For each auto_method_type in each column, the method name is determined by passing the column name and the method type to method_name_from_column_name. If the resulting method name is reserved (according to method_name_is_reserved, a fatal error will occur. The object methods for each column are created by calling the column object's make_methods method.</p> <dl> 
<dt><b>make_foreign_key_methods [ARGS]</b></dt> 
<dd>Create object methods in class for each foreign key. ARGS are name/value pairs, and are all optional. Valid ARGS are:</dd>
</dl> <ul> <li>&quot;preserve_existing&quot; <p>If set to a true value, a method will not be created if there is already an existing method with the same named.</p> </li> <li>&quot;replace_existing&quot; <p>If set to a true value, override any existing method with the same name.</p> </li>
</ul> <p>For each auto_method_type in each foreign key, the method name is determined by passing the method type to the method_name method of the foreign key object, or the build_method_name_for_type method if the method_name call returns a false value. If the method name is reserved (according to method_name_is_reserved), a fatal error will occur. The object methods for each foreign key are created by calling the foreign key object's make_methods method.</p>
<p>Foreign keys and relationships with the type &quot;one to one&quot; or &quot;many to one&quot; both encapsulate essentially the same information. They are kept in sync when this method is called by setting the foreign_key attribute of each &quot;one to one&quot; or &quot;many to one&quot; relationship object to be the corresponding foreign key object.</p> <dl> 
<dt><b>make_nonpersistent_column_methods [ARGS]</b></dt> 
<dd>This method behaves like the make_column_methods method, except that it works with non-persistent columns. See the documentation for the nonpersistent_columns method for more information on non-persistent columns.</dd> 
<dt><b>make_relationship_methods [ARGS]</b></dt> 
<dd>Create object methods in class for each relationship. ARGS are name/value pairs, and are all optional. Valid ARGS are:</dd>
</dl> <ul> <li>&quot;preserve_existing&quot; <p>If set to a true value, a method will not be created if there is already an existing method with the same named.</p> </li> <li>&quot;replace_existing&quot; <p>If set to a true value, override any existing method with the same name.</p> </li>
</ul> <p>For each auto_method_type in each relationship, the method name is determined by passing the method type to the method_name method of the relationship object, or the build_method_name_for_type method if the method_name call returns a false value. If the method name is reserved (according to method_name_is_reserved), a fatal error will occur. The object methods for each relationship are created by calling the relationship object's make_methods method.</p>
<p>Foreign keys and relationships with the type &quot;one to one&quot; or &quot;many to one&quot; both encapsulate essentially the same information. They are kept in sync when this method is called by setting the foreign_key attribute of each &quot;one to one&quot; or &quot;many to one&quot; relationship object to be the corresponding foreign key object.</p>
<p>If a relationship corresponds exactly to a foreign key, and that foreign key already made an object method, then the relationship is not asked to make its own method.</p> <dl> 
<dt><b>default_manager_base_class [CLASS]</b></dt> 
<dd>Get or set the default name of the base class used by this specific metadata object when generating a manager class, using either the perl_manager_class or make_manager_class methods. The default value is determined by the &quot;default_manager_base_class|/default_manager_base_class()&quot; class method.</dd> 
<dt><b>method_column METHOD</b></dt> 
<dd>Returns the name of the column manipulated by the method named METHOD.</dd> 
<dt><b>method_name_from_column_name NAME, TYPE</b></dt> 
<dd>Looks up the column named NAME and calls method_name_from_column with the column and TYPE as argument. If no such column exists, a fatal error will occur.</dd> 
<dt><b>method_name_from_column COLUMN, TYPE</b></dt> 
<dd>Given a Rose::DB::Object::Metadata::Column-derived column object and a column type name, return the corresponding method name that should be used for it. Several entities are given an opportunity to determine the name. They are consulted in the following order.</dd>
</dl> <dl> 
<dt>1. If a custom-defined column_name_to_method_name_mapper exists, then it is used to generate the method name and this name is returned.</dt> 
 
<dt>2. If a method name has been explicitly set, for this type in the column object itself, then this name is returned.</dt> 
 
<dt>3. If the convention manager's auto_column_method_name method returns a defined value, then this name is returned.</dt> 
 
<dt>4. Otherwise, the default naming rules as defined in the column class itself are used.</dt> 

</dl> 
<dl> 
<dt><b>method_name_is_reserved NAME, CLASS</b></dt> 
<dd>Given the method name NAME and the class name CLASS, returns true if the method name is reserved (i.e., is used by the CLASS API), false otherwise.</dd> 
<dt><b>nonpersistent_column NAME [, COLUMN | HASHREF]</b></dt> 
<dd>This method behaves like the column method, except that it works with non-persistent columns. See the documentation for the nonpersistent_columns method for more information on non-persistent columns.</dd> 
<dt><b>nonpersistent_columns [ARGS]</b></dt> 
<dd>Get or set the full list of non-persistent columns. If ARGS are passed, the non-persistent column list is cleared and then ARGS are passed to the add_nonpersistent_columns method. <p>Returns a list of non-persistent column objects in list context, or a reference to an array of non-persistent column objects in scalar context.</p> <p>Non-persistent columns allow the creation of object attributes and associated accessor/mutator methods exactly like those associated with columns, but <i>without</i> ever sending any of these attributes to (or pulling any these attributes from) the database.</p> <p>Non-persistent columns are tracked entirely separately from columns. Adding, deleting, and listing non-persistent columns has no affect on the list of normal (i.e., &quot;persistent&quot;) columns.</p> <p>You cannot query the database (e.g., using Rose::DB::Object::Manager) and filter on a non-persistent column; non-persistent columns do not exist in the database. This feature exists solely to leverage the method creation abilities of the various column classes.</p> </dd> 
<dt><b>nonpersistent_column_accessor_method_name NAME</b></dt> 
<dd>Returns the name of the &quot;get&quot; method for the non-persistent column named NAME. This is just a shortcut for &quot;$meta-&gt;nonpersistent_column(NAME)-&gt;accessor_method_name&quot;.</dd> 
<dt><b>nonpersistent_column_accessor_method_names</b></dt> 
<dd>Returns a list (in list context) or a reference to the array (in scalar context) of the names of the &quot;set&quot; methods for all the non-persistent columns, in the order that the columns are returned by nonpersistent_column_names.</dd> 
<dt><b>nonpersistent_column_mutator_method_name NAME</b></dt> 
<dd>Returns the name of the &quot;set&quot; method for the non-persistent column named NAME. This is just a shortcut for &quot;$meta-&gt;nonpersistent_column(NAME)-&gt;mutator_method_name&quot;.</dd> 
<dt><b>nonpersistent_column_mutator_method_names</b></dt> 
<dd>Returns a list (in list context) or a reference to the array (in scalar context) of the names of the &quot;set&quot; methods for all the non-persistent columns, in the order that the columns are returned by nonpersistent_column_names.</dd> 
<dt><b>nonpersistent_column_names</b></dt> 
<dd>Returns a list (in list context) or a reference to an array (in scalar context) of non-persistent column names.</dd> 
<dt><b>pk_columns [COLUMNS]</b></dt> 
<dd>This is an alias for the primary_key_columns method.</dd> 
<dt><b>post_init_hook [ CODEREF | ARRAYREF ]</b></dt> 
<dd>Get or set a reference to a subroutine or a reference to an array of code references that will be called just after the initialize method runs. Each referenced subroutine will be passed the metadata object itself and any arguments passed to the call to initialize.</dd> 
<dt><b>pre_init_hook [ CODEREF | ARRAYREF ]</b></dt> 
<dd>Get or set a reference to a subroutine or a reference to an array of code references that will be called just before the initialize method runs. Each referenced subroutine will be passed the metadata object itself and any arguments passed to the call to initialize.</dd> 
<dt><b>primary_key [PK]</b></dt> 
<dd>Get or set the Rose::DB::Object::Metadata::PrimaryKey object that stores the list of column names that make up the primary key for this table.</dd> 
<dt><b>primary_key_columns [COLUMNS]</b></dt> 
<dd>Get or set the list of columns that make up the primary key. COLUMNS should be a list of column names or Rose::DB::Object::Metadata::Column-derived objects. <p>Returns all of the columns that make up the primary key. Each column is a Rose::DB::Object::Metadata::Column-derived column object if a column object with the same name exists, or just the column name otherwise. In scalar context, a reference to an array of columns is returned. In list context, a list is returned.</p> <p>This method is just a shortcut for the code:</p>  <pre>    $meta-&gt;primary_key-&gt;columns(...);
    </pre> <p>See the primary_key method and the Rose::DB::Object::Metadata::PrimaryKey class for more information.</p> </dd> 
<dt><b>primary_key_column_names [NAMES]</b></dt> 
<dd>Get or set the names of the columns that make up the table's primary key. NAMES should be a list or reference to an array of column names. <p>Returns the list of column names (in list context) or a reference to the array of column names (in scalar context).</p> <p>This method is just a shortcut for the code:</p>  <pre>    $meta-&gt;primary_key-&gt;column_names(...);
    </pre> <p>See the primary_key method and the Rose::DB::Object::Metadata::PrimaryKey class for more information.</p> </dd> 
<dt><b>primary_key_generator [CODEREF]</b></dt> 
<dd>Get or set the subroutine used to generate new primary key values for the primary key columns of this table. The subroutine will be passed two arguments: the current metadata object and the Rose::DB-derived object that points to the current database. <p>The subroutine is expected to return a list of values, one for each primary key column. The values must be in the same order as the corresponding columns returned by primary_key_columns. (i.e., the first value belongs to the first column returned by primary_key_columns, the second value belongs to the second column, and so on.)</p> </dd> 
<dt><b>primary_key_sequence_names [NAMES]</b></dt> 
<dd>Get or set the list of database sequence names used to populate the primary key columns. The sequence names must be in the same order as the primary_key_columns. NAMES may be a list or reference to an array of sequence names. Returns a list (in list context) or reference to the array (in scalar context) of sequence names. <p>If you do not set this value, it will be derived for you based on the name of the primary key columns. In the common case, you do not need to be concerned about this method. If you are using the built-in SERIAL or AUTO_INCREMENT types in your database for your primary key columns, everything should just work.</p> </dd> 
<dt><b>prime_caches [PARAMS]</b></dt> 
<dd>By default, secondary metadata derived from the attributes of this object is created and cached on demand. Call this method to pre-cache this metadata all at once. This method is useful when running in an environment like mod_perl where it's advantageous to load as much data as possible on start-up. <p>PARAMS are name/value pairs. Valid parameters are:</p> </dd>
</dl> <dl> 
<dt><b>db DB</b></dt> 
<dd>A Rose::DB-derived object used to determine which data source the cached metadata will be generated on behalf of. (Each data source has its own set of cached metadata.) This parameter is optional. If it is not passed, then the Rose::DB-derived object returned by the init_db method for this class will be used instead.</dd>
</dl> 
<dl> 
<dt><b>relationship NAME [, RELATIONSHIP | HASHREF]</b></dt> 
<dd>Get or set the relationship named NAME. If just NAME is passed, the Rose::DB::Object::Metadata::Relationship-derived relationship object for that NAME is returned. If no such relationship exists, undef is returned. <p>If both NAME and RELATIONSHIP are passed, then RELATIONSHIP must be a Rose::DB::Object::Metadata::Relationship-derived object. RELATIONSHIP has its name set to NAME, and is then stored as the relationship metadata object for NAME, replacing any existing relationship.</p> <p>If both NAME and HASHREF are passed, then the combination of NAME and HASHREF must form a name/value pair suitable for passing to the add_relationships method. The new relationship specified by NAME and HASHREF replaces any existing relationship.</p> </dd> 
<dt><b>relationships [ARGS]</b></dt> 
<dd>Get or set the full list of relationships. If ARGS are passed, the relationship list is cleared and then ARGS are passed to the add_relationships method. <p>Returns a list of relationship objects in list context, or a reference to an array of relationship objects in scalar context.</p> </dd> 
<dt><b>replace_column NAME, [COLUMN | HASHREF]</b></dt> 
<dd>Replace the column named NAME with a newly constructed column. This method is equivalent to deleting any existing column named NAME and then adding a new one. In other words, this:  <pre>    $meta-&gt;replace_column($name =&gt; $value);
    </pre> <p>is equivalent to this:</p>  <pre>    $meta-&gt;delete_column($name);
    $meta-&gt;add_column($name =&gt; $value);
    </pre> <p>The value of the new column may be a Rose::DB::Object::Metadata::Column-derived object or a reference to a hash suitable for passing to the add_columns method.</p> </dd> 
<dt><b>schema [SCHEMA]</b></dt> 
<dd>Get or set the database schema for this class. This setting will <b>override</b> any setting in the db object. Use this method only if you know that the class will always point to a specific schema, regardless of what the Rose::DB-derived database handle object specifies.</dd> 
<dt><b>setup PARAMS</b></dt> 
<dd>Set up all the metadata for this class in a single method call. This method is a convenient shortcut. It does its work by delegating to other methods. <p>The <b>setup()</b> method does nothing if the metadata object is already initialized (according to the is_initialized method).</p> <p>PARAMS are method/arguments pairs. In general, the following transformations apply.</p> <p>Given a method/arrayref pair:</p>  <pre>    METHOD =&gt; [ ARG1, ARG2 ]
    </pre> <p>The arguments will be removed from their array reference and passed to METHOD like this:</p>  <pre>    $meta-&gt;METHOD(ARG1, ARG2);
    </pre> <p>Given a method/value pair:</p>  <pre>    METHOD =&gt; ARG
    </pre> <p>The argument will be passed to METHOD as-is:</p>  <pre>    $meta-&gt;METHOD(ARG);
    </pre> <p>There are two exceptions to these transformation rules.</p> <p>If METHOD is &quot;unique_key&quot; or &quot;add_unique_key&quot; and the argument is a reference to an array containing only non-reference values, then the array reference itself is passed to the method. For example, this pair:</p>  <pre>    unique_key =&gt; [ 'name', 'status' ]
    </pre> <p>will result in this method call:</p>  <pre>    $meta-&gt;unique_key([ 'name', 'status' ]);
    </pre> <p>(Note that these method names are <i>singular</i>. This exception does <i>not</i> apply to the <i>plural</i> variants, &quot;unique_keys&quot; and &quot;add_unique_keys&quot;.)</p> <p>If METHOD is &quot;helpers&quot;, then the argument is dereferenced (if it's an array reference) and passed on to Rose::DB::Object::Helpers. That is, this:</p>  <pre>    helpers =&gt; [ 'load_or_save', { load_or_insert =&gt; 'find_or_create' } ],
    </pre> <p>Is equivalent to having this in your class:</p>  <pre>    use Rose::DB::Object::Helpers 
      'load_or_save', { load_or_insert =&gt; 'find_or_create' };
    </pre> <p>Method names may appear more than once in PARAMS. The methods are called in the order that they appear in PARAMS, with the exception of the initialize (or auto_initialize) method, which is always called last.</p> <p>If &quot;initialize&quot; is not one of the method names, then it will be called automatically (with no arguments) at the end. If you do not want to pass any arguments to the initialize method, standard practice is to omit it.</p> <p>If &quot;auto_initialize&quot; is one of the method names, then the auto_initialize method will be called instead of the initialize method. This is useful if you want to manually set up a few pieces of metadata, but want the auto-initialization system to set up the rest.</p> <p>The name &quot;auto&quot; is considered equivalent to &quot;auto_initialize&quot;, but any arguments are ignored unless they are encapsulated in a reference to an array. For example, these are equivalent:</p>  <pre>    $meta-&gt;setup(
      table =&gt; 'mytable',
      # Call auto_initialize() with no arguments
      auto_initialize =&gt; [],
    );
    # This is another way of writing the same thing as the above
    $meta-&gt;setup(
      table =&gt; 'mytable',
      # The value &quot;1&quot; is ignored because it's not an arrayref,
      # so auto_initialize() will be called with no arguments.
      auto =&gt; 1,
    );
    </pre> <p>Finally, here's a full example of a <b>setup()</b> method call followed by the equivalent &quot;long-hand&quot; implementation.</p>  <pre>    $meta-&gt;setup
    (
      table =&gt; 'colors',
      columns =&gt; 
      [
        code =&gt; { type =&gt; 'character', length =&gt; 3, not_null =&gt; 1 },
        name =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      ],
      primary_key_columns =&gt; [ 'code' ],
      unique_key =&gt; [ 'name' ],
    );
    </pre> <p>The <b>setup()</b> method call above is equivalent to the following code:</p>  <pre>    unless($meta-&gt;is_initialized)
    {
      $meta-&gt;table('colors');
      $meta-&gt;columns(
      [
        code =&gt; { type =&gt; 'character', length =&gt; 3, not_null =&gt; 1 },
        name =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      ]);
      $meta-&gt;primary_key_columns('code');
      $meta-&gt;unique_key([ 'name' ]),
      $meta-&gt;initialize;
    }
    </pre> </dd> 
<dt><b>sql_qualify_column_names_on_load [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not to prefix the columns with the table name in the SQL used to <b>load()</b> an object. The default value is false. <p>For example, here is some SQL that might be used to load an object, as generated with sql_qualify_column_names_on_load set to false:</p>  <pre>    SELECT id, name FROM dogs WHERE id = 5;
    </pre> <p>Now here's how it would look with sql_qualify_column_names_on_load set to true:</p>  <pre>    SELECT dogs.id, dogs.name FROM dogs WHERE dogs.id = 5;
    </pre> </dd> 
<dt><b>table [TABLE]</b></dt> 
<dd>Get or set the name of the database table. The table name should not include any sort of prefix to indicate the schema or catalog.</dd> 
<dt><b>unique_key KEY</b></dt> 
<dd>This method is an alias for add_unique_keys.</dd> 
<dt><b>unique_keys KEYS</b></dt> 
<dd>Get or set the list of unique keys for this table. If KEYS is passed, any existing keys will be deleted and KEYS will be passed to the add_unique_keys method. <p>Returns the list (in list context) or reference to an array (in scalar context) of Rose::DB::Object::Metadata::UniqueKey objects.</p> </dd> 
<dt><b>unique_key_by_name NAME</b></dt> 
<dd>Return the unique key named NAME, or undef if no such key exists.</dd> 
<dt><b>unique_keys_column_names</b></dt> 
<dd>Returns a list (in list context) or a reference to an array (in scalar context) or references to arrays of the column names that make up each unique key. That is:  <pre>    # Example of a scalar context return value
    [ [ 'id', 'name' ], [ 'code' ] ]
    # Example of a list context return value
    ([ 'id', 'name' ], [ 'code' ])
    </pre> </dd>
</dl> <h2>AUTO-INITIALIZATION METHODS</h2>
<p>These methods are associated with the auto-initialization process. Calling any of them will cause the auto-initialization code to be loaded, which costs memory. This should be considered an implementation detail for now.</p>
<p>Regardless of the implementation details, you should still avoid calling any of these methods unless you plan to do some auto-initialization. No matter how generic they may seem (e.g., default_perl_indent), rest assured that none of these methods are remotely useful <i>unless</i> you are doing auto-initialization.</p> <h3>CLASS METHODS</h3>
<dl> 
<dt><b>default_perl_braces [STYLE]</b></dt> 
<dd>Get or set the default brace style used in the Perl code generated by the perl_* object methods. STYLE must be either &quot;k&amp;r&quot; or &quot;bsd&quot;. The default value is &quot;k&amp;r&quot;.</dd> 
<dt><b>default_perl_indent [INT]</b></dt> 
<dd>Get or set the default integer number of spaces used for each level of indenting in the Perl code generated by the perl_* object methods. The default value is 4.</dd> 
<dt><b>default_perl_unique_key_style [STYLE]</b></dt> 
<dd>Get or set the default style of the unique key initialization used in the Perl code generated by the perl_unique_keys_definition method. STYLE must be &quot;array&quot; or &quot;object&quot;. The default value is &quot;array&quot;. See the perl_unique_keys_definition method for examples of the two styles.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><b>auto_generate_columns</b></dt> 
<dd>Auto-generate Rose::DB::Object::Metadata::Column-derived objects for each column in the table. Note that this method does not modify the metadata object's list of columns. It simply returns a list of column objects. Calling this method in void context will cause a fatal error. <p>Returns a list of column objects (in list context) or a reference to a hash of column objects, keyed by column name (in scalar context). The hash reference return value is intended to allow easy modification of the auto-generated column objects. Example:</p>  <pre>    $columns = $meta-&gt;auto_generate_columns; # hash ref return value
    # Make some changes    
    $columns-&gt;{'name'}-&gt;length(10); # set different length
    $columns-&gt;{'age'}-&gt;default(5);  # set different default
    ...
    # Finally, set the column list
    $meta-&gt;columns(values %$columns);
    </pre> <p>If you do not want to modify the auto-generated columns, you should use the auto_init_columns method instead.</p> <p>A fatal error will occur unless at least one column was auto-generated.</p> </dd> 
<dt><b>auto_generate_foreign_keys [PARAMS]</b></dt> 
<dd>Auto-generate Rose::DB::Object::Metadata::ForeignKey objects for each foreign key in the table. Note that this method does not modify the metadata object's list of foreign_keys. It simply returns a list of foreign key objects. Calling this method in void context will cause a fatal error. A warning will be issued if a foreign key could not be generated because no Rose::DB::Object-derived class was found for the foreign table. <p>PARAMS are optional name/value pairs. If a &quot;no_warnings&quot; parameter is passed with a true value, then the warning described above will not be issued.</p> <p>Returns a list of foreign key objects (in list context) or a reference to an array of foreign key objects (in scalar context).</p> <p>If you do not want to inspect or modify the auto-generated foreign keys, but just want them to populate the metadata object's foreign_keys list, you should use the auto_init_foreign_keys method instead.</p> <p><b>Note:</b> This method works with MySQL only when using the InnoDB storage type.</p> </dd> 
<dt><b>auto_generate_unique_keys</b></dt> 
<dd>Auto-generate Rose::DB::Object::Metadata::UniqueKey objects for each unique key in the table. Note that this method does not modify the metadata object's list of unique_keys. It simply returns a list of unique key objects. Calling this method in void context will cause a fatal error. <p>Returns a list of unique key objects (in list context) or a reference to an array of unique key objects (in scalar context).</p> <p>If you do not want to inspect or modify the auto-generated unique keys, but just want them to populate the metadata object's unique_keys list, you should use the auto_init_unique_keys method instead.</p> </dd> 
<dt><b>auto_retrieve_primary_key_column_names</b></dt> 
<dd>Returns a list (in list context) or a reference to an array (in scalar context) of the names of the columns that make up the primary key for this table. Note that this method does not modify the metadata object's primary_key. It simply returns a list of column names. Calling this method in void context will cause a fatal error. <p>This method is rarely called explicitly. Usually, you will use the auto_init_primary_key_columns method instead.</p> <p>A fatal error will occur unless at least one column name can be retrieved.</p> <p>(This method uses the word &quot;retrieve&quot; instead of &quot;generate&quot; like its sibling methods above because it does not generate objects; it simply returns column names.)</p> </dd> 
<dt><b>auto_initialize [PARAMS]</b></dt> 
<dd>Auto-initialize the entire metadata object. This is a wrapper for the individual &quot;auto_init_*&quot; methods, and is roughly equivalent to this:  <pre>  $meta-&gt;auto_init_columns(...);
  $meta-&gt;auto_init_primary_key_columns;
  $meta-&gt;auto_init_unique_keys(...);
  $meta-&gt;auto_init_foreign_keys(...);
  $meta-&gt;auto_init_relationships(...);
  $meta-&gt;initialize;
    </pre> <p>PARAMS are optional name/value pairs. When applicable, these parameters are passed on to each of the &quot;auto_init_*&quot; methods. Valid parameters are:</p> </dd>
</dl> <dl> 
<dt><b>include_map_class_relationships BOOL</b></dt> 
<dd>By default, if a class is a map class (according to the is_map_class method of the convention manager), then relationships directly between that class and the current class will not be created. Set this parameter to true to allow such relationships to be created. <p><b>Note:</b> If some classes that are not actually map classes are being skipped, you should not use this parameter to force them to be included. It's more appropriate to make your own custom convention manager subclass and then override the is_map_class method to make the correct determination.</p> </dd> 
<dt><b>replace_existing BOOL</b></dt> 
<dd>If true, then the auto-generated columns, unique keys, foreign keys, and relationships entirely replace any existing columns, unique keys, foreign keys, and relationships, respectively.</dd> 
<dt><b>stay_connected BOOL</b></dt> 
<dd>If true, then any database connections retained by the metadata objects belonging to the various Rose::DB::Object-derived classes participating in the auto-initialization process will remain connected until an explicit call to the clear_all_dbs class method.</dd> 
<dt><b>with_foreign_keys BOOL</b></dt> 
<dd>A boolean value indicating whether or not foreign key metadata will be auto-initialized. Defaults to true.</dd> 
<dt><b>with_relationships [ BOOL | ARRAYREF ]</b></dt> 
<dd>A boolean value or a reference to an array of relationship type names. If set to a simple boolean value, then the all types of relationships will be considered for auto-initialization. If set to a list of relationship type names, then only relationships of those types will be considered. Defaults to true.</dd> 
<dt><b>with_unique_keys BOOL</b></dt> 
<dd>A boolean value indicating whether or not unique key metadata will be auto-initialized. Defaults to true.</dd>
</dl> <p>During initialization, if one of the columns has a method name that clashes with a reserved method name, then the column_alias_generator will be called to remedy the situation by aliasing the column. If the name still conflicts, then a fatal error will occur.</p>
<p>A fatal error will occur if auto-initialization fails.</p> <dl> 
<dt><b>auto_init_columns [PARAMS]</b></dt> 
<dd>Auto-generate Rose::DB::Object::Metadata::Column objects for this table, then populate the list of columns. PARAMS are optional name/value pairs. If a &quot;replace_existing&quot; parameter is passed with a true value, then the auto-generated columns replace any existing columns. Otherwise, any existing columns are left as-is.</dd> 
<dt><b>auto_init_foreign_keys [PARAMS]</b></dt> 
<dd>Auto-generate Rose::DB::Object::Metadata::ForeignKey objects for this table, then populate the list of foreign_keys. PARAMS are optional name/value pairs. If a &quot;replace_existing&quot; parameter is passed with a true value, then the auto-generated foreign keys replace any existing foreign keys. Otherwise, any existing foreign keys are left as-is. <p><b>Note:</b> This method works with MySQL only when using the InnoDB storage type.</p> </dd> 
<dt><b>auto_init_primary_key_columns</b></dt> 
<dd>Auto-retrieve the names of the columns that make up the primary key for this table, then populate the list of primary_key_column_names. A fatal error will occur unless at least one primary key column name could be retrieved.</dd> 
<dt><b>auto_init_relationships [PARAMS]</b></dt> 
<dd>Auto-populate the list of relationships for this class. PARAMS are optional name/value pairs.</dd>
</dl> <dl> 
<dt><b>include_map_class_relationships BOOL</b></dt> 
<dd>By default, if a class is a map class (according to the is_map_class method of the convention manager), then relationships directly between that class and the current class will not be created. Set this parameter to true to allow such relationships to be created. <p><b>Note:</b> If some classes that are not actually map classes are being skipped, you should not use this parameter to force them to be included. It's more appropriate to make your own custom convention manager subclass and then override the is_map_class method to make the correct determination.</p> </dd> 
<dt><b>replace_existing BOOL</b></dt> 
<dd>If true, then the auto-generated relationships replace any existing relationships. Otherwise, any existing relationships are left as-is.</dd> 
<dt><b>relationship_types ARRAYREF</b></dt> 
<dd>A reference to an array of relationship type names. Only relationships of these types will be created. If omitted, relationships of all types will be created. If passed a reference to an empty array, no relationships will be created.</dd> 
<dt><b>types ARRAYREF</b></dt> 
<dd>This is an alias for the &quot;relationship_types&quot; parameter.</dd> 
<dt><b>with_relationships [ BOOL | ARRAYREF ]</b></dt> 
<dd>This is the same as the &quot;relationship_types&quot; parameter except that it also accepts a boolean value. If true, then relationships of all types will be created. If false, then none will be created.</dd>
</dl> <p>Assume that this class is called &quot;Local&quot; and any hypothetical foreign class is called &quot;Remote&quot;. Relationships are auto-generated according to the following rules.</p>
<ul> <li>A one-to-many relationship is created between &quot;Local&quot; and &quot;Remote&quot; if &quot;Remote&quot; has a foreign key that points to &quot;Local&quot;. This is not done, however, if &quot;Local&quot; has a one-to-one relationship pointing to &quot;Remote&quot; that references the same columns as the foreign key in &quot;Remote&quot; that points to &quot;Local&quot;, or if &quot;Local&quot; is a map class (according to the convention manager's is_map_class method). The relationship name is generated by the convention manager's auto_relationship_name_one_to_many method.</li> <li>A many-to-many relationship is created between &quot;Local&quot; and &quot;Remote&quot; if there exists a map class (according to the convention manager's is_map_class method) with exactly two foreign keys, one pointing to Local and on pointing to &quot;Remote&quot;. The relationship name is generated by creating a plural version of the name of the foreign key in the map class that points to &quot;Remote&quot;.</li>
</ul> <p>In all cases, if there is an existing, semantically identical relationship, then a new relationship is not auto-generated. Similarly, any existing methods with the same names are not overridden by methods associated with auto-generated relationships.</p> <dl> 
<dt><b>auto_init_unique_keys [PARAMS]</b></dt> 
<dd>Auto-generate Rose::DB::Object::Metadata::UniqueKey objects for this table, then populate the list of unique_keys. PARAMS are name/value pairs. If a &quot;replace_existing&quot; parameter is passed with a true value, then the auto-generated unique keys replace any existing unique keys. Otherwise, any existing unique keys are left as-is.</dd> 
<dt><b>column_alias_generator [CODEREF]</b></dt> 
<dd>Get or set the code reference to the subroutine used to alias columns have, or would generate, one or more method names that clash with reserved method names. <p>The subroutine should take two arguments: the metadata object and the column name. The $_ variable will also be set to the column name at the time of the call. The subroutine should return an alias for the column.</p> <p>The default column alias generator simply appends the string &quot;_col&quot; to the end of the column name and returns that as the alias.</p> </dd> 
<dt><b>foreign_key_name_generator [CODEREF]</b></dt> 
<dd>Get or set the code reference to the subroutine used to generate foreign key names. <b>Note:</b> This code will only be called if the convention_manager's auto_foreign_key_name method fails to (or declines to) produce a defined foreign key name. <p>The subroutine should take two arguments: a metadata object and a Rose::DB::Object::Metadata::ForeignKey object. It should return a name for the foreign key.</p> <p>Each foreign key must have a name that is unique within the class. By default, this name will also be the name of the method generated to access the object referred to by the foreign key, so it must be unique among method names in the class as well.</p> <p>The default foreign key name generator uses the following algorithm:</p> <p>If the foreign key has only one column, and if the name of that column ends with an underscore and the name of the referenced column, then that part of the column name is removed and the remaining string is used as the foreign key name. For example, given the following tables:</p>  <pre>    CREATE TABLE categories
    (
      id  SERIAL PRIMARY KEY,
      ...
    );
    CREATE TABLE products
    (
      category_id  INT REFERENCES categories (id),
      ...
    );
    </pre> <p>The foreign key name would be &quot;category&quot;, which is the name of the referring column (&quot;category_id&quot;) with an underscore and the name of the referenced column (&quot;_id&quot;) removed from the end of it.</p> <p>If the foreign key has only one column, but it does not meet the criteria described above, then &quot;_object&quot; is appended to the name of the referring column and the resulting string is used as the foreign key name.</p> <p>If the foreign key has more than one column, then the foreign key name is generated by replacing double colons and case-transitions in the referenced class name with underscores, and then converting to lowercase. For example, if the referenced table is fronted by the class My::TableOfStuff, then the generated foreign key name would be &quot;my_table_of_stuff&quot;.</p> <p>In all of the scenarios above, if the generated foreign key name is still not unique within the class, then a number is appended to the end of the name. That number is incremented until the name is unique.</p> <p>In practice, rather than setting a custom foreign key name generator, it's usually easier to simply set the foreign key name(s) manually after auto-initializing the foreign keys (but <i>before</i> calling initialize or auto_initialize, of course).</p> </dd> 
<dt><b>perl_class_definition [PARAMS]</b></dt> 
<dd>Auto-initialize the columns, primary key, foreign keys, and unique keys, then return the Perl source code for a complete Rose::DB::Object-derived class definition. PARAMS are optional name/value pairs that may include the following:</dd>
</dl> <dl> 
<dt><b>braces STYLE</b></dt> 
<dd>The brace style to use in the generated Perl code. STYLE must be either &quot;k&amp;r&quot; or &quot;bsd&quot;. The default value is determined by the return value of the default_perl_braces class method.</dd> 
<dt><b>indent INT</b></dt> 
<dd>The integer number of spaces to use for each level of indenting in the generated Perl code. The default value is determined by the return value of the default_perl_indent class method.</dd> 
<dt><b>isa CLASSES</b></dt> 
<dd>The list of base classes to use in the generated class definition. CLASSES should be a single class name, or a reference to an array of class names. The default base class is Rose::DB::Object.</dd> 
<dt><b>use_setup BOOL</b></dt> 
<dd>If true, then the generated class definition will include a call to the setup method. Otherwise, the generated code will contain individual methods calls. The default value for this parameter is <b>true</b>; the setup method is the recommended way to initialize a class.</dd>
</dl> <p>This method is simply a wrapper (with some glue) for the following methods: perl_columns_definition, perl_primary_key_columns_definition, perl_unique_keys_definition, perl_foreign_keys_definition, and perl_relationships_definition. The &quot;braces&quot; and &quot;indent&quot; parameters are passed on to these other methods.</p>
<p>Here's a complete example, which also serves as an example of the individual &quot;perl_*&quot; methods that this method wraps. First, the table definitions.</p>

<pre>    CREATE TABLE topics
    (
      id    SERIAL PRIMARY KEY,
      name  VARCHAR(32)
    );
    CREATE TABLE codes
    (
      k1    INT NOT NULL,
      k2    INT NOT NULL,
      k3    INT NOT NULL,
      name  VARCHAR(32),
      PRIMARY KEY(k1, k2, k3)
    );
    CREATE TABLE products
    (
      id             SERIAL PRIMARY KEY,
      name           VARCHAR(32) NOT NULL,
      flag           BOOLEAN NOT NULL DEFAULT 't',
      status         VARCHAR(32) DEFAULT 'active',
      topic_id       INT REFERENCES topics (id),
      fk1            INT,
      fk2            INT,
      fk3            INT,
      last_modified  TIMESTAMP,
      date_created   TIMESTAMP,
      FOREIGN KEY (fk1, fk2, fk3) REFERENCES codes (k1, k2, k3)
    );
    CREATE TABLE prices
    (
      id          SERIAL PRIMARY KEY,
      product_id  INT REFERENCES products (id),
      price       DECIMAL(10,2) NOT NULL DEFAULT 0.00,
      region      CHAR(2) NOT NULL DEFAULT 'US' 
    );
</pre>
<p>First we'll auto-initialize the classes.</p>

<pre>    package Code;
    use base qw(Rose::DB::Object);
    __PACKAGE__-&gt;meta-&gt;auto_initialize;
    package Category;
    use base qw(Rose::DB::Object);
    # Explicit table name required because the class name 
    # does not match up with the table name in this case.
    __PACKAGE__-&gt;meta-&gt;table('topics');
    __PACKAGE__-&gt;meta-&gt;auto_initialize;
    package Product;
    use base qw(Rose::DB::Object);
    __PACKAGE__-&gt;meta-&gt;auto_initialize;
    package Price;
    use base qw(Rose::DB::Object);
    __PACKAGE__-&gt;meta-&gt;auto_initialize;
</pre>
<p>Now we'll print the &quot;Product&quot; class definition;</p>

<pre>    print Product-&gt;meta-&gt;perl_class_definition(braces =&gt; 'bsd', 
                                               indent =&gt; 2);
</pre>
<p>The output looks like this:</p>

<pre>  package Product;
  use strict;
  use base qw(Rose::DB::Object);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'products',
    columns =&gt;
    [
      id            =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      name          =&gt; { type =&gt; 'varchar', length =&gt; 32, not_null =&gt; 1 },
      flag          =&gt; { type =&gt; 'boolean', default =&gt; 'true', not_null =&gt; 1 },
      status        =&gt; { type =&gt; 'varchar', default =&gt; 'active', length =&gt; 32 },
      topic_id      =&gt; { type =&gt; 'integer' },
      fk1           =&gt; { type =&gt; 'integer' },
      fk2           =&gt; { type =&gt; 'integer' },
      fk3           =&gt; { type =&gt; 'integer' },
      last_modified =&gt; { type =&gt; 'timestamp' },
      date_created  =&gt; { type =&gt; 'timestamp' },
    ],
    primary_key_columns =&gt; [ 'id' ],
    foreign_keys =&gt;
    [
      code =&gt; 
      {
        class =&gt; 'Code',
        key_columns =&gt; 
        {
          fk1 =&gt; 'k1',
          fk2 =&gt; 'k2',
          fk3 =&gt; 'k3',
        },
      },
      topic =&gt; 
      {
        class =&gt; 'Category',
        key_columns =&gt; 
        {
          topic_id =&gt; 'id',
        },
      },
    ],
    relationships =&gt;
    [
      prices =&gt; 
      {
        class       =&gt; 'Price',
        key_columns =&gt; { id =&gt; 'product_id' },
        type        =&gt; 'one to many',
      },
    ],
  );
  1;
</pre>
<p>Here's the output when the &quot;use_setup&quot; parameter is explicitly set to false.</p>

<pre>    print Product-&gt;meta-&gt;perl_class_definition(braces    =&gt; 'bsd', 
                                               indent    =&gt; 2,
                                               use_setup =&gt; 0);
</pre>
<p>Note that this approach is not recommended, but exists for historical reasons.</p>

<pre>  package Product;
  use strict;
  use base qw(Rose::DB::Object);
  __PACKAGE__-&gt;meta-&gt;table('products');
  __PACKAGE__-&gt;meta-&gt;columns
  (
    id            =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
    name          =&gt; { type =&gt; 'varchar', length =&gt; 32, not_null =&gt; 1 },
    flag          =&gt; { type =&gt; 'boolean', default =&gt; 'true', not_null =&gt; 1 },
    status        =&gt; { type =&gt; 'varchar', default =&gt; 'active', length =&gt; 32 },
    topic_id      =&gt; { type =&gt; 'integer' },
    fk1           =&gt; { type =&gt; 'integer' },
    fk2           =&gt; { type =&gt; 'integer' },
    fk3           =&gt; { type =&gt; 'integer' },
    last_modified =&gt; { type =&gt; 'timestamp' },
    date_created  =&gt; { type =&gt; 'timestamp' },
  );
  __PACKAGE__-&gt;meta-&gt;primary_key_columns([ 'id' ]);
  __PACKAGE__-&gt;meta-&gt;foreign_keys
  (
    code =&gt; 
    {
      class =&gt; 'Code',
      key_columns =&gt; 
      {
        fk1 =&gt; 'k1',
        fk2 =&gt; 'k2',
        fk3 =&gt; 'k3',
      },
    },
    topic =&gt; 
    {
      class =&gt; 'Category',
      key_columns =&gt; 
      {
        topic_id =&gt; 'id',
      },
    },
  );
  __PACKAGE__-&gt;meta-&gt;relationships
  (
    prices =&gt; 
    {
      class       =&gt; 'Price',
      key_columns =&gt; { id =&gt; 'product_id' },
      type        =&gt; 'one to many',
    },
  );
  __PACKAGE__-&gt;meta-&gt;initialize;
  1;
</pre>
<p>See the auto-initialization section for more discussion of Perl code generation.</p> <dl> 
<dt><b>perl_columns_definition [PARAMS]</b></dt> 
<dd>Auto-initialize the columns (if necessary), then return the Perl source code that is equivalent to the auto-initialization. PARAMS are optional name/value pairs that may include the following:</dd>
</dl> <dl> 
<dt><b>braces STYLE</b></dt> 
<dd>The brace style to use in the generated Perl code. STYLE must be either &quot;k&amp;r&quot; or &quot;bsd&quot;. The default value is determined by the return value of the default_perl_braces class method.</dd> 
<dt><b>for_setup BOOL</b></dt> 
<dd>If true, then the generated Perl code will be a method/arguments pair suitable for use as a parameter to setup method. The default is false.</dd> 
<dt><b>indent INT</b></dt> 
<dd>The integer number of spaces to use for each level of indenting in the generated Perl code. The default value is determined by the return value of the default_perl_indent class method.</dd>
</dl> <p>To see examples of the generated code, look in the documentation for the perl_class_definition method.</p> <dl> 
<dt><b>perl_foreign_keys_definition [PARAMS]</b></dt> 
<dd>Auto-initialize the foreign keys (if necessary), then return the Perl source code that is equivalent to the auto-initialization. PARAMS are optional name/value pairs that may include the following:</dd>
</dl> <dl> 
<dt><b>braces STYLE</b></dt> 
<dd>The brace style to use in the generated Perl code. STYLE must be either &quot;k&amp;r&quot; or &quot;bsd&quot;. The default value is determined by the return value of the default_perl_braces class method.</dd> 
<dt><b>for_setup BOOL</b></dt> 
<dd>If true, then the generated Perl code will be a method/arguments pair suitable for use as a parameter to setup method. The default is false.</dd> 
<dt><b>indent INT</b></dt> 
<dd>The integer number of spaces to use for each level of indenting in the generated Perl code. The default value is determined by the return value of the default_perl_indent class method.</dd>
</dl> <p>To see examples of the generated code, look in the documentation for the perl_class_definition method.</p> <dl> 
<dt><b>perl_manager_class [ PARAMS | BASE_NAME ]</b></dt> 
<dd>Returns a Perl class definition for a Rose::DB::Object::Manager-derived class to manage objects of this class. If a single string is passed, it is taken as the value of the &quot;base_name&quot; parameter. PARAMS are optional name/value pairs that may include the following:</dd>
</dl> <dl> 
<dt><b>base_name NAME</b></dt> 
<dd>The value of the base_name parameter that will be passed to the call to Rose::DB::Object::Manager's make_manager_methods method. Defaults to the return value of the convention manager's auto_manager_base_name method.</dd> 
<dt><b>class CLASS</b></dt> 
<dd>The name of the manager class. Defaults to the return value of the convention manager's auto_manager_class_name method.</dd> 
<dt><b>isa [ LIST | ARRAYREF ]</b></dt> 
<dd>The name of a single class or a reference to an array of class names to be included in the @ISA array for the manager class. One of these classes must inherit from Rose::DB::Object::Manager. Defaults to the return value of the default_manager_base_class() object method.</dd>
</dl> <p>For example, given this class:</p>

<pre>    package Product;
    use Rose::DB::Object;
    our @ISA = qw(Rose::DB::Object);
    ...
    print Product-&gt;meta-&gt;perl_manager_class(
                           class     =&gt; 'Prod::Mgr',
                           base_name =&gt; 'prod');
</pre>
<p>The following would be printed:</p>

<pre>    package Prod::Mgr;
    use Rose::DB::Object::Manager;
    our @ISA = qw(Rose::DB::Object::Manager);
    sub object_class { 'Product' }
    __PACKAGE__-&gt;make_manager_methods('prod');
    1;
</pre> <dl> 
<dt><b>perl_primary_key_columns_definition</b></dt> 
<dd>Auto-initialize the primary key column names (if necessary), then return the Perl source code that is equivalent to the auto-initialization. <p>See the larger example in the documentation for the perl_class_definition method to see what the generated Perl code looks like.</p> </dd> 
<dt><b>perl_relationships_definition [PARAMS]</b></dt> 
<dd>Auto-initialize the relationships (if necessary), then return the Perl source code that is equivalent to the auto-initialization. PARAMS are optional name/value pairs that may include the following:</dd>
</dl> <dl> 
<dt><b>braces STYLE</b></dt> 
<dd>The brace style to use in the generated Perl code. STYLE must be either &quot;k&amp;r&quot; or &quot;bsd&quot;. The default value is determined by the return value of the default_perl_braces class method.</dd> 
<dt><b>for_setup BOOL</b></dt> 
<dd>If true, then the generated Perl code will be a method/arguments pair suitable for use as a parameter to setup method. The default is false.</dd> 
<dt><b>indent INT</b></dt> 
<dd>The integer number of spaces to use for each level of indenting in the generated Perl code. The default value is determined by the return value of the default_perl_indent class method.</dd>
</dl> <p>To see examples of the generated code, look in the documentation for the perl_class_definition method.</p> <dl> 
<dt><b>perl_table_definition [PARAMS]</b></dt> 
<dd>Auto-initialize the table name (if necessary), then return the Perl source code that is equivalent to the auto-initialization. PARAMS are optional name/value pairs that may include the following:</dd>
</dl> <dl> 
<dt><b>braces STYLE</b></dt> 
<dd>The brace style to use in the generated Perl code. STYLE must be either &quot;k&amp;r&quot; or &quot;bsd&quot;. The default value is determined by the return value of the default_perl_braces class method.</dd> 
<dt><b>for_setup BOOL</b></dt> 
<dd>If true, then the generated Perl code will be a method/arguments pair suitable for use as a parameter to setup method. The default is false.</dd> 
<dt><b>indent INT</b></dt> 
<dd>The integer number of spaces to use for each level of indenting in the generated Perl code. The default value is determined by the return value of the default_perl_indent class method.</dd>
</dl> <p>To see examples of the generated code, look in the documentation for the perl_class_definition method.</p> <dl> 
<dt><b>perl_unique_keys_definition [PARAMS]</b></dt> 
<dd>Auto-initialize the unique keys, then return the Perl source code that is equivalent to the auto-initialization. PARAMS are optional name/value pairs that may include the following:</dd>
</dl> <dl> 
<dt><b>braces STYLE</b></dt> 
<dd>The brace style to use in the generated Perl code. STYLE must be either &quot;k&amp;r&quot; or &quot;bsd&quot;. The default value is determined by the return value of the default_perl_braces class method.</dd> 
<dt><b>for_setup BOOL</b></dt> 
<dd>If true, then the generated Perl code will be a method/arguments pair suitable for use as a parameter to setup method. The default is false.</dd> 
<dt><b>indent INT</b></dt> 
<dd>The integer number of spaces to use for each level of indenting in the generated Perl code. The default value is determined by the return value of the default_perl_indent class method.</dd> 
<dt><b>style STYLE</b></dt> 
<dd>Determines the style the initialization used in the generated Perl code. STYLE must be &quot;array&quot; or &quot;object&quot;. The default is determined by the return value of the class method default_perl_unique_key_style. <p>The &quot;array&quot; style passes references to arrays of column names:</p>  <pre>  __PACKAGE__-&gt;meta-&gt;unique_keys
  (
    [ 'id', 'name' ],
    [ 'flag', 'status' ],
  );
    </pre> <p>The &quot;object&quot; style sets unique keys using calls to the Rose::DB::Object::Metadata::UniqueKey constructor:</p>  <pre>  __PACKAGE__-&gt;meta-&gt;unique_keys
  (
    Rose::DB::Object::Metadata::UniqueKey-&gt;new(
      name    =&gt; 'products_id_key', 
      columns =&gt; [ 'id', 'name' ]),
    Rose::DB::Object::Metadata::UniqueKey-&gt;new(
      name    =&gt; 'products_flag_key', 
      columns =&gt; [ 'flag', 'status' ]),
  );
    </pre> </dd>
</dl>  <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
