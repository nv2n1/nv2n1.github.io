---
title: "Rose::DB(3)"
name: "rose-db"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db/"
description: "Rose::DB – A DBI wrapper and abstraction layer."
---

<p>Rose::DB – A DBI wrapper and abstraction layer.</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::DB;
  use Rose::DB;
  our @ISA = qw(Rose::DB);
  My::DB-&gt;register_db(
    domain   =&gt; 'development',
    type     =&gt; 'main',
    driver   =&gt; 'Pg',
    database =&gt; 'dev_db',
    host     =&gt; 'localhost',
    username =&gt; 'devuser',
    password =&gt; 'mysecret',
    server_time_zone =&gt; 'UTC',
  );
  My::DB-&gt;register_db(
    domain   =&gt; 'production',
    type     =&gt; 'main',
    driver   =&gt; 'Pg',
    database =&gt; 'big_db',
    host     =&gt; 'dbserver.acme.com',
    username =&gt; 'dbadmin',
    password =&gt; 'prodsecret',
    server_time_zone =&gt; 'UTC',
  );
  My::DB-&gt;default_domain('development');
  My::DB-&gt;default_type('main');
  ...
  $db = My::DB-&gt;new;
  my $dbh = $db-&gt;dbh or die $db-&gt;error;
  $db-&gt;begin_work or die $db-&gt;error;
  $dbh-&gt;do(...)   or die $db-&gt;error;
  $db-&gt;commit     or die $db-&gt;error;
  $db-&gt;do_transaction(sub
  {
    $dbh-&gt;do(...);
    $sth = $dbh-&gt;prepare(...);
    $sth-&gt;execute(...);
    while($sth-&gt;fetch) { ... }
    $dbh-&gt;do(...);
  }) 
  or die $db-&gt;error;
  $dt  = $db-&gt;parse_timestamp('2001-03-05 12:34:56.123');
  $val = $db-&gt;format_timestamp($dt);
  $dt  = $db-&gt;parse_datetime('2001-03-05 12:34:56');
  $val = $db-&gt;format_datetime($dt);
  $dt  = $db-&gt;parse_date('2001-03-05');
  $val = $db-&gt;format_date($dt);
  $bit = $db-&gt;parse_bitfield('0x0AF', 32);
  $val = $db-&gt;format_bitfield($bit);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB is a wrapper and abstraction layer for DBI-related functionality. A Rose::DB object &quot;has a&quot; DBI object; it is not a subclass of DBI.</p>
<p>Please see the tutorial (perldoc Rose::DB::Tutorial) for an example usage scenario that reflects &quot;best practices&quot; for this module.</p>
<p><b>Tip:</b> Are you looking for an object-relational mapper (ORM)? If so, please see the Rose::DB::Object module. Rose::DB::Object is an ORM that uses this module to manage its database connections. Rose::DB alone is simply a data source abstraction layer; it is not an ORM.</p> <h2>DATABASE SUPPORT</h2>
<p>Rose::DB currently supports the following DBI database drivers:</p>

<pre>    DBD::Pg       (PostgreSQL)
    DBD::mysql    (MySQL)
    DBD::MariaDB  (MariaDB)
    DBD::SQLite   (SQLite)
    DBD::Informix (Informix)
    DBD::Oracle   (Oracle)
</pre>
<p>Rose::DB will attempt to service an unsupported database using a generic implementation that may or may not work. Support for more drivers may be added in the future. Patches are welcome.</p>
<p>All database-specific behavior is contained and documented in the subclasses of Rose::DB. Rose::DB's constructor method (<b>new()</b>) returns a database-specific subclass of Rose::DB, chosen based on the driver value of the selected data source. The default mapping of databases to Rose::DB subclasses is:</p>

<pre>    DBD::Pg       -&gt; Rose::DB::Pg
    DBD::mysql    -&gt; Rose::DB::MySQL
    DBD::MariaDB  -&gt; Rose::DB::MariaDB
    DBD::SQLite   -&gt; Rose::DB::SQLite
    DBD::Informix -&gt; Rose::DB::Informix
    DBD::Oracle   -&gt; Rose::DB::Oracle
