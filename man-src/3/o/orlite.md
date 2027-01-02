---
title: "ORLite(3)"
name: "orlite"
section: "3"
letter: "o"
url: "/docs/linux/man/3-orlite/"
description: "ORLite – Extremely light weight SQLite-specific ORM"
---

<p>ORLite – Extremely light weight SQLite-specific ORM</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  
  # Simplest possible usage
  
  use strict;
  use ORLite 'data/sqlite.db';
  
  my @awesome = Foo::Person-&gt;select(
     'where first_name = ?',
     'Adam',
  );
  
  package Bar;
  
  # All available options enabled or specified.
  # Some options shown are mutually exclusive,
  # this code would not actually run.
  
  use ORLite {
      package      =&gt; 'My::ORM',
      file         =&gt; 'data/sqlite.db',
      user_version =&gt; 12,
      readonly     =&gt; 1,
      create       =&gt; sub {
          my $dbh = shift;
          $dbh-&gt;do('CREATE TABLE foo ( bar TEXT NOT NULL )');
      },
      tables       =&gt; [ 'table1', 'table2' ],
      cleanup      =&gt; 'VACUUM',
      prune        =&gt; 1,
  };</code></pre><h2>DESCRIPTION</h2>
<p>SQLite is a light single file SQL database that provides an excellent platform for embedded storage of structured data.</p>
<p>However, while it is superficially similar to a regular server-side SQL database, SQLite has some significant attributes that make using it like a traditional database difficult.</p>
<p>For example, SQLite is extremely fast to connect to compared to server databases (1000 connections per second is not unknown) and is particularly bad at concurrency, as it can only lock transactions at a database-wide level.</p>
<p>This role as a superfast internal data store can clash with the roles and designs of traditional object-relational modules like Class::DBI or DBIx::Class.</p>
<p>What this situation would seem to need is an object-relation system that is designed specifically for SQLite and is aligned with its idiosyncracies.</p>
<p>ORLite is an object-relation system specifically tailored for SQLite that follows many of the same principles as the ::Tiny series of modules and has a design and feature set that aligns directly to the capabilities of SQLite.</p>
<p>Further documentation will be available at a later time, but the synopsis gives a pretty good idea of how it works.</p> <h3>How ORLite Works</h3>
<p>ORLite discovers the schema of a SQLite database, and then generates the code for a complete set of classes that let you work with the objects stored in that database.</p>
<p>In the simplest form, your target root package &quot;uses&quot; ORLite, which will do the schema discovery and code generation at compile-time.</p>
<p>When called, ORLite generates two types of packages.</p>
<p>Firstly, it builds database connectivity, transaction support, and other purely database level functionality into your root namespace.</p>
<p>Secondly, it will create one sub-package underneath the namespace of the root module for each table or view it finds in the database.</p>
<p>Once the basic table support has been generated, it will also try to load an &quot;overlay&quot; module of the same name. Thus, by created a Foo::TableName module on disk containing &quot;extra&quot; code, you can extend the original and add additional functionality to it.</p> <h2>OPTIONS</h2>
<p>ORLite takes a set of options for the class construction at compile time as a HASH parameter to the &quot;use&quot; line.</p>
<p>As a convenience, you can pass just the name of an existing SQLite file to load, and ORLite will apply defaults to all other options.</p>

<pre>  # The following are equivalent
  
  use ORLite $filename;
  
  use ORLite {
      file =&gt; $filename,
  };
</pre>
<p>The behaviour of each of the options is as follows:</p> <h3>package</h3>
<p>The optional &quot;package&quot; parameter is used to provide the Perl root namespace to generate the code for. This class does not need to exist as a module on disk, nor does it need to have anything loaded or in the namespace.</p>
<p>By default, the package used is the package that is calling ORLite's import method (typically via the &quot;use ORLite { ... }&quot; line).</p> <h3>file</h3>
<p>The compulsory &quot;file&quot; parameter (the only compulsory parameter) provides the path to the SQLite file to use for the ORM class tree.</p>
<p>If the file already exists, it must be a valid SQLite file match that supported by the version of DBD::SQLite that is installed on your system.</p>
<p>ORLite will throw an exception if the file does not exist, <b>unless</b> you also provide the &quot;create&quot; option to signal that ORLite should create a new SQLite file on demand.</p>
<p>If the &quot;create&quot; option is provided, the path provided must be creatable. When creating the database, ORLite will also create any missing directories as needed.</p> <h3>user_version</h3>
<p>When working with ORLite, the biggest risk to the stability of your code is often the reliability of the SQLite schema structure over time.</p>
<p>When the database schema changes the code generated by ORLite will also change. This can easily result in an unexpected change in the API of your class tree, breaking the code that sits on top of those generated APIs.</p>
<p>To resolve this, ORLite supports a feature called schema version-locking.</p>
<p>Via the &quot;user_version&quot; SQLite pragma, you can set a revision for your database schema, increasing the number each time to make a non-trivial chance to your schema.</p>

