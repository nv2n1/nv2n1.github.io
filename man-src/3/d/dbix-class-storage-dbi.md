---
title: "DBIx::Class::Storage::DBI(3)"
name: "dbix-class-storage-dbi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi/"
description: "DBIx::Class::Storage::DBI – DBI storage handler"
---

<p>DBIx::Class::Storage::DBI – DBI storage handler</p> <h2>SYNOPSIS</h2>
<pre><code>  my $schema = MySchema-&gt;connect('dbi:SQLite:my.db');
  $schema-&gt;storage-&gt;debug(1);
  my @stuff = $schema-&gt;storage-&gt;dbh_do(
    sub {
      my ($storage, $dbh, @args) = @_;
      $dbh-&gt;do("DROP TABLE authors");
    },
    @column_list
  );
  $schema-&gt;resultset('Book')-&gt;search({
     written_on =&gt; $schema-&gt;storage-&gt;datetime_parser-&gt;format_datetime(DateTime-&gt;now)
  });</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the connection to an RDBMS via DBI. See DBIx::Class::Storage for general information. This pod only documents DBI-specific methods and behaviors.</p> <h2>METHODS</h2> <h3>connect_info</h3>
<p>This method is normally called by &quot;connection&quot; in DBIx::Class::Schema, which encapsulates its argument list in an arrayref before passing them here.</p>
<p>The argument list may contain:</p>
<ul> <li>The same 4-element argument set one would normally pass to &quot;connect&quot; in DBI, optionally followed by extra attributes recognized by DBIx::Class:  <pre>  $connect_info_args = [ $dsn, $user, $password, \%dbi_attributes?, \%extra_attributes? ];
    </pre> </li> <li>A single code reference which returns a connected DBI database handle optionally followed by extra attributes recognized by DBIx::Class:  <pre>  $connect_info_args = [ sub { DBI-&gt;connect (...) }, \%extra_attributes? ];
    </pre> </li> <li>A single hashref with all the attributes and the dsn/user/password mixed together:  <pre>  $connect_info_args = [{
    dsn =&gt; $dsn,
    user =&gt; $user,
    password =&gt; $pass,
    %dbi_attributes,
    %extra_attributes,
  }];
  $connect_info_args = [{
    dbh_maker =&gt; sub { DBI-&gt;connect (...) },
    %dbi_attributes,
    %extra_attributes,
  }];
    </pre> <p>This is particularly useful for Catalyst based applications, allowing the following config (Config::General style):</p>  <pre>  &lt;Model::DB&gt;
    schema_class   App::DB
    &lt;connect_info&gt;
      dsn          dbi:mysql:database=test
      user         testuser
      password     TestPass
      AutoCommit   1
    &lt;/connect_info&gt;
  &lt;/Model::DB&gt;
    </pre> <p>The &quot;dsn&quot;/&quot;user&quot;/&quot;password&quot; combination can be substituted by the &quot;dbh_maker&quot; key whose value is a coderef that returns a connected DBI database handle</p> </li>