</pre>
<p>This mapping can be changed using the driver_class class method.</p>
<p>The Rose::DB object method documentation found here defines the purpose of each method, as well as the default behavior of the method if it is not overridden by a subclass. You must read the subclass documentation to learn about behaviors that are specific to each type of database.</p>
<p>Subclasses may also add methods that do not exist in the parent class, of course. This is yet another reason to read the documentation for the subclass that corresponds to your data source's database software.</p> <h2>FEATURES</h2>
<p>The basic features of Rose::DB are as follows.</p> <h3>Data Source Abstraction</h3>
<p>Instead of dealing with &quot;databases&quot; that exist on &quot;hosts&quot; or are located via some vendor-specific addressing scheme, Rose::DB deals with &quot;logical&quot; data sources. Each logical data source is currently backed by a single &quot;physical&quot; database (basically a single DBI connection).</p>
<p>Multiplexing, fail-over, and other more complex relationships between logical data sources and physical databases are not part of Rose::DB. Some basic types of fail-over may be added to Rose::DB in the future, but right now the mapping is strictly one-to-one. (I'm also currently inclined to encourage multiplexing functionality to exist in a layer above Rose::DB, rather than within it or in a subclass of it.)</p>
<p>The driver type of the data source determines the functionality of all methods that do vendor-specific things (e.g., column value parsing and formatting).</p>
<p>Rose::DB identifies data sources using a two-level namespace made of a &quot;domain&quot; and a &quot;type&quot;. Both are arbitrary strings. If left unspecified, the default domain and default type (accessible via Rose::DB's default_domain and default_type class methods) are assumed.</p>
<p>There are many ways to use the two-level namespace, but the most common is to use the domain to represent the current environment (e.g., &quot;development&quot;, &quot;staging&quot;, &quot;production&quot;) and then use the type to identify the logical data source within that environment (e.g., &quot;report&quot;, &quot;main&quot;, &quot;archive&quot;)</p>
<p>A typical deployment scenario will set the default domain using the default_domain class method as part of the configure/install process. Within application code, Rose::DB objects can be constructed by specifying type alone:</p>

<pre>    $main_db    = Rose::DB-&gt;new(type =&gt; 'main');
    $archive_db = Rose::DB-&gt;new(type =&gt; 'archive');
</pre>
<p>If there is only one database type, then all Rose::DB objects can be instantiated with a bare constructor call like this:</p>

<pre>    $db = Rose::DB-&gt;new;
</pre>
<p>Again, remember that this is just one of many possible uses of domain and type. Arbitrarily complex scenarios can be created by nesting namespaces within one or both parameters (much like how Perl uses &quot;::&quot; to create a multi-level namespace from single strings).</p>
<p>The important point is the abstraction of data sources so they can be identified and referred to using a vocabulary that is entirely independent of the actual DSN (data source names) used by DBI behind the scenes.</p> <h3>Database Handle Life-Cycle Management</h3>
<p>When a Rose::DB object is destroyed while it contains an active DBI database handle, the handle is explicitly disconnected before destruction. Rose::DB supports a simple retain/release reference-counting system which allows a database handle to out-live its parent Rose::DB object.</p>
<p>In the simplest case, Rose::DB could be used for its data source abstractions features alone. For example, transiently creating a Rose::DB and then retaining its DBI database handle before it is destroyed:</p>

<pre>    $main_dbh = Rose::DB-&gt;new(type =&gt; 'main')-&gt;retain_dbh 
                  or die Rose::DB-&gt;error;
    $aux_dbh  = Rose::DB-&gt;new(type =&gt; 'aux')-&gt;retain_dbh  
                  or die Rose::DB-&gt;error;
</pre>
<p>If the database handle was simply extracted via the dbh method instead of retained with retain_dbh, it would be disconnected by the time the statement completed.</p>

<pre>    # WRONG: $dbh will be disconnected immediately after the assignment!
    $dbh = Rose::DB-&gt;new(type =&gt; 'main')-&gt;dbh or die Rose::DB-&gt;error;
</pre> <h3>Vendor-Specific Column Value Parsing and Formatting</h3>
<p>Certain semantically identical column types are handled differently in different databases. Date and time columns are good examples. Although many databases store month, day, year, hours, minutes, and seconds using a &quot;datetime&quot; column type, there will likely be significant differences in how each of those databases expects to receive such values, and how they're returned.</p>
<p>Rose::DB is responsible for converting the wide range of vendor-specific column values for a particular column type into a single form that is convenient for use within Perl code. Rose::DB also handles the opposite task, taking input from the Perl side and converting it into the appropriate format for a specific database. Not all column types that exist in the supported databases are handled by Rose::DB, but support will expand in the future.</p>
<p>Many column types are specific to a single database and do not exist elsewhere. When it is reasonable to do so, vendor-specific column types may be &quot;emulated&quot; by Rose::DB for the benefit of other databases. For example, an ARRAY value may be stored as a specially formatted string in a VARCHAR field in a database that does not have a native ARRAY column type.</p>
<p>Rose::DB does <b>NOT</b> attempt to present a unified column type system, however. If a column type does not exist in a particular kind of database, there should be no expectation that Rose::DB will be able to parse and format that value type on behalf of that database.</p> <h3>High-Level Transaction Support</h3>
<p>Transactions may be started, committed, and rolled back in a variety of ways using the DBI database handle directly. Rose::DB provides wrappers to do the same things, but with different error handling and return values. There's also a method (do_transaction) that will execute arbitrary code within a single transaction, automatically handling rollback on failure and commit on success.</p> <h2>SUBCLASSING</h2>
<p>Subclassing is <b>strongly encouraged</b> and generally works as expected. (See the tutorial for a complete example.) There is, however, the question of how class data is shared with subclasses. Here's how it works for the various pieces of class data.</p>
<dl> 
<dt><b>alias_db</b>, <b>modify_db</b>, <b>register_db</b>, <b>unregister_db</b>, <b>unregister_domain</b></dt> 
<dd>By default, all subclasses share the same data source &quot;registry&quot; with Rose::DB. To provide a private registry for your subclass (the recommended approach), see the example in the documentation for the registry method below.</dd> 
<dt><b>default_domain</b>, <b>default_type</b></dt> 
<dd>If called with no arguments, and if the attribute was never set for this class, then a left-most, breadth-first search of the parent classes is initiated. The value returned is taken from first parent class encountered that has ever had this attribute set. <p>(These attributes use the inheritable_scalar method type as defined in Rose::Class::MakeMethods::Generic.)</p> </dd> 
<dt><b>driver_class, default_connect_options</b></dt> 
<dd>These hashes of attributes are inherited by subclasses using a one-time, shallow copy from a superclass. Any subclass that accesses or manipulates the hash in any way will immediately get its own private copy of the hash <i>as it exists in the superclass at the time of the access or manipulation</i>. <p>The superclass from which the hash is copied is the closest (&quot;least super&quot;) class that has ever accessed or manipulated this hash. The copy is a &quot;shallow&quot; copy, duplicating only the keys and values. Reference values are not recursively copied.</p> <p>Setting to hash to undef (using the 'reset' interface) will cause it to be re-copied from a superclass the next time it is accessed.</p> <p>(These attributes use the inheritable_hash method type as defined in Rose::Class::MakeMethods::Generic.)</p> </dd>
</dl> <h2>SERIALIZATION</h2>
<p>A Rose::DB object may contain a DBI database handle, and DBI database handles usually don't survive the serialize process intact. Rose::DB objects also hide database passwords inside closures, which also don't serialize well. In order for a Rose::DB object to survive serialization, custom hooks are required.</p>
<p>Rose::DB has hooks for the Storable serialization module, but there is an important caveat. Since Rose::DB objects are blessed into a dynamically generated class (derived from the driver class), you must load your Rose::DB-derived class with all its registered data sources before you can successfully thaw a frozen Rose::DB-derived object. Here's an example.</p>
<p>Imagine that this is your Rose::DB-derived class:</p>

<pre>    package My::DB;
    use Rose::DB;
    our @ISA = qw(Rose::DB);
    My::DB-&gt;register_db(
      domain   =&gt; 'dev',
      type     =&gt; 'main',
      driver   =&gt; 'Pg',
      ...
    );
    My::DB-&gt;register_db(
      domain   =&gt; 'prod',
      type     =&gt; 'main',
      driver   =&gt; 'Pg',
      ...
    );
    My::DB-&gt;default_domain('dev');
    My::DB-&gt;default_type('main');
</pre>
<p>In one program, a &quot;My::DB&quot; object is frozen using Storable:</p>

<pre>    # my_freeze_script.pl
    use My::DB;
    use Storable qw(nstore);
    # Create My::DB object
    $db = My::DB-&gt;new(domain =&gt; 'dev', type =&gt; 'main');
    # Do work...
    $db-&gt;dbh-&gt;db('CREATE TABLE some_table (...)');
    ...
    # Serialize $db and store it in frozen_data_file
    nstore($db, 'frozen_data_file');
</pre>
<p>Now another program wants to thaw out that &quot;My::DB&quot; object and use it. To do so, it must be sure to load the My::DB module (which registers all its data sources when loaded) <i>before</i> attempting to deserialize the &quot;My::DB&quot; object serialized by &quot;my_freeze_script.pl&quot;.</p>

<pre>    # my_thaw_script.pl
    # IMPORTANT: load db modules with all data sources registered before
    #            attempting to deserialize objects of this class.
    use My::DB; 
    use Storable qw(retrieve);
    # Retrieve frozen My::DB object from frozen_data_file
    $db = retrieve('frozen_data_file');
    # Do work...
    $db-&gt;dbh-&gt;db('DROP TABLE some_table');
    ...
</pre>
<p>Note that this rule about loading a Rose::DB-derived class with all its data sources registered prior to deserializing such an object only applies if the serialization was done in a different process. If you freeze and thaw within the same process, you don't have to worry about it.</p> <h2>ENVIRONMENT</h2>
<p>There are two ways to alter the initial Rose::DB data source registry.</p>
<ul> <li>The ROSEDB_DEVINIT file or module, which can add, modify, or remove data sources and alter the default domain and type.</li> <li>The ROSEDBRC file, which can modify existing data sources.</li>
</ul> <h3>ROSEDB_DEVINIT</h3>
<p>The &quot;ROSEDB_DEVINIT&quot; file or module is used during development, usually to set up data sources for a particular developer's database or project. If the &quot;ROSEDB_DEVINIT&quot; environment variable is set, it should be the name of a Perl module or file. If it is a Perl module and that module has a fixup() subroutine, it will be called as a class method after the module is loaded.</p>
<p>If the &quot;ROSEDB_DEVINIT&quot; environment variable is not set, or if the specified file does not exist or has errors, then it defaults to the package name &quot;Rose::DB::Devel::Init::username&quot;, where &quot;username&quot; is the account name of the current user.</p>
<p><b>Note:</b> if the <b>getpwuid()</b> function is unavailable (as is often the case on Windows versions of perl) then this default does not apply and the loading of the module named &quot;Rose::DB::Devel::Init::username&quot; is not attempted.</p>
<p>The &quot;ROSEDB_DEVINIT&quot; file or module may contain arbitrary Perl code which will be loaded and evaluated in the context of Rose::DB. Example:</p>

<pre>    Rose::DB-&gt;default_domain('development');
    Rose::DB-&gt;modify_db(domain   =&gt; 'development', 
                        type     =&gt; 'main_db',
                        database =&gt; 'main',
                        username =&gt; 'jdoe',
                        password =&gt; 'mysecret');
    1;
</pre>
<p>Remember to end the file with a true value.</p>
<p>The &quot;ROSEDB_DEVINIT&quot; file or module must be read explicitly by calling the auto_load_fixups class method.</p> <h3>ROSEDBRC</h3>
<p>The &quot;ROSEDBRC&quot; file contains configuration &quot;fix-up&quot; information. This file is most often used to dynamically set passwords that are too sensitive to be included directly in the source code of a Rose::DB-derived class.</p>
<p>The path to the fix-up file is determined by the &quot;ROSEDBRC&quot; environment variable. If this variable is not set, or if the file it points to does not exist, then it defaults to &quot;/etc/rosedbrc&quot;.</p>
<p>This file should be in YAML format. To read this file, you must have either YAML::Syck or some reasonably modern version of YAML installed (0.66 or later recommended). YAML::Syck will be preferred if both are installed.</p>
<p>The &quot;ROSEDBRC&quot; file's contents have the following structure:</p>

<pre>    ---
    somedomain:
        sometype:
            somemethod: somevalue
    ---
    otherdomain:
        othertype:
            othermethod: othervalue
</pre>
<p>Each entry modifies an existing registered data source. Any valid registry entry object method can be used (in place of &quot;somemethod&quot; and &quot;othermethod&quot; in the YAML example above).</p>
<p>This file must be read explicitly by calling the auto_load_fixups class method <i>after</i> setting up all your data sources. Example:</p>

<pre>    package My::DB;
    use Rose::DB;
    our @ISA = qw(Rose::DB);
    __PACKAGE__-&gt;use_private_registry;
    # Register all data sources
    __PACKAGE__-&gt;register_db(
      domain   =&gt; 'development',
      type     =&gt; 'main',
      driver   =&gt; 'Pg',
      database =&gt; 'dev_db',
      host     =&gt; 'localhost',
      username =&gt; 'devuser',
      password =&gt; 'mysecret',
    );
    ...
    # Load fix-up files, if any
    __PACKAGE__-&gt;auto_load_fixups;
</pre> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>alias_db PARAMS</b></dt> 
<dd>Make one data source an alias for another by pointing them both to the same registry entry. PARAMS are name/value pairs that must include domain and type values for both the source and alias parameters. Example:  <pre>    Rose::DB-&gt;alias_db(source =&gt; { domain =&gt; 'dev', type =&gt; 'main' },
                       alias  =&gt; { domain =&gt; 'dev', type =&gt; 'aux' });
    </pre> <p>This makes the &quot;dev/aux&quot; data source point to the same registry entry as the &quot;dev/main&quot; data source. Modifications to either registry entry (via modify_db) will be reflected in both.</p> </dd> 
<dt><b>auto_load_fixups</b></dt> 
<dd>Attempt to load both the YAML-based ROSEDBRC and Perl-based ROSEDB_DEVINIT fix-up files, if any exist, in that order. The ROSEDBRC file will modify the data source registry of the calling class. See the ENVIRONMENT section above for more information.</dd> 
<dt><b>db_cache [CACHE]</b></dt> 
<dd>Get or set the Rose::DB::Cache-derived object used to cache Rose::DB objects on behalf of this class. If no such object exists, a new cache object of db_cache_class class will be created, stored, and returned.</dd> 
<dt><b>db_cache_class [CLASS]</b></dt> 
<dd>Get or set the name of the Rose::DB::Cache-derived class used to cache Rose::DB objects on behalf of this class. The default value is Rose::DB::Cache.</dd> 
<dt><b>db_exists PARAMS</b></dt> 
<dd>Returns true of the data source specified by PARAMS is registered, false otherwise. PARAMS are name/value pairs for &quot;domain&quot; and &quot;type&quot;. If they are omitted, they default to default_domain and default_type, respectively. If default values do not exist, a fatal error will occur. If a single value is passed instead of name/value pairs, it is taken as the value of the &quot;type&quot; parameter.</dd> 
<dt><b>default_connect_options [HASHREF | PAIRS]</b></dt> 
<dd>Get or set the default DBI connect options hash. If a reference to a hash is passed, it replaces the default connect options hash. If a series of name/value pairs are passed, they are added to the default connect options hash. <p>The default set of default connect options is:</p>  <pre>    AutoCommit =&gt; 1,
    RaiseError =&gt; 1,
    PrintError =&gt; 1,
    ChopBlanks =&gt; 1,
    Warn       =&gt; 0,
    </pre> <p>See the connect_options object method for more information on how the default connect options are used.</p> </dd> 
<dt><b>default_domain [DOMAIN]</b></dt> 
<dd>Get or set the default data source domain. See the &quot;Data Source Abstraction&quot; section for more information on data source domains.</dd> 
<dt><b>default_type [TYPE]</b></dt> 
<dd>Get or set the default data source type. See the &quot;Data Source Abstraction&quot; section for more information on data source types.</dd> 
<dt><b>driver_class DRIVER [, CLASS]</b></dt> 
<dd>Get or set the subclass used for DRIVER. The DRIVER argument is automatically converted to lowercase. (Driver names are effectively case-insensitive.)  <pre>    $class = Rose::DB-&gt;driver_class('Pg');      # get
    Rose::DB-&gt;driver_class('pg' =&gt; 'MyDB::Pg'); # set
    </pre> <p>The default mapping of driver names to class names is as follows:</p>  <pre>    mysql    -&gt; Rose::DB::MySQL
    mariadb  -&gt; Rose::DB::MariaDB
    pg       -&gt; Rose::DB::Pg
    informix -&gt; Rose::DB::Informix
    sqlite   -&gt; Rose::DB::SQLite
    oracle   -&gt; Rose::DB::Oracle
    generic  -&gt; Rose::DB::Generic
    </pre> <p>The class mapped to the special driver name &quot;generic&quot; will be used for any driver name that does not have an entry in the map.</p> <p>See the documentation for the new method for more information on how the driver influences the class of objects returned by the constructor.</p> </dd> 
<dt><b>default_keyword_function_calls [BOOL]</b></dt> 
<dd>Get or set a boolean default value for the keyword_function_calls object attribute. Defaults to the value of the &quot;ROSE_DB_KEYWORD_FUNCTION_CALLS&quot; environment variable, it set to a defined value, or false otherwise.</dd> 
<dt><b>modify_db PARAMS</b></dt> 
<dd>Modify a data source, setting the attributes specified in PARAMS, where PARAMS are name/value pairs. Any Rose::DB object method that sets a data source configuration value is a valid parameter name.  <pre>    # Set new username for data source identified by domain and type
    Rose::DB-&gt;modify_db(domain   =&gt; 'test', 
                        type     =&gt; 'main',
                        username =&gt; 'tester');
    </pre> <p>PARAMS should include values for both the &quot;type&quot; and &quot;domain&quot; parameters since these two attributes are used to identify the data source. If they are omitted, they default to default_domain and default_type, respectively. If default values do not exist, a fatal error will occur. If there is no data source defined for the specified &quot;type&quot; and &quot;domain&quot;, a fatal error will occur.</p> </dd> 
<dt><b>prepare_cache_for_apache_fork</b></dt> 
<dd>This is a convenience method that is equivalent to the following call:  <pre>    Rose::DB-&gt;db_cache-&gt;prepare_for_apache_fork()
    </pre> <p>Any arguments passed to this method are passed on to the call to the db_cache's prepare_for_apache_fork method.</p> <p>Please read the Rose::DB::Cache documentation, particularly the documentation for the use_cache_during_apache_startup method for more information.</p> </dd> 
<dt><b>register_db PARAMS</b></dt> 
<dd>Registers a new data source with the attributes specified in PARAMS, where PARAMS are name/value pairs. Any Rose::DB object method that sets a data source configuration value is a valid parameter name. <p>PARAMS <b>must</b> include a value for the &quot;driver&quot; parameter. If the &quot;type&quot; or &quot;domain&quot; parameters are omitted or undefined, they default to the return values of the default_type and default_domain class methods, respectively.</p> <p>The &quot;type&quot; and &quot;domain&quot; are used to identify the data source. If either one is missing, a fatal error will occur. See the &quot;Data Source Abstraction&quot; section for more information on data source types and domains.</p> <p>The &quot;driver&quot; is used to determine which class objects will be blessed into by the Rose::DB constructor, new. The driver name is automatically converted to lowercase. If it is missing, a fatal error will occur.</p> <p>In most deployment scenarios, register_db is called early in the compilation process to ensure that the registered data sources are available when the &quot;real&quot; code runs.</p> <p>Database registration can be included directly in your Rose::DB subclass. This is the recommended approach. Example:</p>  <pre>    package My::DB;
    use Rose::DB;
    our @ISA = qw(Rose::DB);
    # Use a private registry for this class
    __PACKAGE__-&gt;use_private_registry;
    # Register data sources
    My::DB-&gt;register_db(
      domain   =&gt; 'development',
      type     =&gt; 'main',
      driver   =&gt; 'Pg',
      database =&gt; 'dev_db',
      host     =&gt; 'localhost',
      username =&gt; 'devuser',
      password =&gt; 'mysecret',
    );
    My::DB-&gt;register_db(
      domain   =&gt; 'production',
      type     =&gt; 'main',
      driver   =&gt; 'Pg',
      database =&gt; 'big_db',
      host     =&gt; 'dbserver.acme.com',
      username =&gt; 'dbadmin',
      password =&gt; 'prodsecret',
    );
    ...
    </pre> <p>Another possible approach is to consolidate data source registration in a single module which is then &quot;use&quot;ed early on in the code path. For example, imagine a mod_perl web server environment:</p>  <pre>    # File: MyCorp/DataSources.pm
    package MyCorp::DataSources;
    My::DB-&gt;register_db(
      domain   =&gt; 'development',
      type     =&gt; 'main',
      driver   =&gt; 'Pg',
      database =&gt; 'dev_db',
      host     =&gt; 'localhost',
      username =&gt; 'devuser',
      password =&gt; 'mysecret',
    );
    My::DB-&gt;register_db(
      domain   =&gt; 'production',
      type     =&gt; 'main',
      driver   =&gt; 'Pg',
      database =&gt; 'big_db',
      host     =&gt; 'dbserver.acme.com',
      username =&gt; 'dbadmin',
      password =&gt; 'prodsecret',
    );
    ...
    # File: /usr/local/apache/conf/startup.pl
    use My::DB; # your Rose::DB subclass
    use MyCorp::DataSources; # register all data sources
    ...
    </pre> <p>Data source registration can happen at any time, of course, but it is most useful when all application code can simply assume that all the data sources are already registered. Doing the registration as early as possible (e.g., directly in your Rose::DB subclass, or in a &quot;startup.pl&quot; file that is loaded from an apache/mod_perl web server's &quot;httpd.conf&quot; file) is the best way to create such an environment.</p> <p>Note that the data source registry serves as an <i>initial</i> source of information for Rose::DB objects. Once an object is instantiated, it is independent of the registry. Changes to an object are not reflected in the registry, and changes to the registry are not reflected in existing objects.</p> </dd> 
<dt><b>registry [REGISTRY]</b></dt> 
<dd>Get or set the Rose::DB::Registry-derived object that manages and stores the data source registry. It defaults to an &quot;empty&quot; Rose::DB::Registry object. Remember that setting a new registry will replace the existing registry and all the data sources registered in it. <p>Note that Rose::DB subclasses will inherit the base class's Rose::DB::Registry object and will therefore inherit all existing registry entries and share the same registry namespace as the base class. This may or may not be what you want.</p> <p>In most cases, it's wise to give your subclass its own private registry if it inherits directly from Rose::DB. To do that, just set a new registry object in your subclass. Example:</p>  <pre>    package My::DB;
    use Rose::DB;
    our @ISA = qw(Rose::DB);
    # Create a private registry for this class:
    #
    # either explicitly:
    # use Rose::DB::Registry;
    # __PACKAGE__-&gt;registry(Rose::DB::Registry-&gt;new);
    #
    # or use the convenience method:
    __PACKAGE__-&gt;use_private_registry;
    ...
    </pre> <p>Further subclasses of &quot;My::DB&quot; may then inherit its registry object, if desired, or may create their own private registries in the manner shown above.</p> </dd> 
<dt><b>unregister_db PARAMS</b></dt> 
<dd>Unregisters the data source having the &quot;type&quot; and &quot;domain&quot; specified in PARAMS, where PARAMS are name/value pairs. Returns true if the data source was unregistered successfully, false if it did not exist in the first place. Example:  <pre>    Rose::DB-&gt;unregister_db(type =&gt; 'main', domain =&gt; 'test');
    </pre> <p>PARAMS <b>must</b> include values for both the &quot;type&quot; and &quot;domain&quot; parameters since these two attributes are used to identify the data source. If either one is missing, a fatal error will occur.</p> <p>Unregistering a data source removes all knowledge of it. This may be harmful to any existing Rose::DB objects that are associated with that data source.</p> </dd> 
<dt><b>unregister_domain DOMAIN</b></dt> 
<dd>Unregisters an entire domain. Returns true if the domain was unregistered successfully, false if it did not exist in the first place. Example:  <pre>    Rose::DB-&gt;unregister_domain('test');
    </pre> <p>Unregistering a domain removes all knowledge of all of the data sources that existed under it. This may be harmful to any existing Rose::DB objects that are associated with any of those data sources.</p> </dd> 
<dt><b>use_cache_during_apache_startup [BOOL]</b></dt> 
<dd>This is a convenience method that is equivalent to the following call:  <pre>    Rose::DB-&gt;db_cache-&gt;use_cache_during_apache_startup(...)
    </pre> <p>The boolean argument passed to this method is passed on to the call to the db_cache's use_cache_during_apache_startup method.</p> <p>Please read the Rose::DB::Cache's use_cache_during_apache_startup documentation for more information.</p> </dd> 
<dt><b>use_private_registry</b></dt> 
<dd>This method is used to give a class its own private registry. In other words, this:  <pre>    __PACKAGE__-&gt;use_private_registry;
    </pre> <p>is roughly equivalent to this:</p>  <pre>    use Rose::DB::Registry;
    __PACKAGE__-&gt;registry(Rose::DB::Registry-&gt;new);
    </pre> </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Constructs a new object based on PARAMS, where PARAMS are name/value pairs. Any object method is a valid parameter name. Example:  <pre>    $db = Rose::DB-&gt;new(type =&gt; 'main', domain =&gt; 'qa');
    </pre> <p>If a single argument is passed to new, it is used as the &quot;type&quot; value:</p>  <pre>    $db = Rose::DB-&gt;new(type =&gt; 'aux'); 
    $db = Rose::DB-&gt;new('aux'); # same thing
    </pre> <p>Each Rose::DB object is associated with a particular data source, defined by the type and domain values. If these are not part of PARAMS, then the default values are used. If you do not want to use the default values for the type and domain attributes, you should specify them in the constructor PARAMS.</p> <p>The default type and domain can be set using the default_type and default_domain class methods. See the &quot;Data Source Abstraction&quot; section for more information on data sources.</p> <p>Object attributes are set based on the registry entry specified by the &quot;type&quot; and &quot;domain&quot; parameters. This registry entry must exist or a fatal error will occur (with one exception; see below). Any additional PARAMS will override the values taken from the registry entry.</p> <p>If &quot;type&quot; and &quot;domain&quot; parameters are not passed, but a &quot;driver&quot; parameter is passed, then a new &quot;empty&quot; object will be returned. Examples:</p>  <pre>    # This is ok, even if no registered data sources exist
    $db = Rose::DB-&gt;new(driver =&gt; 'sqlite');
    </pre> <p>The object returned by new will be derived from a database-specific driver class, chosen based on the driver value of the selected data source. If there is no registered data source for the specified type and domain, a fatal error will occur.</p> <p>The default driver-to-class mapping is as follows:</p>  <pre>    pg       -&gt; Rose::DB::Pg
    mysql    -&gt; Rose::DB::MySQL
    mariadb  -&gt; Rose::DB::MariaDB
    informix -&gt; Rose::DB::Informix
    oracle   -&gt; Rose::DB::Oracle
    sqlite   -&gt; Rose::DB::SQLite
    </pre> <p>You can change this mapping with the driver_class class method.</p> </dd> 
<dt><b>new_or_cached PARAMS</b></dt> 
<dd>Constructs or returns a Rose::DB object based on PARAMS, where PARAMS are any name/value pairs that can be passed to the new method. If the db_cache's get_db method returns an existing Rose::DB object that matches PARAMS, then it is returned. Otherwise, a new Rose::DB object is created, stored in the db_cache, then returned. <p>See the Rose::DB::Cache documentation to learn about the cache API and the default implementation.</p> </dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>begin_work</b></dt> 
<dd>Attempt to start a transaction by calling the begin_work method on the DBI database handle. <p>If necessary, the database handle will be constructed and connected to the current data source. If this fails, undef is returned. If there is no registered data source for the current &quot;type&quot; and &quot;domain&quot;, a fatal error will occur.</p> <p>If the &quot;AutoCommit&quot; database handle attribute is false, the handle is assumed to already be in a transaction and Rose::DB::Constants::IN_TRANSACTION (-1) is returned. If the call to DBI's begin_work method succeeds, 1 is returned. If it fails, undef is returned.</p> </dd> 
<dt><b>commit</b></dt> 
<dd>Attempt to commit the current transaction by calling the commit method on the DBI database handle. If the DBI database handle does not exist or is not connected, 0 is returned. <p>If the &quot;AutoCommit&quot; database handle attribute is true, the handle is assumed to not be in a transaction and Rose::DB::Constants::IN_TRANSACTION (-1) is returned. If the call to DBI's commit method succeeds, 1 is returned. If it fails, undef is returned.</p> </dd> 
<dt><b>connect</b></dt> 
<dd>Constructs and connects the DBI database handle for the current data source, calling dbi_connect to create a new DBI database handle if none exists. If there is no registered data source for the current type and domain, a fatal error will occur. <p>If any post_connect_sql statement failed to execute, the database handle is disconnected and then discarded.</p> <p>If the database handle returned by dbi_connect was originally connected by another Rose::DB-derived object (e.g., if a subclass's custom implementation of dbi_connect calls DBI's connect_cached method) then the post_connect_sql statements will not be run, nor will any custom DBI attributes be applied (e.g., Rose::DB::MySQL's mysql_enable_utf8 attribute).</p> <p>Returns true if the database handle was connected successfully and all post_connect_sql statements (if any) were run successfully, false otherwise.</p> </dd> 
<dt><b>connect_option NAME [, VALUE]</b></dt> 
<dd>Get or set a single connection option. Example:  <pre>    $val = $db-&gt;connect_option('RaiseError'); # get
    $db-&gt;connect_option(AutoCommit =&gt; 1);     # set
    </pre> <p>Connection options are name/value pairs that are passed in a hash reference as the fourth argument to the call to DBI-&gt;<b>connect()</b>. See the DBI documentation for descriptions of the various options.</p> </dd> 
<dt><b>connect_options [HASHREF | PAIRS]</b></dt> 
<dd>Get or set the DBI connect options hash. If a reference to a hash is passed, it replaces the connect options hash. If a series of name/value pairs are passed, they are added to the connect options hash. <p>Returns a reference to the connect options has in scalar context, or a list of name/value pairs in list context.</p> </dd> 
<dt><b>dbh [DBH]</b></dt> 
<dd>Get or set the DBI database handle connected to the current data source. If the database handle does not exist or was created in another process or thread, this method will discard the old database handle (if any) and dbi_connect will be called to create a new one. <p>Returns undef if the database handle could not be constructed and connected. If there is no registered data source for the current &quot;type&quot; and &quot;domain&quot;, a fatal error will occur.</p> <p>Note: when setting this attribute, you <i>must</i> pass in a DBI database handle that has the same driver as the object. For example, if the driver is &quot;mysql&quot; then the DBI database handle must be connected to a MySQL database. Passing in a mismatched database handle will cause a fatal error.</p> </dd> 
<dt><b>dbi_connect [ARGS]</b></dt> 
<dd>This method calls DBI-&gt;connect(...), passing all ARGS and returning all values. This method has no affect on the internal state of the object. Use the connect method to create and store a new database handle in the object. <p>Override this method in your Rose::DB subclass if you want to use a different method (e.g. DBI-&gt;<b>connect_cached()</b>) to create database handles.</p> </dd> 
<dt><b>disconnect</b></dt> 
<dd>Decrements the reference count for the database handle and disconnects it if the reference count is zero and if the database handle was originally connected by this object. (This may not be the case if, say, a subclass's custom implementation of dbi_connect calls DBI's connect_cached method.) Regardless of the reference count, it sets the dbh attribute to undef. <p>Returns true if all pre_disconnect_sql statements (if any) were run successfully and the database handle was disconnected successfully (or if it was simply set to undef), false otherwise.</p> <p>The database handle will not be disconnected if any pre_disconnect_sql statement fails to execute, and the pre_disconnect_sql is not run unless the handle is going to be disconnected.</p> </dd> 
<dt><b>do_transaction CODE [, ARGS]</b></dt> 
<dd>Execute arbitrary code within a single transaction, rolling back if any of the code fails, committing if it succeeds. CODE should be a code reference. It will be called with any arguments passed to do_transaction after the code reference. Example:  <pre>    # Transfer $100 from account id 5 to account id 9
    $db-&gt;do_transaction(sub
    {
      my($amt, $id1, $id2) = @_;
      my $dbh = $db-&gt;dbh or die $db-&gt;error;
      # Transfer $amt from account id $id1 to account id $id2
      $dbh-&gt;do(&quot;UPDATE acct SET bal = bal - $amt WHERE id = $id1&quot;);
      $dbh-&gt;do(&quot;UPDATE acct SET bal = bal + $amt WHERE id = $id2&quot;);
    },
    100, 5, 9) or warn &quot;Transfer failed: &quot;, $db-&gt;error;
    </pre> <p>If the CODE block threw an exception or the transaction could not be started and committed successfully, then undef is returned and the exception thrown is available in the error attribute. Otherwise, a true value is returned.</p> </dd> 
<dt><b>error [MSG]</b></dt> 
<dd>Get or set the error message associated with the last failure. If a method fails, check this attribute to get the reason for the failure in the form of a text message.</dd> 
<dt><b>has_dbh</b></dt> 
<dd>Returns true if the object has a DBI database handle (dbh), false if it does not.</dd> 
<dt><b>has_primary_key [ TABLE | PARAMS ]</b></dt> 
<dd>Returns true if the specified table has a primary key (as determined by the primary_key_column_names method), false otherwise. <p>The arguments are the same as those for the primary_key_column_names method: either a table name or name/value pairs specifying &quot;table&quot;, &quot;catalog&quot;, and &quot;schema&quot;. The &quot;catalog&quot; and &quot;schema&quot; parameters are optional and default to the return values of the catalog and schema methods, respectively. See the documentation for the primary_key_column_names for more information.</p> </dd> 
<dt><b>in_transaction</b></dt> 
<dd>Return true if the dbh is currently in the middle of a transaction, false (but defined) if it is not. If no dbh exists, then undef is returned.</dd> 
<dt><b>init_db_info</b></dt> 
<dd>Initialize data source configuration information based on the current values of the type and domain attributes by pulling data from the corresponding registry entry. If there is no registered data source for the current type and domain, a fatal error will occur. init_db_info is called as part of the new and connect methods.</dd> 
<dt><b>insertid_param</b></dt> 
<dd>Returns the name of the DBI statement handle attribute that contains the auto-generated unique key created during the last insert operation. Returns undef if the current data source does not support this attribute.</dd> 
<dt><b>keyword_function_calls [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not any string that looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) will be treated as a &quot;keyword&quot; by the various format_* methods. Defaults to the value returned by the default_keyword_function_calls class method.</dd> 
<dt><b>last_insertid_from_sth STH</b></dt> 
<dd>Given a DBI statement handle, returns the value of the auto-generated unique key created during the last insert operation. This value may be undefined if this feature is not supported by the current data source.</dd> 
<dt><b>list_tables</b></dt> 
<dd>Returns a list (in list context) or reference to an array (in scalar context) of tables in the database. The current catalog and schema are honored.</dd> 
<dt><b>quote_column_name NAME</b></dt> 
<dd>Returns the column name NAME appropriately quoted for use in an SQL statement. (Note that &quot;appropriate&quot; quoting may mean no quoting at all.)</dd> 
<dt><b>release_dbh</b></dt> 
<dd>Decrements the reference count for the DBI database handle, if it exists. Returns 0 if the database handle does not exist. <p>If the reference count drops to zero, the database handle is disconnected. Keep in mind that the Rose::DB object itself will increment the reference count when the database handle is connected, and decrement it when disconnect is called.</p> <p>Returns true if the reference count is not 0 or if all pre_disconnect_sql statements (if any) were run successfully and the database handle was disconnected successfully, false otherwise.</p> <p>The database handle will not be disconnected if any pre_disconnect_sql statement fails to execute, and the pre_disconnect_sql is not run unless the handle is going to be disconnected.</p> <p>See the &quot;Database Handle Life-Cycle Management&quot; section for more information on the retain/release system.</p> </dd> 
<dt><b>retain_dbh</b></dt> 
<dd>Returns the connected DBI database handle after incrementing the reference count. If the database handle does not exist or is not already connected, this method will do everything necessary to do so. <p>Returns undef if the database handle could not be constructed and connected. If there is no registered data source for the current type and domain, a fatal error will occur.</p> <p>See the &quot;Database Handle Life-Cycle Management&quot; section for more information on the retain/release system.</p> </dd> 
<dt><b>rollback</b></dt> 
<dd>Roll back the current transaction by calling the rollback method on the DBI database handle. If the DBI database handle does not exist or is not connected, 0 is returned. <p>If the call to DBI's rollback method succeeds or if auto-commit is enabled, 1 is returned. If it fails, undef is returned.</p> </dd>
</dl> <h3>Data Source Configuration</h3>
<p>Not all databases will use all of these values. Values that are not supported are simply ignored.</p>
<dl> 
<dt><b>autocommit [VALUE]</b></dt> 
<dd>Get or set the value of the &quot;AutoCommit&quot; connect option and DBI handle attribute. If a VALUE is passed, it will be set in both the connect options hash and the current database handle, if any. Returns the value of the &quot;AutoCommit&quot; attribute of the database handle if it exists, or the connect option otherwise. <p>This method should not be mixed with the connect_options method in calls to register_db or modify_db since connect_options will overwrite <i>all</i> the connect options with its argument, and neither register_db nor modify_db guarantee the order that its parameters will be evaluated.</p> </dd> 
<dt><b>catalog [CATALOG]</b></dt> 
<dd>Get or set the database catalog name. This setting is only relevant to databases that support the concept of catalogs.</dd> 
<dt><b>connect_options [HASHREF | PAIRS]</b></dt> 
<dd>Get or set the options passed in a hash reference as the fourth argument to the call to DBI-&gt;<b>connect()</b>. See the DBI documentation for descriptions of the various options. <p>If a reference to a hash is passed, it replaces the connect options hash. If a series of name/value pairs are passed, they are added to the connect options hash.</p> <p>Returns a reference to the hash of options in scalar context, or a list of name/value pairs in list context.</p> <p>When init_db_info is called for the first time on an object (either in isolation or as part of the connect process), the connect options are merged with the default_connect_options. The defaults are overridden in the case of a conflict. Example:</p>  <pre>    Rose::DB-&gt;register_db(
      domain   =&gt; 'development',
      type     =&gt; 'main',
      driver   =&gt; 'Pg',
      database =&gt; 'dev_db',
      host     =&gt; 'localhost',
      username =&gt; 'devuser',
      password =&gt; 'mysecret',
      connect_options =&gt;
      {
        RaiseError =&gt; 0, 
        AutoCommit =&gt; 0,
      }
    );
    # Rose::DB-&gt;default_connect_options are:
    #
    # AutoCommit =&gt; 1,
    # ChopBlanks =&gt; 1,
    # PrintError =&gt; 1,
    # RaiseError =&gt; 1,
    # Warn       =&gt; 0,
    # The object's connect options are merged with default options 
    # since new() will trigger the first call to init_db_info()
    # for this object
    $db = Rose::DB-&gt;new(domain =&gt; 'development', type =&gt; 'main');
    # $db-&gt;connect_options are:
    #
    # AutoCommit =&gt; 0,
    # ChopBlanks =&gt; 1,
    # PrintError =&gt; 1,
    # RaiseError =&gt; 0,
    # Warn       =&gt; 0,
    $db-&gt;connect_options(TraceLevel =&gt; 2); # Add an option
    # $db-&gt;connect_options are now:
    #
    # AutoCommit =&gt; 0,
    # ChopBlanks =&gt; 1,
    # PrintError =&gt; 1,
    # RaiseError =&gt; 0,
    # TraceLevel =&gt; 2,
    # Warn       =&gt; 0,
    # The object's connect options are NOT re-merged with the default 
    # connect options since this will trigger the second call to 
    # init_db_info(), not the first
    $db-&gt;connect or die $db-&gt;error; 
    # $db-&gt;connect_options are still:
    #
    # AutoCommit =&gt; 0,
    # ChopBlanks =&gt; 1,
    # PrintError =&gt; 1,
    # RaiseError =&gt; 0,
    # TraceLevel =&gt; 2,
    # Warn       =&gt; 0,
    </pre> </dd> 
<dt><b>database [NAME]</b></dt> 
<dd>Get or set the database name used in the construction of the DSN used in the DBI connect call.</dd> 
<dt><b>domain [DOMAIN]</b></dt> 
<dd>Get or set the data source domain. See the &quot;Data Source Abstraction&quot; section for more information on data source domains.</dd> 
<dt><b>driver [DRIVER]</b></dt> 
<dd>Get or set the driver name. The driver name can only be set during object construction (i.e., as an argument to new) since it determines the object class. After the object is constructed, setting the driver to anything other than the same value it already has will cause a fatal error. <p>Even in the call to new, setting the driver name explicitly is not recommended. Instead, specify the driver when calling register_db for each data source and allow the driver to be set automatically based on the domain and type.</p> <p>The driver names for the currently supported database types are:</p>  <pre>    pg
    mysql
    mariadb
    informix
    oracle
    sqlite
    </pre> <p>Driver names should only use lowercase letters.</p> </dd> 
<dt><b>dsn [DSN]</b></dt> 
<dd>Get or set the DBI DSN (Data Source Name) passed to the call to DBI's connect method. <p>An attempt is made to parse the new DSN. Any parts successfully extracted are assigned to the corresponding Rose::DB attributes (e.g., host, port, database). If no value could be extracted for an attribute, it is set to undef.</p> <p>If the DSN is never set explicitly, it is built automatically based on the relevant object attributes.</p> <p>If the DSN is set explicitly, but any of host, port, database, schema, or catalog are also provided, either in an object constructor or when the data source is registered, the explicit DSN may be ignored as a new DSN is constructed based on these attributes.</p> </dd> 
<dt><b>handle_error [VALUE]</b></dt> 
<dd>Get or set the value of the &quot;HandleError&quot; connect option and DBI handle attribute. If a VALUE is passed, it will be set in both the connect options hash and the current database handle, if any. Returns the value of the &quot;HandleError&quot; attribute of the database handle if it exists, or the connect option otherwise. <p>This method should not be mixed with the connect_options method in calls to register_db or modify_db since connect_options will overwrite <i>all</i> the connect options with its argument, and neither register_db nor modify_db guarantee the order that its parameters will be evaluated.</p> </dd> 
<dt><b>host [NAME]</b></dt> 
<dd>Get or set the database server host name used in the construction of the DSN which is passed in the DBI connect call.</dd> 
<dt><b>password [PASS]</b></dt> 
<dd>Get or set the password that will be passed to the DBI connect call.</dd> 
<dt><b>port [NUM]</b></dt> 
<dd>Get or set the database server port number used in the construction of the DSN which is passed in the DBI connect call.</dd> 
<dt><b>pre_disconnect_sql [STATEMENTS]</b></dt> 
<dd>Get or set the SQL statements that will be run immediately before disconnecting from the database. STATEMENTS should be a list or reference to an array of SQL statements. Returns a reference to the array of SQL statements in scalar context, or a list of SQL statements in list context. <p>The SQL statements are run in the order that they are supplied in STATEMENTS. If any pre_disconnect_sql statement fails when executed, the subsequent statements are ignored.</p> </dd> 
<dt><b>post_connect_sql [STATEMENTS]</b></dt> 
<dd>Get or set the SQL statements that will be run immediately after connecting to the database. STATEMENTS should be a list or reference to an array of SQL statements. Returns a reference to the array of SQL statements in scalar context, or a list of SQL statements in list context. <p>The SQL statements are run in the order that they are supplied in STATEMENTS. If any post_connect_sql statement fails when executed, the subsequent statements are ignored.</p> </dd> 
<dt><b>primary_key_column_names [ TABLE | PARAMS ]</b></dt> 
<dd>Returns a list (in list context) or reference to an array (in scalar context) of the names of the columns that make up the primary key for the specified table. If the table has no primary key, an empty list (in list context) or reference to an empty array (in scalar context) will be returned. <p>The table may be specified in two ways. If one argument is passed, it is taken as the name of the table. Otherwise, name/value pairs are expected. Valid parameter names are:</p> </dd>
</dl> <dl> 
<dt>&quot;catalog&quot;</dt> 
<dd>The name of the catalog that contains the table. This parameter is optional and defaults to the return value of the catalog method.</dd> 
<dt>&quot;schema&quot;</dt> 
<dd>The name of the schema that contains the table. This parameter is optional and defaults to the return value of the schema method.</dd> 
<dt>&quot;table&quot;</dt> 
<dd>The name of the table. This parameter is required.</dd>
</dl> <p>Case-sensitivity of names is determined by the underlying database. If your database is case-sensitive, then you must pass names to this method with the expected case.</p> <dl> 
<dt><b>print_error [VALUE]</b></dt> 
<dd>Get or set the value of the &quot;PrintError&quot; connect option and DBI handle attribute. If a VALUE is passed, it will be set in both the connect options hash and the current database handle, if any. Returns the value of the &quot;PrintError&quot; attribute of the database handle if it exists, or the connect option otherwise. <p>This method should not be mixed with the connect_options method in calls to register_db or modify_db since connect_options will overwrite <i>all</i> the connect options with its argument, and neither register_db nor modify_db guarantee the order that its parameters will be evaluated.</p> </dd> 
<dt><b>raise_error [VALUE]</b></dt> 
<dd>Get or set the value of the &quot;RaiseError&quot; connect option and DBI handle attribute. If a VALUE is passed, it will be set in both the connect options hash and the current database handle, if any. Returns the value of the &quot;RaiseError&quot; attribute of the database handle if it exists, or the connect option otherwise. <p>This method should not be mixed with the connect_options method in calls to register_db or modify_db since connect_options will overwrite <i>all</i> the connect options with its argument, and neither register_db nor modify_db guarantee the order that its parameters will be evaluated.</p> </dd> 
<dt><b>schema [SCHEMA]</b></dt> 
<dd>Get or set the database schema name. This setting is only useful to databases that support the concept of schemas (e.g., PostgreSQL).</dd> 
<dt><b>server_time_zone [TZ]</b></dt> 
<dd>Get or set the time zone used by the database server software. TZ should be a time zone name that is understood by DateTime::TimeZone. The default value is &quot;floating&quot;. <p>See the DateTime::TimeZone documentation for acceptable values of TZ.</p> </dd> 
<dt><b>type [TYPE]</b></dt> 
<dd>Get or set the data source type. See the &quot;Data Source Abstraction&quot; section for more information on data source types.</dd> 
<dt><b>username [NAME]</b></dt> 
<dd>Get or set the username that will be passed to the DBI connect call.</dd>
</dl> <h3>Value Parsing and Formatting</h3>
<dl> 
<dt><b>format_bitfield BITS [, SIZE]</b></dt> 
<dd>Converts the Bit::Vector object BITS into the appropriate format for the &quot;bitfield&quot; data type of the current data source. If a SIZE argument is provided, the bit field will be padded with the appropriate number of zeros until it is SIZE bits long. If the data source does not have a native &quot;bit&quot; or &quot;bitfield&quot; data type, a character data type may be used to store the string of 1s and 0s returned by the default implementation.</dd> 
<dt><b>format_boolean VALUE</b></dt> 
<dd>Converts VALUE into the appropriate format for the &quot;boolean&quot; data type of the current data source. VALUE is simply evaluated in Perl's scalar context to determine if it's true or false.</dd> 
<dt><b>format_date DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the &quot;date&quot; (month, day, year) data type of the current data source.</dd> 
<dt><b>format_datetime DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the &quot;datetime&quot; (month, day, year, hour, minute, second) data type of the current data source.</dd> 
<dt><b>format_interval DURATION</b></dt> 
<dd>Converts the DateTime::Duration object DURATION into the appropriate format for the interval (years, months, days, hours, minutes, seconds) data type of the current data source. If DURATION is undefined, a DateTime::Duration object, a valid interval keyword (according to validate_interval_keyword), or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified.</dd> 
<dt><b>format_time TIMECLOCK</b></dt> 
<dd>Converts the Time::Clock object TIMECLOCK into the appropriate format for the time (hour, minute, second, fractional seconds) data type of the current data source. Fractional seconds are optional, and the useful precision may vary depending on the data source.</dd> 
<dt><b>format_timestamp DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the timestamp (month, day, year, hour, minute, second, fractional seconds) data type of the current data source. Fractional seconds are optional, and the useful precision may vary depending on the data source.</dd> 
<dt><b>format_timestamp_with_time_zone DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the timestamp with time zone (month, day, year, hour, minute, second, fractional seconds, time zone) data type of the current data source. Fractional seconds are optional, and the useful precision may vary depending on the data source.</dd> 
<dt><b>parse_bitfield BITS [, SIZE]</b></dt> 
<dd>Parse BITS and return a corresponding Bit::Vector object. If SIZE is not passed, then it defaults to the number of bits in the parsed bit string. <p>If BITS is a string of &quot;1&quot;s and &quot;0&quot;s or matches &quot;/^B'[10]+'$/&quot;, then the &quot;1&quot;s and &quot;0&quot;s are parsed as a binary string.</p> <p>If BITS is a string of numbers, at least one of which is in the range 2-9, it is assumed to be a decimal (base 10) number and is converted to a bitfield as such.</p> <p>If BITS matches any of these regular expressions:</p>  <pre>    /^0x/
    /^X'.*'$/
    /^[0-9a-f]+$/
    </pre> <p>it is assumed to be a hexadecimal number and is converted to a bitfield as such.</p> <p>Otherwise, undef is returned.</p> </dd> 
<dt><b>parse_boolean STRING</b></dt> 
<dd>Parse STRING and return a boolean value of 1 or 0. STRING should be formatted according to the data source's native &quot;boolean&quot; data type. The default implementation accepts 't', 'true', 'y', 'yes', and '1' values for true, and 'f', 'false', 'n', 'no', and '0' values for false. <p>If STRING is a valid boolean keyword (according to validate_boolean_keyword) or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;boolean&quot; value.</p> </dd> 
<dt><b>parse_date STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the data source's native &quot;date&quot; (month, day, year) data type. <p>If STRING is a valid date keyword (according to validate_date_keyword) or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;date&quot; value.</p> </dd> 
<dt><b>parse_datetime STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the data source's native &quot;datetime&quot; (month, day, year, hour, minute, second) data type. <p>If STRING is a valid datetime keyword (according to validate_datetime_keyword) or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;datetime&quot; value.</p> </dd> 
<dt><b>parse_interval STRING [, MODE]</b></dt> 
<dd>Parse STRING and return a DateTime::Duration object. STRING should be formatted according to the data source's native &quot;interval&quot; (years, months, days, hours, minutes, seconds) data type. <p>If STRING is a DateTime::Duration object, a valid interval keyword (according to validate_interval_keyword), or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified. Otherwise, undef is returned if STRING could not be parsed as a valid &quot;interval&quot; value.</p> <p>This optional MODE argument determines how math is done on duration objects. If defined, the &quot;end_of_month&quot; setting for each DateTime::Duration object created by this column will have its mode set to MODE. Otherwise, the &quot;end_of_month&quot; parameter will not be passed to the DateTime::Duration constructor.</p> <p>Valid modes are &quot;wrap&quot;, &quot;limit&quot;, and &quot;preserve&quot;. See the documentation for DateTime::Duration for a full explanation.</p> </dd> 
<dt><b>parse_time STRING</b></dt> 
<dd>Parse STRING and return a Time::Clock object. STRING should be formatted according to the data source's native &quot;time&quot; (hour, minute, second, fractional seconds) data type. <p>If STRING is a valid time keyword (according to validate_time_keyword) or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;time&quot; value.</p> </dd> 
<dt><b>parse_timestamp STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the data source's native &quot;timestamp&quot; (month, day, year, hour, minute, second, fractional seconds) data type. Fractional seconds are optional, and the acceptable precision may vary depending on the data source. <p>If STRING is a valid timestamp keyword (according to validate_timestamp_keyword) or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;timestamp&quot; value.</p> </dd> 
<dt><b>parse_timestamp_with_time_zone STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the data source's native &quot;timestamp with time zone&quot; (month, day, year, hour, minute, second, fractional seconds, time zone) data type. Fractional seconds are optional, and the acceptable precision may vary depending on the data source. <p>If STRING is a valid timestamp keyword (according to validate_timestamp_keyword) or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;timestamp with time zone&quot; value.</p> </dd> 
<dt><b>validate_boolean_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the &quot;boolean&quot; data type of the current data source, false otherwise. The default implementation accepts the values &quot;TRUE&quot; and &quot;FALSE&quot;.</dd> 
<dt><b>validate_date_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the &quot;date&quot; (month, day, year) data type of the current data source, false otherwise. The default implementation always returns false.</dd> 
<dt><b>validate_datetime_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the &quot;datetime&quot; (month, day, year, hour, minute, second) data type of the current data source, false otherwise. The default implementation always returns false.</dd> 
<dt><b>validate_interval_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the &quot;interval&quot; (years, months, days, hours, minutes, seconds) data type of the current data source, false otherwise. The default implementation always returns false.</dd> 
<dt><b>validate_time_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the &quot;time&quot; (hour, minute, second, fractional seconds) data type of the current data source, false otherwise. The default implementation always returns false.</dd> 
<dt><b>validate_timestamp_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the &quot;timestamp&quot; (month, day, year, hour, minute, second, fractional seconds) data type of the current data source, false otherwise. The default implementation always returns false.</dd>
</dl> <h2>DEVELOPMENT POLICY</h2>
<p>The Rose development policy applies to this, and all &quot;Rose::*&quot; modules. Please install Rose from CPAN and then run &quot;&quot;perldoc Rose&quot;&quot; for more information.</p> <h2>SUPPORT</h2>
<p>Any Rose::DB questions or problems can be posted to the Rose::DB::Object mailing list. (If the volume ever gets high enough, I'll create a separate list for Rose::DB, but it isn't an issue right now.) To subscribe to the list or view the archives, go here:</p>
<p>&lt;http://groups.google.com/group/rose-db-object&gt;</p>
<p>Although the mailing list is the preferred support mechanism, you can also email the author (see below) or file bugs using the CPAN bug tracking system:</p>
<p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Rose-DB&gt;</p>
<p>There's also a wiki and other resources linked from the Rose project home page:</p>
<p>&lt;http://rosecode.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Kostas Chatzikokolakis, Peter Karman, Brian Duggan, Lucian Dragus, Ask Bjørn Hansen, Sergey Leschenko, Ron Savage, Ferry Hendrikx</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