<pre>  SQLite&gt; PRAGMA user_version = 7
</pre>
<p>When creating your ORLite package, you should specificy this schema version number via the &quot;user_version&quot; option.</p>

<pre>  use ORLite {
      file         =&gt; $filename,
      user_version =&gt; 7,
  };
</pre>
<p>When connecting to the SQLite database, the &quot;user_version&quot; you provide will be checked against the version in the schema. If the versions do not match, then the schema has unexpectedly changed, and the code that is generated by ORLite would be different to the expected API.</p>
<p>Rather than risk potentially destructive errors caused by the changing code, ORLite will simply refuse to run and throw an exception.</p>
<p>Thus, using the &quot;user_version&quot; feature allows you to write code against a SQLite database with high-certainty that it will continue to work. Or at the very least, that should the SQLite schema change in the future your code fill fail quickly and safely instead of running away and causing unknown behaviour.</p>
<p>By default, the &quot;user_version&quot; option is false and the value of the SQLite &quot;PRAGMA user_version&quot; will <b>not</b> be checked.</p> <h3>readonly</h3>
<p>To conserve memory and reduce complexity, ORLite will generate the API differently based on the writability of the SQLite database.</p>
<p>Features like transaction support and methods that result in &quot;INSERT&quot;, &quot;UPDATE&quot; and &quot;DELETE&quot; queries will only be added if they can actually be run, resulting in an immediate &quot;no such method&quot; exception at the Perl level instead of letting the application do more work only to hit an inevitable SQLite error.</p>
<p>By default, the &quot;readonly&quot; option is based on the filesystem permissions of the SQLite database (which matches SQLite's own writability behaviour).</p>
<p>However the &quot;readonly&quot; option can be explicitly provided if you wish. Generally you would do this if you are working with a read-write database, but you only plan to read from it.</p>
<p>Forcing &quot;readonly&quot; to true will halve the size of the code that is generated to produce your ORM, reducing the size of any auto-generated API documentation using ORLite::Pod by a similar amount.</p>
<p>It also ensures that this process will only take shared read locks on the database (preventing the chance of creating a dead-lock on the SQLite database).</p> <h3>create</h3>
<p>The &quot;create&quot; option is used to expand ORLite beyond just consuming other people's databases to produce and operating on databases user the direct control of your code.</p>
<p>The &quot;create&quot; option supports two alternative forms.</p>
<p>If &quot;create&quot; is set to a simple true value, an empty SQLite file will be created if the location provided in the &quot;file&quot; option does not exist.</p>
<p>If &quot;create&quot; is set to a &quot;CODE&quot; reference, this function will be executed on the new database <b>before</b> ORLite attempts to scan the schema.</p>
<p>The &quot;CODE&quot; reference will be passed a plain DBI connection handle, which you should operate on normally. Note that because &quot;create&quot; is fired before the code generation phase, none of the functionality produced by the generated classes is available during the execution of the &quot;create&quot; code.</p>
<p>The use of &quot;create&quot; option is incompatible with the &quot;readonly&quot; option.</p> <h3>tables</h3>
<p>The &quot;tables&quot; option should be a reference to an array containing a list of table names. For large or complex SQLite databases where you only need to make use of a fraction of the schema limiting the set of tables will reduce both the startup time needed to scan the structure of the SQLite schema, and reduce the memory cost of the class tree.</p>
<p>If the &quot;tables&quot; option is not provided, ORLite will attempt to produce a class for every table in the main schema that is not prefixed with with &quot;sqlite_&quot;.</p> <h3>cache</h3>
<pre>  use ORLite {
      file         =&gt; 'dbi:SQLite:sqlite.db',
      user_version =&gt; 2,
      cache        =&gt; 'cache/directory',
  };
</pre>
<p>The &quot;cache&quot; option is used to reduce the time needed to scan the SQLite database table structures and generate the code for them, by saving the generated code to a cache directory and loading from that file instead of generating it each time from scratch.</p> <h3>cleanup</h3>
<p>When working with embedded SQLite databases containing rapidly changing state data, it is important for database performance and general health to make sure you VACUUM or ANALYZE the database regularly.</p>
<p>The &quot;cleanup&quot; option should be a single literal SQL statement.</p>
<p>If provided, this statement will be automatically run on the database during &quot;END&quot;-time, after the last transaction has been completed.</p>
<p>This will typically either by a full 'VACUUM; ANALYZE' or the more simple 'VACUUM'.</p> <h3>prune</h3>
<p>In some situation, such as during test scripts, an application will only need the created SQLite database temporarily. In these situations, the &quot;prune&quot; option can be provided to instruct ORLite to delete the SQLite database when the program ends.</p>
<p>If any directories were made in order to create the SQLite file, these directories will be cleaned up and removed as well.</p>
<p>If &quot;prune&quot; is enabled, you should generally not use &quot;cleanup&quot; as any cleanup operation will be made pointless when &quot;prune&quot; deletes the file.</p>
<p>By default, the &quot;prune&quot; option is set to false.</p> <h3>shim</h3>
<p>In some situtations you may wish to make extensive changes to the behaviour of the classes and methods generated by ORLite. Under normal circumstances all code is generated into the table class directly, which can make overriding method difficult.</p>
<p>The &quot;shim&quot; option will make ORLite generate all of it's methods into a separate &quot;Foo::TableName::Shim&quot; class, and leave the main table class &quot;Foo::TableName&quot; as a transparent subclass of the shim.</p>
<p>This allows you to alter the behaviour of a table class without having to do nasty tricks with symbol tables in order to alter or replace methods.</p>

<pre>  package My::Person;
  
  # Write a log message when we create a new object
  sub create {
      my $class = shift;
      my $self  = SUPER::create(@_);
      my $name  = $self-&gt;name;
      print LOG &quot;Created new person '$name'\n&quot;;
      return $self;
  }
</pre>
<p>The &quot;shim&quot; option is global. It will alter the structure of all table classes at once. However, unless you are making alterations to a class the impact of this different class structure should be zero.</p> <h3>unicode</h3>
<p>You can use this option to tell ORLite that your database uses unicode.</p>
<p>At the moment, it just enables the &quot;sqlite_unicode&quot; option while connecting to your database. There'll be more in the future.</p> <h2>ROOT PACKAGE METHODS</h2>
<p>All ORLite root packages receive an identical set of methods for controlling connections to the database, transactions, and the issuing of queries of various types to the database.</p>
<p>The example root package Foo::Bar is used in any examples.</p>
<p>All methods are static, ORLite does not allow the creation of a Foo::Bar object (although you may wish to add this capability yourself).</p> <h3>dsn</h3>
<pre>  my $string = Foo::Bar-&gt;dsn;
</pre>
<p>The &quot;dsn&quot; accessor returns the dbi connection string used to connect to the SQLite database as a string.</p> <h3>dbh</h3>
<pre>  my $handle = Foo::Bar-&gt;dbh;
</pre>
<p>To reliably prevent potential SQLite deadlocks resulting from multiple connections in a single process, each ORLite package will only ever maintain a single connection to the database.</p>
<p>During a transaction, this will be the same (cached) database handle.</p>
<p>Although in most situations you should not need a direct DBI connection handle, the &quot;dbh&quot; method provides a method for getting a direct connection in a way that is compatible with ORLite's connection management.</p>
<p>Please note that these connections should be short-lived, you should never hold onto a connection beyond the immediate scope.</p>
<p>The transaction system in ORLite is specifically designed so that code using the database should never have to know whether or not it is in a transaction.</p>
<p>Because of this, you should <b>never</b> call the -&gt;disconnect method on the database handles yourself, as the handle may be that of a currently running transaction.</p>
<p>Further, you should do your own transaction management on a handle provided by the &lt;dbh&gt; method.</p>
<p>In cases where there are extreme needs, and you <b>absolutely</b> have to violate these connection handling rules, you should create your own completely manual DBI-&gt;connect call to the database, using the connect string provided by the &quot;dsn&quot; method.</p>
<p>The &quot;dbh&quot; method returns a DBI::db object, or throws an exception on error.</p> <h3>connect</h3>
<pre>  my $dbh = Foo::Bar-&gt;connect;
</pre>
<p>The &quot;connect&quot; method is provided for the (extremely rare) situation in which you need a raw connection to the database, evading the normal tracking and management provided of the ORM.</p>
<p>The use of raw connections in this manner is strongly discouraged, as you can create fatal deadlocks in SQLite if either the core ORM or the raw connection uses a transaction at any time.</p>
<p>To summarise, do not use this method unless you <b>REALLY</b> know what you are doing.</p>
<p><b>YOU HAVE BEEN WARNED!</b></p> <h3>connected</h3>
<pre>  my $active = Foo::Bar-&gt;connected;
</pre>
<p>The &quot;connected&quot; method provides introspection of the connection status of the library. It returns true if there is any connection or transaction open to the database, or false otherwise.</p> <h3>begin</h3>
<pre>  Foo::Bar-&gt;begin;
</pre>
<p>The &quot;begin&quot; method indicates the start of a transaction.</p>
<p>In the same way that ORLite allows only a single connection, likewise it allows only a single application-wide transaction.</p>
<p>No indication is given as to whether you are currently in a transaction or not, all code should be written neutrally so that it works either way or doesn't need to care.</p>
<p>Returns true or throws an exception on error.</p>
<p>While transaction support is always built for every ORLite-generated class tree, if the database is opened &quot;readonly&quot; the &quot;commit&quot; method will not exist at all in the API, and your only way of ending the transaction (and the resulting persistent connection) will be &quot;rollback&quot;.</p> <h3>commit</h3>
<pre>  Foo::Bar-&gt;commit;
</pre>
<p>The &quot;commit&quot; method commits the current transaction. If called outside of a current transaction, it is accepted and treated as a null operation.</p>
<p>Once the commit has been completed, the database connection falls back into auto-commit state. If you wish to immediately start another transaction, you will need to issue a separate -&gt;begin call.</p>
<p>Returns true or throws an exception on error.</p> <h3>commit_begin</h3>
<pre>  Foo::Bar-&gt;begin;
  
  # Code for the first transaction...
  
  Foo::Bar-&gt;commit_begin;
  
  # Code for the last transaction...
  
  Foo::Bar-&gt;commit;
</pre>
<p>By default, ORLite-generated code uses opportunistic connections.</p>
<p>Every &lt;select&gt; you call results in a fresh DBI &quot;connect&quot;, and a &quot;disconnect&quot; occurs after query processing and before the data is returned. Connections are <b>only</b> held open indefinitely during a transaction, with an immediate &quot;disconnect&quot; after your &quot;commit&quot;.</p>
<p>This makes ORLite very easy to use in an ad-hoc manner, but can have performance implications.</p>
<p>While SQLite itself can handle 1000 connections per second, the repeated destruction and repopulation of SQLite's data page caches between your statements (or between transactions) can slow things down dramatically.</p>
<p>The &quot;commit_begin&quot; method is used to &quot;commit&quot; the current transaction and immediately start a new transaction, without disconnecting from the database.</p>
<p>Its exception behaviour and return value is identical to that of a plain &quot;commit&quot; call.</p> <h3>rollback</h3>
<p>The &quot;rollback&quot; method rolls back the current transaction. If called outside of a current transaction, it is accepted and treated as a null operation.</p>
<p>Once the rollback has been completed, the database connection falls back into auto-commit state. If you wish to immediately start another transaction, you will need to issue a separate -&gt;begin call.</p>
<p>If a transaction exists at END-time as the process exits, it will be automatically rolled back.</p>
<p>Returns true or throws an exception on error.</p> <h3>rollback_begin</h3>
<pre>  Foo::Bar-&gt;begin;
  
  # Code for the first transaction...
  
  Foo::Bar-&gt;rollback_begin;
  
  # Code for the last transaction...
  
  Foo::Bar-&gt;commit;
</pre>
<p>By default, ORLite-generated code uses opportunistic connections.</p>
<p>Every &lt;select&gt; you call results in a fresh DBI &quot;connect&quot;, and a &quot;disconnect&quot; occurs after query processing and before the data is returned. Connections are <b>only</b> held open indefinitely during a transaction, with an immediate &quot;disconnect&quot; after your &quot;commit&quot;.</p>
<p>This makes ORLite very easy to use in an ad-hoc manner, but can have performance implications.</p>
<p>While SQLite itself can handle 1000 connections per second, the repeated destruction and repopulation of SQLite's data page caches between your statements (or between transactions) can slow things down dramatically.</p>
<p>The &quot;rollback_begin&quot; method is used to &quot;rollback&quot; the current transaction and immediately start a new transaction, without disconnecting from the database.</p>
<p>Its exception behaviour and return value is identical to that of a plain &quot;commit&quot; call.</p> <h3>do</h3>
<pre>  Foo::Bar-&gt;do(
      'insert into table (foo, bar) values (?, ?)',
      {},
      $foo_value,
      $bar_value,
  );
</pre>
<p>The &quot;do&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectall_arrayref</h3>
<p>The &quot;selectall_arrayref&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectall_hashref</h3>
<p>The &quot;selectall_hashref&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectcol_arrayref</h3>
<p>The &quot;selectcol_arrayref&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectrow_array</h3>
<p>The &quot;selectrow_array&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectrow_arrayref</h3>
<p>The &quot;selectrow_arrayref&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectrow_hashref</h3>
<p>The &quot;selectrow_hashref&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>prepare</h3>
<p>The &quot;prepare&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p>
<p>In general though, you should try to avoid the use of your own prepared statements if possible, although this is only a recommendation and by no means prohibited.</p> <h3>pragma</h3>
<pre>  # Get the user_version for the schema
  my $version = Foo::Bar-&gt;pragma('user_version');
</pre>
<p>The &quot;pragma&quot; method provides a convenient method for fetching a pragma for a datase. See the SQLite documentation for more details.</p> <h2>TABLE PACKAGE METHODS</h2>
<p>When you use ORLite, your database tables will be available as objects named in a camel-cased fashion. So, if your model name is Foo::Bar...</p>

<pre>  use ORLite {
      package =&gt; 'Foo::Bar',
      file    =&gt; 'data/sqlite.db',
  };
</pre>
<p>... then a table named 'user' would be accessed as &quot;Foo::Bar::User&quot;, while a table named 'user_data' would become &quot;Foo::Bar::UserData&quot;.</p> <h3>base</h3>
<pre>  my $namespace = Foo::Bar::User-&gt;base; # Returns 'Foo::Bar'
</pre>
<p>Normally you will only need to work directly with a table class, and only with one ORLite package.</p>
<p>However, if for some reason you need to work with multiple ORLite packages at the same time without hardcoding the root namespace all the time, you can determine the root namespace from an object or table class with the &quot;base&quot; method.</p> <h3>table</h3>
<pre>  print Foo::Bar::UserData-&gt;table; # 'user_data'
</pre>
<p>While you should not need the name of table for any simple operations, from time to time you may need it programmatically. If you do need it, you can use the &quot;table&quot; method to get the table name.</p> <h3>table_info</h3>
<pre>  # List the columns in the underlying table
  my $columns = Foo::Bar::User-&gt;table_info;
  foreach my $c ( @$columns ) {
     print &quot;Column $c-&gt;{name} $c-&gt;{type}&quot;;
     print &quot; not null&quot; if $c-&gt;{notnull};
     print &quot; default $c-&gt;{dflt_value}&quot; if defined $c-&gt;{dflt_value};
     print &quot; primary key&quot; if $c-&gt;{pk};
     print &quot;\n&quot;;
  }
</pre>
<p>The &quot;table_info&quot; method is a wrapper around the SQLite &quot;table_info&quot; pragma, and provides simplified access to the column metadata for the underlying table should you need it for some advanced function that needs direct access to the column list.</p>
<p>Returns a reference to an &quot;ARRAY&quot; containing a list of columns, where each column is a reference to a &quot;HASH&quot; with the keys &quot;cid&quot;, &quot;dflt_value&quot;, &quot;name&quot;, &quot;notnull&quot;, &quot;pk&quot; and &quot;type&quot;.</p> <h3>new</h3>
<pre>  my $user = Foo::Bar::User-&gt;new(
      name =&gt; 'Your Name',
      age  =&gt; 23,
  );
</pre>
<p>The &quot;new&quot; constructor creates an anonymous object, without reading or writing it to the database. It also won't do validation of any kind, since ORLite is designed for use with embedded databases and presumes that you know what you are doing.</p> <h3>insert</h3>
<pre>  my $user = Foo::Bar::User-&gt;new(
      name =&gt; 'Your Name',
      age  =&gt; 23,
  )-&gt;insert;
</pre>
<p>The &quot;insert&quot; method takes an existing anonymous object and inserts it into the database, returning the object back as a convenience.</p>
<p>It provides the second half of the slower manual two-phase object construction process.</p>
<p>If the table has an auto-incrementing primary key (and you have not provided a value for it yourself) the identifier for the new record will be fetched back from the database and set in your object.</p>

<pre>  my $object = Foo::Bar::User-&gt;new( name =&gt; 'Foo' )-&gt;insert;
  
  print &quot;Created new user with id &quot; . $user-&gt;id . &quot;\n&quot;;
</pre> <h3>create</h3>
<pre>  my $user = Foo::Bar::User-&gt;create(
      name =&gt; 'Your Name',
      age  =&gt; 23,
  );
</pre>
<p>While the &quot;new&quot; + &quot;insert&quot; methods are useful when you need to do interesting constructor mechanisms, for most situations you already have all the attributes ready and just want to create and insert the record in a single step.</p>
<p>The &quot;create&quot; method provides this shorthand mechanism and is just the functional equivalent of the following.</p>

<pre>  sub create {
      shift-&gt;new(@_)-&gt;insert;
  }
</pre>
<p>It returns the newly created object after it has been inserted.</p> <h3>load</h3>
<pre>  my $user = Foo::Bar::User-&gt;load( $id );
</pre>
<p>If your table has single column primary key, a &quot;load&quot; method will be generated in the class. If there is no primary key, the method is not created.</p>
<p>The &quot;load&quot; method provides a shortcut mechanism for fetching a single object based on the value of the primary key. However it should only be used for cases where your code trusts the record to already exists.</p>
<p>It returns a &quot;Foo::Bar::User&quot; object, or throws an exception if the object does not exist.</p> <h3>id</h3>
<p>The &quot;id&quot; accessor is a convenience method that is added to your table class to increase the readability of your code when ORLite detects certain patterns of column naming.</p>
<p>For example, take the following definition where convention is that all primary keys are the table name followed by &quot;_id&quot;.</p>

<pre>  create table foo_bar (
      foo_bar_id integer not null primary key,
      name string not null,
  )
</pre>
<p>When ORLite detects the use of this pattern, and as long as the table does not have an &quot;id&quot; column, the additional &quot;id&quot; accessor will be added to your class, making these expressions equivalent both in function and performance.</p>

<pre>  my $foo_bar = My::FooBar-&gt;create( name =&gt; 'Hello' );
  
  # Column name accessor
  $foo_bar-&gt;foo_bar_id;
  
  # Convenience id accessor
  $foo_bar-&gt;id;
</pre>
<p>As you can see, the latter involves much less repetition and reads much more cleanly.</p> <h3>select</h3>
<pre>  my @users = Foo::Bar::User-&gt;select;
  
  my $users = Foo::Bar::User-&gt;select( 'where name = ?', @args );
</pre>
<p>The &quot;select&quot; method is used to retrieve objects from the database.</p>
<p>In list context, returns an array with all matching elements. In scalar context an array reference is returned with that same data.</p>
<p>You can filter the results or order them by passing SQL code to the method.</p>

<pre>    my @users = DB::User-&gt;select( 'where name = ?', $name );
    my $users = DB::User-&gt;select( 'order by name' );
</pre>
<p>Because &quot;select&quot; provides only the thinnest of layers around pure SQL (it merely generates the &quot;SELECT ... FROM table_name&quot;) you are free to use anything you wish in your query, including subselects and function calls.</p>
<p>If called without any arguments, it will return all rows of the table in the natural sort order of SQLite.</p> <h3>iterate</h3>
<pre>  Foo::Bar::User-&gt;iterate( sub {
      print $_-&gt;name . &quot;\n&quot;;
  } );
</pre>
<p>The &quot;iterate&quot; method enables the processing of large tables one record at a time without loading having to them all into memory in advance.</p>
<p>This plays well to the strength of SQLite, allowing it to do the work of loading arbitrarily large stream of records from disk while retaining the full power of Perl when processing the records.</p>
<p>The last argument to &quot;iterate&quot; must be a subroutine reference that will be called for each element in the list, with the object provided in the topic variable $_.</p>
<p>This makes the &quot;iterate&quot; code fragment above functionally equivalent to the following, except with an O(1) memory cost instead of O(n).</p>

<pre>    foreach ( Foo::Bar::User-&gt;select ) {
        print $_-&gt;name . &quot;\n&quot;;
    }
</pre>
<p>You can filter the list via SQL in the same way you can with &quot;select&quot;.</p>

<pre>  Foo::Bar::User-&gt;iterate(
      'order by ?', 'name',
      sub {
          print $_-&gt;name . &quot;\n&quot;;
      }
  );
</pre>
<p>You can also use it in raw form from the root namespace for better control. Using this form also allows for the use of arbitrarily complex queries, including joins. Instead of being objects, rows are provided as ARRAY references when used in this form.</p>

<pre>  Foo::Bar-&gt;iterate(
      'select name from user order by name',
      sub {
          print $_-&gt;[0] . &quot;\n&quot;;
      }
  );
</pre> <h3>count</h3>
<pre>  my $everyone = Foo::Bar::User-&gt;count;
  
  my $young = Foo::Bar::User-&gt;count( 'where age &lt;= ?', 13 );
</pre>
<p>You can count the total number of elements in a table by calling the &quot;count&quot; method with no arguments. You can also narrow your count by passing sql conditions to the method in the same manner as with the &quot;select&quot; method.</p> <h3>delete</h3>
<pre>  # Delete a single object from the database
  $user-&gt;delete;
  
  # Delete a range of rows from the database
  Foo::Bar::User-&gt;delete( 'where age &lt;= ?', 13 );
</pre>
<p>The &quot;delete&quot; method will delete the single row representing an object, based on the primary key or SQLite rowid of that object.</p>
<p>The object that you delete will be left intact and untouched, and you remain free to do with it whatever you wish.</p> <h3>delete_where</h3>
<pre>  # Delete a range of rows from the database
  Foo::Bar::User-&gt;delete( 'age &lt;= ?', 13 );
</pre>
<p>The &quot;delete_where&quot; static method allows the delete of large numbers of rows from a database while protecting against accidentally doing a boundless delete (the &quot;truncate&quot; method is provided specifically for this purpose).</p>
<p>It takes the same parameters for deleting as the &quot;select&quot; method, with the exception that the &quot;where&quot; keyword is automatically provided for your and should not be passed in.</p>
<p>This ensures that providing an empty of null condition results in an invalid SQL query and the deletion will not occur.</p>
<p>Returns the number of rows deleted from the database (which may be zero).</p> <h3>truncate</h3>
<pre>  # Clear out all records from the table
  Foo::Bar::User-&gt;truncate;
</pre>
<p>The &quot;truncate&quot; method takes no parameters and is used for only one purpose, to completely empty a table of all rows.</p>
<p>Having a separate method from &quot;delete&quot; not only prevents accidents, but will also do the deletion via the direct SQLite &quot;TRUNCATE TABLE&quot; query. This uses a different deletion mechanism, and is <b>significantly</b> faster than a plain SQL &quot;DELETE&quot;.</p> <h2>TO DO</h2>
<p>- Support for intuiting reverse relations from foreign keys</p>
<p>- Document the 'create' and 'table' params</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=ORLite&gt;</p>
<p>For other issues, contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>ORLite::Mirror, ORLite::Migrate, ORLite::Pod</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 - 2012 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