</ul>
<p>Please note that the DBI docs recommend that you always explicitly set &quot;AutoCommit&quot; to either <i>0</i> or <i>1</i>. DBIx::Class further recommends that it be set to <i>1</i>, and that you perform transactions via our &quot;txn_do&quot; in DBIx::Class::Schema method. DBIx::Class will set it to <i>1</i> if you do not do explicitly set it to zero. This is the default for most DBDs. See &quot;DBIx::Class and AutoCommit&quot; for details.</p>
<p><i>DBIx::Class specific connection attributes</i></p>
<p>In addition to the standard DBI connection attributes, DBIx::Class recognizes the following connection options. These options can be mixed in with your other DBI connection attributes, or placed in a separate hashref (&quot;\%extra_attributes&quot;) as shown above.</p>
<p>Every time &quot;connect_info&quot; is invoked, any previous settings for these options will be cleared before setting the new ones, regardless of whether any options are specified in the new &quot;connect_info&quot;.</p>
<dl> 
<dt>on_connect_do</dt> 
<dd>Specifies things to do immediately after connecting or re-connecting to the database. Its value may contain:</dd>
</dl> <dl> 
<dt>a scalar</dt> 
<dd>This contains one SQL statement to execute.</dd> 
<dt>an array reference</dt> 
<dd>This contains SQL statements to execute in order. Each element contains a string or a code reference that returns a string.</dd> 
<dt>a code reference</dt> 
<dd>This contains some code to execute. Unlike code references within an array reference, its return value is ignored.</dd>
</dl> 
<dl> 
<dt>on_disconnect_do</dt> 
<dd>Takes arguments in the same form as &quot;on_connect_do&quot; and executes them immediately before disconnecting from the database. <p>Note, this only runs if you explicitly call &quot;disconnect&quot; on the storage object.</p> </dd> 
<dt>on_connect_call</dt> 
<dd>A more generalized form of &quot;on_connect_do&quot; that calls the specified &quot;connect_call_METHOD&quot; methods in your storage driver.  <pre>  on_connect_do =&gt; 'select 1'
    </pre> <p>is equivalent to:</p>  <pre>  on_connect_call =&gt; [ [ do_sql =&gt; 'select 1' ] ]
    </pre> <p>Its values may contain:</p> </dd>
</dl> <dl> 
<dt>a scalar</dt> 
<dd>Will call the &quot;connect_call_METHOD&quot; method.</dd> 
<dt>a code reference</dt> 
<dd>Will execute $code-&gt;($storage)</dd> 
<dt>an array reference</dt> 
<dd>Each value can be a method name or code reference.</dd> 
<dt>an array of arrays</dt> 
<dd>For each array, the first item is taken to be the &quot;connect_call_&quot; method name or code reference, and the rest are parameters to it.</dd>
</dl> <p>Some predefined storage methods you may use:</p>
<dl> 
<dt>do_sql</dt> 
<dd>Executes a SQL string or a code reference that returns a SQL string. This is what &quot;on_connect_do&quot; and &quot;on_disconnect_do&quot; use. <p>It can take:</p> </dd>
</dl> <dl> 
<dt>a scalar</dt> 
<dd>Will execute the scalar as SQL.</dd> 
<dt>an arrayref</dt> 
<dd>Taken to be arguments to &quot;do&quot; in DBI, the SQL string optionally followed by the attributes hashref and bind values.</dd> 
<dt>a code reference</dt> 
<dd>Will execute $code-&gt;($storage) and execute the return array refs as above.</dd>
</dl> 
<dl> 
<dt>datetime_setup</dt> 
<dd>Execute any statements necessary to initialize the database session to return and accept datetime/timestamp values used with DBIx::Class::InflateColumn::DateTime. <p>Only necessary for some databases, see your specific storage driver for implementation details.</p> </dd>
</dl> 
<dl> 
<dt>on_disconnect_call</dt> 
<dd>Takes arguments in the same form as &quot;on_connect_call&quot; and executes them immediately before disconnecting from the database. <p>Calls the &quot;disconnect_call_METHOD&quot; methods as opposed to the &quot;connect_call_METHOD&quot; methods called by &quot;on_connect_call&quot;.</p> <p>Note, this only runs if you explicitly call &quot;disconnect&quot; on the storage object.</p> </dd> 
<dt>disable_sth_caching</dt> 
<dd>If set to a true value, this option will disable the caching of statement handles via &quot;prepare_cached&quot; in DBI.</dd> 
<dt>limit_dialect</dt> 
<dd>Sets a specific SQL::Abstract::Limit-style limit dialect, overriding the default &quot;sql_limit_dialect&quot; setting of the storage (if any). For a list of available limit dialects see DBIx::Class::SQLMaker::LimitDialects.</dd> 
<dt>quote_names</dt> 
<dd>When true automatically sets &quot;quote_char&quot; and &quot;name_sep&quot; to the characters appropriate for your particular RDBMS. This option is preferred over specifying &quot;quote_char&quot; directly.</dd> 
<dt>quote_char</dt> 
<dd>Specifies what characters to use to quote table and column names. <p>&quot;quote_char&quot; expects either a single character, in which case is it is placed on either side of the table/column name, or an arrayref of length 2 in which case the table/column name is placed between the elements.</p> <p>For example under MySQL you should use &quot;quote_char =&gt; '`'&quot;, and for SQL Server you should use &quot;quote_char =&gt; [qw/[ ]/]&quot;.</p> </dd> 
<dt>name_sep</dt> 
<dd>This parameter is only useful in conjunction with &quot;quote_char&quot;, and is used to specify the character that separates elements (schemas, tables, columns) from each other. If unspecified it defaults to the most commonly used &quot;.&quot;.</dd> 
<dt>unsafe</dt> 
<dd>This Storage driver normally installs its own &quot;HandleError&quot;, sets &quot;RaiseError&quot; and &quot;ShowErrorStatement&quot; on, and sets &quot;PrintError&quot; off on all database handles, including those supplied by a coderef. It does this so that it can have consistent and useful error behavior. <p>If you set this option to a true value, Storage will not do its usual modifications to the database handle's attributes, and instead relies on the settings in your connect_info DBI options (or the values you set in your connection coderef, in the case that you are connecting via coderef).</p> <p>Note that your custom settings can cause Storage to malfunction, especially if you set a &quot;HandleError&quot; handler that suppresses exceptions and/or disable &quot;RaiseError&quot;.</p> </dd> 
<dt>auto_savepoint</dt> 
<dd>If this option is true, DBIx::Class will use savepoints when nesting transactions, making it possible to recover from failure in the inner transaction without having to abort all outer transactions.</dd> 
<dt>cursor_class</dt> 
<dd>Use this argument to supply a cursor class other than the default DBIx::Class::Storage::DBI::Cursor.</dd>
</dl>
<p>Some real-life examples of arguments to &quot;connect_info&quot; and &quot;connect&quot; in DBIx::Class::Schema</p>

<pre>  # Simple SQLite connection
  -&gt;connect_info([ 'dbi:SQLite:./foo.db' ]);
  # Connect via subref
  -&gt;connect_info([ sub { DBI-&gt;connect(...) } ]);
  # Connect via subref in hashref
  -&gt;connect_info([{
    dbh_maker =&gt; sub { DBI-&gt;connect(...) },
    on_connect_do =&gt; 'alter session ...',
  }]);
  # A bit more complicated
  -&gt;connect_info(
    [
      'dbi:Pg:dbname=foo',
      'postgres',
      'my_pg_password',
      { AutoCommit =&gt; 1 },
      { quote_char =&gt; q{&quot;} },
    ]
  );
  # Equivalent to the previous example
  -&gt;connect_info(
    [
      'dbi:Pg:dbname=foo',
      'postgres',
      'my_pg_password',
      { AutoCommit =&gt; 1, quote_char =&gt; q{&quot;}, name_sep =&gt; q{.} },
    ]
  );
  # Same, but with hashref as argument
  # See parse_connect_info for explanation
  -&gt;connect_info(
    [{
      dsn         =&gt; 'dbi:Pg:dbname=foo',
      user        =&gt; 'postgres',
      password    =&gt; 'my_pg_password',
      AutoCommit  =&gt; 1,
      quote_char  =&gt; q{&quot;},
      name_sep    =&gt; q{.},
    }]
  );
  # Subref + DBIx::Class-specific connection options
  -&gt;connect_info(
    [
      sub { DBI-&gt;connect(...) },
      {
          quote_char =&gt; q{`},
          name_sep =&gt; q{@},
          on_connect_do =&gt; ['SET search_path TO myschema,otherschema,public'],
          disable_sth_caching =&gt; 1,
      },
    ]
  );
</pre> <h3>on_connect_do</h3>
<p>This method is deprecated in favour of setting via &quot;connect_info&quot;.</p> <h3>on_disconnect_do</h3>
<p>This method is deprecated in favour of setting via &quot;connect_info&quot;.</p> <h3>dbh_do</h3>
<p>Arguments: ($subref | $method_name), @extra_coderef_args?</p>
<p>Execute the given $subref or $method_name using the new exception-based connection management.</p>
<p>The first two arguments will be the storage object that &quot;dbh_do&quot; was called on and a database handle to use. Any additional arguments will be passed verbatim to the called subref as arguments 2 and onwards.</p>
<p>Using this (instead of $self-&gt;_dbh or $self-&gt;dbh) ensures correct exception handling and reconnection (or failover in future subclasses).</p>
<p>Your subref should have no side-effects outside of the database, as there is the potential for your subref to be partially double-executed if the database connection was stale/dysfunctional.</p>
<p>Example:</p>

<pre>  my @stuff = $schema-&gt;storage-&gt;dbh_do(
    sub {
      my ($storage, $dbh, @cols) = @_;
      my $cols = join(q{, }, @cols);
      $dbh-&gt;selectrow_array(&quot;SELECT $cols FROM foo&quot;);
    },
    @column_list
  );
</pre> <h3>disconnect</h3>
<p>Our &quot;disconnect&quot; method also performs a rollback first if the database is not in &quot;AutoCommit&quot; mode.</p> <h3>with_deferred_fk_checks</h3>
<dl> 
<dt>Arguments: $coderef</dt> 
 
<dt>Return Value: The return value of $coderef</dt> 

</dl>
<p>Storage specific method to run the code ref with FK checks deferred or in MySQL's case disabled entirely.</p> <h3>connected</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: 1|0</dt> 

</dl>
<p>Verifies that the current database handle is active and ready to execute an SQL statement (e.g. the connection did not get stale, server is still answering, etc.) This method is used internally by &quot;dbh&quot;.</p> <h3>dbh</h3>
<p>Returns a $dbh - a data base handle of class DBI. The returned handle is guaranteed to be healthy by implicitly calling &quot;connected&quot;, and if necessary performing a reconnection before returning. Keep in mind that this is very <b>expensive</b> on some database engines. Consider using &quot;dbh_do&quot; instead.</p> <h3>connect_call_datetime_setup</h3>
<p>A no-op stub method, provided so that one can always safely supply the connection option</p>

<pre> on_connect_call =&gt; 'datetime_setup'
</pre>
<p>This way one does not need to know in advance whether the underlying storage requires any sort of hand-holding when dealing with calendar data.</p> <h3>connect_call_rebase_sqlmaker</h3>
<p>This on-connect call takes as a single argument the name of a class to &quot;rebase&quot; the SQLMaker inheritance hierarchy upon. For this to work properly the target class <b>MUST</b> inherit from DBIx::Class::SQLMaker::ClassicExtensions and SQL::Abstract::Classic as shown below.</p>
<p>This infrastructure is provided to aid recent activity around experimental new aproaches to SQL generation within DBIx::Class. You can (and are encouraged to) mix and match old and new within the same codebase as follows:</p>

<pre>  package DBIx::Class::Awesomer::SQLMaker;
  # you MUST inherit in this order to get the composition right
  # you are free to override-without-next::method any part you need
  use base qw(
    DBIx::Class::SQLMaker::ClassicExtensions
    &lt;&lt; OPTIONAL::AWESOME::Class::Implementing::ExtraRainbowSauce &gt;&gt;
    SQL::Abstract::Classic
  );
  &lt;&lt; your new code goes here &gt;&gt;
  ... and then ...
  my $experimental_schema = $original_schema-&gt;connect(
    sub {
      $original_schema-&gt;storage-&gt;dbh
    },
    {
      # the nested arrayref is important, as per
      # https://metacpan.org/pod/DBIx::Class::Storage::DBI#on_connect_call
      on_connect_call =&gt; [ [ rebase_sqlmaker =&gt; 'DBIx::Class::Awesomer::SQLMaker' ] ],
    },
  );
</pre> <h3>select</h3>
<dl> 
<dt>Arguments: $ident, $select, $condition, $attrs</dt> 

</dl>
<p>Handle a SQL select statement.</p> <h3>sql_limit_dialect</h3>
<p>This is an accessor for the default SQL limit dialect used by a particular storage driver. Can be overridden by supplying an explicit &quot;limit_dialect&quot; to &quot;connect&quot; in DBIx::Class::Schema. For a list of available limit dialects see DBIx::Class::SQLMaker::LimitDialects.</p> <h3>last_insert_id</h3>
<p>Return the row id of the last insert.</p> <h3>_native_data_type</h3>
<dl> 
<dt>Arguments: $type_name</dt> 

</dl>
<p>This API is <b>EXPERIMENTAL</b>, will almost definitely change in the future, and currently only used by ::AutoCast and ::Sybase::ASE.</p>
<p>The default implementation returns &quot;undef&quot;, implement in your Storage driver if you need this functionality.</p>
<p>Should map types from other databases to the native RDBMS type, for example &quot;VARCHAR2&quot; to &quot;VARCHAR&quot;.</p>
<p>Types with modifiers should map to the underlying data type. For example, &quot;INTEGER AUTO_INCREMENT&quot; should become &quot;INTEGER&quot;.</p>
<p>Composite types should map to the container type, for example &quot;ENUM(foo,bar,baz)&quot; becomes &quot;ENUM&quot;.</p> <h3>sqlt_type</h3>
<p>Returns the database driver name.</p> <h3>bind_attribute_by_data_type</h3>
<p>Given a datatype from column info, returns a database specific bind attribute for &quot;$dbh-&gt;bind_param($val,$attribute)&quot; or nothing if we will let the database planner just handle it.</p>
<p>This method is always called after the driver has been determined and a DBI connection has been established. Therefore you can refer to &quot;DBI::$constant&quot; and/or &quot;DBD::$driver::$constant&quot; directly, without worrying about loading the correct modules.</p> <h3>is_datatype_numeric</h3>
<p>Given a datatype from column_info, returns a boolean value indicating if the current RDBMS considers it a numeric value. This controls how &quot;set_column&quot; in DBIx::Class::Row decides whether to mark the column as dirty - when the datatype is deemed numeric a &quot;!=&quot; comparison will be performed instead of the usual &quot;eq&quot;.</p> <h3>create_ddl_dir</h3>
<dl> 
<dt>Arguments: $schema, \@databases, $version, $directory, $preversion, \%sqlt_args</dt> 

</dl>
<p>Creates a SQL file based on the Schema, for each of the specified database engines in &quot;\@databases&quot; in the given directory. (note: specify SQL::Translator names, not DBI driver names).</p>
<p>Given a previous version number, this will also create a file containing the ALTER TABLE statements to transform the previous schema into the current one. Note that these statements may contain &quot;DROP TABLE&quot; or &quot;DROP COLUMN&quot; statements that can potentially destroy data.</p>
<p>The file names are created using the &quot;ddl_filename&quot; method below, please override this method in your schema if you would like a different file name format. For the ALTER file, the same format is used, replacing $version in the name with &quot;$preversion-$version&quot;.</p>
<p>See &quot;METHODS&quot; in SQL::Translator for a list of values for &quot;\%sqlt_args&quot;. The most common value for this would be &quot;{ add_drop_table =&gt; 1 }&quot; to have the SQL produced include a &quot;DROP TABLE&quot; statement for each table created. For quoting purposes supply &quot;quote_identifiers&quot;.</p>
<p>If no arguments are passed, then the following default values are assumed:</p>
<dl> 
<dt>databases - ['MySQL', 'SQLite', 'PostgreSQL']</dt> 
 
<dt>version - $schema-&gt;schema_version</dt> 
 
<dt>directory - './'</dt> 
 
<dt>preversion - &lt;none&gt;</dt> 

</dl>
<p>By default, &quot;\%sqlt_args&quot; will have</p>

<pre> { add_drop_table =&gt; 1, ignore_constraint_names =&gt; 1, ignore_index_names =&gt; 1 }
</pre>
<p>merged with the hash passed in. To disable any of those features, pass in a hashref like the following</p>

<pre> { ignore_constraint_names =&gt; 0, # ... other options }
</pre>
<p>WARNING: You are strongly advised to check all SQL files created, before applying them.</p> <h3>deployment_statements</h3>
<dl> 
<dt>Arguments: $schema, $type, $version, $directory, $sqlt_args</dt> 

</dl>
<p>Returns the statements used by &quot;deploy&quot; in DBIx::Class::Storage and &quot;deploy&quot; in DBIx::Class::Schema.</p>
<p>The SQL::Translator (not DBI) database driver name can be explicitly provided in $type, otherwise the result of &quot;sqlt_type&quot; is used as default.</p>
<p>$directory is used to return statements from files in a previously created &quot;create_ddl_dir&quot; directory and is optional. The filenames are constructed from &quot;ddl_filename&quot; in DBIx::Class::Schema, the schema name and the $version.</p>
<p>If no $directory is specified then the statements are constructed on the fly using SQL::Translator and $version is ignored.</p>
<p>See &quot;METHODS&quot; in SQL::Translator for a list of values for $sqlt_args.</p> <h3>datetime_parser</h3>
<p>Returns the datetime parser class</p> <h3>datetime_parser_type</h3>
<p>Defines the datetime parser class - currently defaults to DateTime::Format::MySQL</p> <h3>build_datetime_parser</h3>
<p>See &quot;datetime_parser&quot;</p> <h3>is_replicating</h3>
<p>A boolean that reports if a particular DBIx::Class::Storage::DBI is set to replicate from a master database. Default is undef, which is the result returned by databases that don't support replication.</p> <h3>lag_behind_master</h3>
<p>Returns a number that represents a certain amount of lag behind a master db when a given storage is replicating. The number is database dependent, but starts at zero and increases with the amount of lag. Default in undef</p> <h3>relname_to_table_alias</h3>
<dl> 
<dt>Arguments: $relname, $join_count</dt> 
 
<dt>Return Value: $alias</dt> 

</dl>
<p>DBIx::Class uses DBIx::Class::Relationship names as table aliases in queries.</p>
<p>This hook is to allow specific DBIx::Class::Storage drivers to change the way these aliases are named.</p>
<p>The default behavior is &quot;&quot;$relname_$join_count&quot; if $join_count &gt; 1&quot;, otherwise &quot;$relname&quot;.</p> <h2>USAGE NOTES</h2> <h3>DBIx::Class and AutoCommit</h3>
<p>DBIx::Class can do some wonderful magic with handling exceptions, disconnections, and transactions when you use &quot;AutoCommit =&gt; 1&quot; (the default) combined with txn_do for transaction support.</p>
<p>If you set &quot;AutoCommit =&gt; 0&quot; in your connect info, then you are always in an assumed transaction between commits, and you're telling us you'd like to manage that manually. A lot of the magic protections offered by this module will go away. We can't protect you from exceptions due to database disconnects because we don't know anything about how to restart your transactions. You're on your own for handling all sorts of exceptional cases if you choose the &quot;AutoCommit =&gt; 0&quot; path, just as you would be with raw DBI.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
