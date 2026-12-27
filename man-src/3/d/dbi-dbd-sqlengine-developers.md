---
title: "DBI::DBD::SqlEngine::Developers(3)"
name: "dbi-dbd-sqlengine-developers"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-dbd-sqlengine-developers/"
description: "DBI::DBD::SqlEngine::Developers – Developers documentation for DBI::DBD::SqlEngine"
---

<p>DBI::DBD::SqlEngine::Developers – Developers documentation for DBI::DBD::SqlEngine</p> <h2>SYNOPSIS</h2>
<pre><code>    package DBD::myDriver;
    use base qw(DBI::DBD::SqlEngine);
    sub driver {
        ...
        my $drh = $proto-&gt;SUPER::driver($attr);
        ...
        return $drh-&gt;{class};
    }
    sub CLONE { ... }
    package DBD::myDriver::dr;
    @ISA = qw(DBI::DBD::SqlEngine::dr);
    sub data_sources { ... }
    ...
    package DBD::myDriver::db;
    @ISA = qw(DBI::DBD::SqlEngine::db);
    sub init_valid_attributes { ... }
    sub init_default_attributes { ... }
    sub set_versions { ... }
    sub validate_STORE_attr { my ($dbh, $attrib, $value) = @_; ... }
    sub validate_FETCH_attr { my ($dbh, $attrib) = @_; ... }
    sub get_myd_versions { ... }
    sub get_avail_tables { ... }
    package DBD::myDriver::st;
    @ISA = qw(DBI::DBD::SqlEngine::st);
    sub FETCH { ... }
    sub STORE { ... }
    package DBD::myDriver::Statement;
    @ISA = qw(DBI::DBD::SqlEngine::Statement);
    sub open_table { ... }
    package DBD::myDriver::Table;
    @ISA = qw(DBI::DBD::SqlEngine::Table);
    my %reset_on_modify = (
                            myd_abc =&gt; "myd_foo",
                            myd_mno =&gt; "myd_bar",
                          );
    __PACKAGE__-&gt;register_reset_on_modify( \%reset_on_modify );
    my %compat_map = (
                       abc =&gt; 'foo_abc',
                       xyz =&gt; 'foo_xyz',
                     );
    __PACKAGE__-&gt;register_compat_map( \%compat_map );
    sub bootstrap_table_meta { ... }
    sub init_table_meta { ... }
    sub table_meta_attr_changed { ... }
    sub open_data { ... }
    sub new { ... }
    sub fetch_row { ... }
    sub push_row { ... }
    sub push_names { ... }
    sub seek { ... }
    sub truncate { ... }
    sub drop { ... }
    # optimize the SQL engine by add one or more of
    sub update_current_row { ... }
    # or
    sub update_specific_row { ... }
    # or
    sub update_one_row { ... }
    # or
    sub insert_new_row { ... }
    # or
    sub delete_current_row { ... }
    # or
    sub delete_one_row { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This document describes the interface of DBI::DBD::SqlEngine for DBD developers who write DBI::DBD::SqlEngine based DBI drivers. It supplements DBI::DBD and DBI::DBD::SqlEngine::HowTo, which you should read first.</p> <h2>CLASSES</h2>
<p>Each DBI driver must provide a package global &quot;driver&quot; method and three DBI related classes:</p>
<dl> 
<dt>DBI::DBD::SqlEngine::dr</dt> 
<dd>Driver package, contains the methods DBI calls indirectly via DBI interface:  <pre>  DBI-&gt;connect ('DBI:DBM:', undef, undef, {})
  # invokes
  package DBD::DBM::dr;
  our @ISA = qw(DBI::DBD::SqlEngine::dr);
  sub connect ($$;$$$) {
      ...
  }
    </pre> <p>Similar for &quot;data_sources ()&quot; and disconnect_all().</p> <p>Pure Perl DBI drivers derived from DBI::DBD::SqlEngine usually don't need to override any of the methods provided through the DBD::XXX::dr package. However if you need additional initialization not fitting in init_valid_attributes() and init_default_attributes() of you're ::db class, the connect method might be the final place to be modified.</p> </dd> 
<dt>DBI::DBD::SqlEngine::db</dt> 
<dd>Contains the methods which are called through DBI database handles ($dbh). e.g.,  <pre>  $sth = $dbh-&gt;prepare (&quot;select * from foo&quot;);
  # returns the f_encoding setting for table foo
  $dbh-&gt;csv_get_meta (&quot;foo&quot;, &quot;f_encoding&quot;);
    </pre> <p>DBI::DBD::SqlEngine provides the typical methods required here. Developers who write DBI drivers based on DBI::DBD::SqlEngine need to override the methods &quot;set_versions&quot; and &quot;init_valid_attributes&quot;.</p> </dd> 
<dt>DBI::DBD::SqlEngine::TieMeta;</dt> 
<dd>Provides the tie-magic for &quot;$dbh-&gt;{$drv_pfx . &quot;_meta&quot;}&quot;. Routes &quot;STORE&quot; through &quot;$drv-&gt;set_sql_engine_meta()&quot; and &quot;FETCH&quot; through &quot;$drv-&gt;get_sql_engine_meta()&quot;. &quot;DELETE&quot; is not supported, you have to execute a &quot;DROP TABLE&quot; statement, where applicable.</dd> 
<dt>DBI::DBD::SqlEngine::TieTables;</dt> 
<dd>Provides the tie-magic for tables in &quot;$dbh-&gt;{$drv_pfx . &quot;_meta&quot;}&quot;. Routes &quot;STORE&quot; though &quot;$tblClass-&gt;set_table_meta_attr()&quot; and &quot;FETCH&quot; though &quot;$tblClass-&gt;get_table_meta_attr()&quot;. &quot;DELETE&quot; removes an attribute from the <i>meta object</i> retrieved by &quot;$tblClass-&gt;get_table_meta()&quot;.</dd> 
<dt>DBI::DBD::SqlEngine::st</dt> 
<dd>Contains the methods to deal with prepared statement handles. e.g.,  <pre>  $sth-&gt;execute () or die $sth-&gt;errstr;
    </pre> </dd> 
<dt>DBI::DBD::SqlEngine::TableSource;</dt> 
<dd>Base class for 3rd party table sources:  <pre>  $dbh-&gt;{sql_table_source} = &quot;DBD::Foo::TableSource&quot;;
    </pre> </dd> 
<dt>DBI::DBD::SqlEngine::DataSource;</dt> 
<dd>Base class for 3rd party data sources:  <pre>  $dbh-&gt;{sql_data_source} = &quot;DBD::Foo::DataSource&quot;;
    </pre> </dd> 
<dt>DBI::DBD::SqlEngine::Statement;</dt> 
<dd>Base class for derived drivers statement engine. Implements &quot;open_table&quot;.</dd> 
<dt>DBI::DBD::SqlEngine::Table;</dt> 
<dd>Contains tailoring between SQL engine's requirements and &quot;DBI::DBD::SqlEngine&quot; magic for finding the right tables and storage. Builds bridges between &quot;sql_meta&quot; handling of &quot;DBI::DBD::SqlEngine::db&quot;, table initialization for SQL engines and <i>meta object</i>'s attribute management for derived drivers.</dd>
</dl> <h3>DBI::DBD::SqlEngine</h3>
<p>This is the main package containing the routines to initialize DBI::DBD::SqlEngine based DBI drivers. Primarily the &quot;DBI::DBD::SqlEngine::driver&quot; method is invoked, either directly from DBI when the driver is initialized or from the derived class.</p>

<pre>  package DBD::DBM;
  use base qw( DBI::DBD::SqlEngine );
  sub driver {
      my ( $class, $attr ) = @_;
      ...
      my $drh = $class-&gt;SUPER::driver( $attr );
      ...
      return $drh;
  }
</pre>
<p>It is not necessary to implement your own driver method as long as additional initialization (e.g. installing more private driver methods) is not required. You do not need to call &quot;setup_driver&quot; as DBI::DBD::SqlEngine takes care of it.</p> <h3>DBI::DBD::SqlEngine::dr</h3>
<p>The driver package contains the methods DBI calls indirectly via the DBI interface (see &quot;DBI Class Methods&quot; in DBI).</p>
<p>DBI::DBD::SqlEngine based DBI drivers usually do not need to implement anything here, it is enough to do the basic initialization:</p>

<pre>  package DBD:XXX::dr;
  our @ISA = qw (DBI::DBD::SqlEngine::dr);
  our $imp_data_size     = 0;
  our $data_sources_attr = undef;
  $DBD::XXX::ATTRIBUTION = &quot;DBD::XXX $DBD::XXX::VERSION by Hans Mustermann&quot;;
</pre>
<p><i>Methods provided by </i><i>&quot;DBI::DBD::SqlEngine::dr&quot;</i><i>:</i></p>
<dl> 
<dt>connect</dt> 
<dd>Supervises the driver bootstrap when calling  <pre>  DBI-&gt;connect( &quot;dbi:Foo&quot;, , , { ... } );
    </pre> <p>First it instantiates a new driver using &quot;DBI::_new_dbh&quot;. After that, initial bootstrap of the newly instantiated driver is done by</p>  <pre>  $dbh-&gt;func( 0, &quot;init_default_attributes&quot; );
    </pre> <p>The first argument (0) signals that this is the very first call to &quot;init_default_attributes&quot;. Modern drivers understand that and do early stage setup here after calling</p>  <pre>  package DBD::Foo::db;
  our @ISA = qw(DBI::DBD::SqlEngine::db);
  
  sub init_default_attributes {
    my ($dbh, $phase) = @_;
    $dbh-&gt;SUPER::init_default_attributes($phase);
    ...; # own setup code, maybe separated by phases
  }
    </pre> <p>When the $phase argument is passed down until &quot;DBI::DBD::SqlEngine::db::init_default_attributes&quot;, connect() recognizes a <i>modern</i> driver and initializes the attributes from <i>DSN</i> and <i>$attr</i><i></i> arguments passed via &quot;DBI-&gt;connect( $dsn, $user, $pass, \%attr )&quot;.</p> <p>At the end of the attribute initialization after <i>phase 0</i>, connect() invoked &quot;init_default_attributes&quot; again for <i>phase 1</i>:</p>  <pre>  $dbh-&gt;func( 1, &quot;init_default_attributes&quot; );
    </pre> </dd> 
<dt>data_sources</dt> 
<dd>Returns a list of <i>DSN</i>'s using the &quot;data_sources&quot; method of the class specified in &quot;$dbh-&gt;{sql_table_source}&quot; or via &quot;\%attr&quot;:  <pre>  @ary = DBI-&gt;data_sources($driver);
  @ary = DBI-&gt;data_sources($driver, \%attr);
    </pre> </dd> 
<dt>disconnect_all</dt> 
<dd>&quot;DBI::DBD::SqlEngine&quot; doesn't have an overall driver cache, so nothing happens here at all.</dd>
</dl> <h3>DBI::DBD::SqlEngine::db</h3>
<p>This package defines the database methods, which are called via the DBI database handle $dbh.</p>
<p><i>Methods provided by </i><i>&quot;DBI::DBD::SqlEngine::db&quot;</i><i>:</i></p>
<dl> 
<dt>ping</dt> 
<dd>Simply returns the content of the &quot;Active&quot; attribute. Override when your driver needs more complicated actions here.</dd> 
<dt>prepare</dt> 
<dd>Prepares a new SQL statement to execute. Returns a statement handle, $sth - instance of the DBD:XXX::st. It is neither required nor recommended to override this method.</dd> 
<dt>validate_FETCH_attr</dt> 
<dd>Called by &quot;FETCH&quot; to allow inherited drivers do their own attribute name validation. Calling convention is similar to &quot;FETCH&quot; and the return value is the approved attribute name.  <pre>    return $validated_attribute_name;
    </pre> <p>In case of validation fails (e.g. accessing private attribute or similar), &quot;validate_FETCH_attr&quot; is permitted to throw an exception.</p> </dd> 
<dt>FETCH</dt> 
<dd>Fetches an attribute of a DBI database object. Private handle attributes must have a prefix (this is mandatory). If a requested attribute is detected as a private attribute without a valid prefix, the driver prefix (written as $drv_prefix) is added. <p>The driver prefix is extracted from the attribute name and verified against &quot;$dbh-&gt;{ $drv_prefix . &quot;valid_attrs&quot; }&quot; (when it exists). If the requested attribute value is not listed as a valid attribute, this method croaks. If the attribute is valid and readonly (listed in &quot;$dbh-&gt;{ $drv_prefix . &quot;readonly_attrs&quot; }&quot; when it exists), a real copy of the attribute value is returned. So it's not possible to modify &quot;f_valid_attrs&quot; from outside of DBI::DBD::SqlEngine::db or a derived class.</p> </dd> 
<dt>validate_STORE_attr</dt> 
<dd>Called by &quot;STORE&quot; to allow inherited drivers do their own attribute name validation. Calling convention is similar to &quot;STORE&quot; and the return value is the approved attribute name followed by the approved new value.  <pre>    return ($validated_attribute_name, $validated_attribute_value);
    </pre> <p>In case of validation fails (e.g. accessing private attribute or similar), &quot;validate_STORE_attr&quot; is permitted to throw an exception (&quot;DBI::DBD::SqlEngine::db::validate_STORE_attr&quot; throws an exception when someone tries to assign value other than &quot;SQL_IC_UPPER .. SQL_IC_MIXED&quot; to &quot;$dbh-&gt;{sql_identifier_case}&quot; or &quot;$dbh-&gt;{sql_quoted_identifier_case}&quot;).</p> </dd> 
<dt>STORE</dt> 
<dd>Stores a database private attribute. Private handle attributes must have a prefix (this is mandatory). If a requested attribute is detected as a private attribute without a valid prefix, the driver prefix (written as $drv_prefix) is added. If the database handle has an attribute &quot;${drv_prefix}_valid_attrs&quot; - for attribute names which are not listed in that hash, this method croaks. If the database handle has an attribute &quot;${drv_prefix}_readonly_attrs&quot;, only attributes which are not listed there can be stored (once they are initialized). Trying to overwrite such an immutable attribute forces this method to croak. <p>An example of a valid attributes list can be found in &quot;DBI::DBD::SqlEngine::db::init_valid_attributes&quot;.</p> </dd> 
<dt>set_versions</dt> 
<dd>This method sets the attributes &quot;f_version&quot;, &quot;sql_nano_version&quot;, &quot;sql_statement_version&quot; and (if not prohibited by a restrictive &quot;${prefix}_valid_attrs&quot;) &quot;${prefix}_version&quot;. <p>This method is called at the end of the &quot;connect ()&quot; phase.</p> <p>When overriding this method, do not forget to invoke the superior one.</p> </dd> 
<dt>init_valid_attributes</dt> 
<dd>This method is called after the database handle is instantiated as the first attribute initialization. <p>&quot;DBI::DBD::SqlEngine::db::init_valid_attributes&quot; initializes the attributes &quot;sql_valid_attrs&quot; and &quot;sql_readonly_attrs&quot;.</p> <p>When overriding this method, do not forget to invoke the superior one, preferably before doing anything else.</p> </dd> 
<dt>init_default_attributes</dt> 
<dd>This method is called after the database handle is instantiated to initialize the default attributes. It expects one argument: $phase. If $phase is not given, &quot;connect&quot; of &quot;DBI::DBD::SqlEngine::dr&quot; expects this is an old-fashioned driver which isn't capable of multi-phased initialization. <p>&quot;DBI::DBD::SqlEngine::db::init_default_attributes&quot; initializes the attributes &quot;sql_identifier_case&quot;, &quot;sql_quoted_identifier_case&quot;, &quot;sql_handler&quot;, &quot;sql_init_order&quot;, &quot;sql_meta&quot;, &quot;sql_engine_version&quot;, &quot;sql_nano_version&quot; and &quot;sql_statement_version&quot; when SQL::Statement is available.</p> <p>It sets &quot;sql_init_order&quot; to the given $phase.</p> <p>When the derived implementor class provides the attribute to validate attributes (e.g. &quot;$dbh-&gt;{dbm_valid_attrs} = {...};&quot;) or the attribute containing the immutable attributes (e.g. &quot;$dbh-&gt;{dbm_readonly_attrs} = {...};&quot;), the attributes &quot;drv_valid_attrs&quot;, &quot;drv_readonly_attrs&quot; and &quot;drv_version&quot; are added (when available) to the list of valid and immutable attributes (where &quot;drv_&quot; is interpreted as the driver prefix).</p> </dd> 
<dt>get_versions</dt> 
<dd>This method is called by the code injected into the instantiated driver to provide the user callable driver method &quot;${prefix}versions&quot; (e.g. &quot;dbm_versions&quot;, &quot;csv_versions&quot;, ...). <p>The DBI::DBD::SqlEngine implementation returns all version information known by DBI::DBD::SqlEngine (e.g. DBI version, Perl version, DBI::DBD::SqlEngine version and the SQL handler version).</p> <p>&quot;get_versions&quot; takes the $dbh as the first argument and optionally a second argument containing a table name. The second argument is not evaluated in &quot;DBI::DBD::SqlEngine::db::get_versions&quot; itself - but might be in the future.</p> <p>If the derived implementor class provides a method named &quot;get_${drv_prefix}versions&quot;, this is invoked and the return value of it is associated to the derived driver name:</p>  <pre>    if (my $dgv = $dbh-&gt;{ImplementorClass}-&gt;can (&quot;get_&quot; . $drv_prefix . &quot;versions&quot;) {
        (my $derived_driver = $dbh-&gt;{ImplementorClass}) =~ s/::db$//;
        $versions{$derived_driver} = &amp;$dgv ($dbh, $table);
    }
    </pre> <p>Override it to add more version information about your module, (e.g. some kind of parser version in case of DBD::CSV, ...), if one line is not enough room to provide all relevant information.</p> </dd> 
<dt>sql_parser_object</dt> 
<dd>Returns a SQL::Parser instance, when &quot;sql_handler&quot; is set to &quot;SQL::Statement&quot;. The parser instance is stored in &quot;sql_parser_object&quot;. <p>It is not recommended to override this method.</p> </dd> 
<dt>disconnect</dt> 
<dd>Disconnects from a database. All local table information is discarded and the &quot;Active&quot; attribute is set to 0.</dd> 
<dt>type_info_all</dt> 
<dd>Returns information about all the types supported by DBI::DBD::SqlEngine.</dd> 
<dt>table_info</dt> 
<dd>Returns a statement handle which is prepared to deliver information about all known tables.</dd> 
<dt>list_tables</dt> 
<dd>Returns a list of all known table names.</dd> 
<dt>quote</dt> 
<dd>Quotes a string for use in SQL statements.</dd> 
<dt>commit</dt> 
<dd>Warns about a useless call (if warnings enabled) and returns. DBI::DBD::SqlEngine is typically a driver which commits every action instantly when executed.</dd> 
<dt>rollback</dt> 
<dd>Warns about a useless call (if warnings enabled) and returns. DBI::DBD::SqlEngine is typically a driver which commits every action instantly when executed.</dd>
</dl>
<p><i>Attributes used by </i><i>&quot;DBI::DBD::SqlEngine::db&quot;</i><i>:</i></p>
<p>This section describes attributes which are important to developers of DBI Database Drivers derived from &quot;DBI::DBD::SqlEngine&quot;.</p>
<dl> 
<dt>sql_init_order</dt> 
<dd>This attribute contains a hash with priorities as key and an array containing the $dbh attributes to be initialized during before/after other attributes. <p>&quot;DBI::DBD::SqlEngine&quot; initializes following attributes:</p>  <pre>  $dbh-&gt;{sql_init_order} = {
       0 =&gt; [qw( Profile RaiseError PrintError AutoCommit )],
      90 =&gt; [ &quot;sql_meta&quot;, $dbh-&gt;{$drv_pfx_meta} ? $dbh-&gt;{$drv_pfx_meta} : () ]
  }
    </pre> <p>The default priority of not listed attribute keys is 50. It is well known that a lot of attributes needed to be set before some table settings are initialized. For example, for DBD::DBM, when using</p>  <pre>  my $dbh = DBI-&gt;connect( &quot;dbi:DBM:&quot;, undef, undef, {
      f_dir =&gt; &quot;/path/to/dbm/databases&quot;,
      dbm_type =&gt; &quot;BerkeleyDB&quot;,
      dbm_mldbm =&gt; &quot;JSON&quot;, # use MLDBM::Serializer::JSON
      dbm_tables =&gt; {
          quick =&gt; {
              dbm_type =&gt; &quot;GDBM_File&quot;,
              dbm_MLDBM =&gt; &quot;FreezeThaw&quot;
          }
      }
  });
    </pre> <p>This defines a known table &quot;quick&quot; which uses the GDBM_File backend and FreezeThaw as serializer instead of the overall default BerkeleyDB and JSON. <b>But</b> all files containing the table data have to be searched in &quot;$dbh-&gt;{f_dir}&quot;, which requires &quot;$dbh-&gt;{f_dir}&quot; must be initialized before &quot;$dbh-&gt;{sql_meta}-&gt;{quick}&quot; is initialized by &quot;bootstrap_table_meta&quot; method of &quot;DBI::DBD::SqlEngine::Table&quot; to get &quot;$dbh-&gt;{sql_meta}-&gt;{quick}-&gt;{f_dir}&quot; being initialized properly.</p> </dd> 
<dt>sql_init_phase</dt> 
<dd>This attribute is only set during the initialization steps of the DBI Database Driver. It contains the value of the currently run initialization phase. Currently supported phases are <i>phase 0</i> and <i>phase 1</i>. This attribute is set in &quot;init_default_attributes&quot; and removed in &quot;init_done&quot;.</dd> 
<dt>sql_engine_in_gofer</dt> 
<dd>This value has a true value in case of this driver is operated via DBD::Gofer. The impact of being operated via Gofer is a read-only driver (not read-only databases!), so you cannot modify any attributes later - neither any table settings. <b>But</b> you won't get an error in cases you modify table attributes, so please carefully watch &quot;sql_engine_in_gofer&quot;.</dd> 
<dt>sql_table_source</dt> 
<dd>Names a class which is responsible for delivering <i>data sources</i> and <i>available tables</i> (Database Driver related). <i>data sources</i> here refers to &quot;data_sources&quot; in DBI, not &quot;sql_data_source&quot;. <p>See &quot;DBI::DBD::SqlEngine::TableSource&quot; for details.</p> </dd> 
<dt>sql_data_source</dt> 
<dd>Name a class which is responsible for handling table resources open and completing table names requested via SQL statements. <p>See &quot;DBI::DBD::SqlEngine::DataSource&quot; for details.</p> </dd> 
<dt>sql_dialect</dt> 
<dd>Controls the dialect understood by SQL::Parser. Possible values (delivery state of SQL::Statement):  <pre>  * ANSI
  * CSV
  * AnyData
    </pre> <p>Defaults to &quot;CSV&quot;. Because an SQL::Parser is instantiated only once and SQL::Parser doesn't allow one to modify the dialect once instantiated, it's strongly recommended to set this flag before any statement is executed (best place is connect attribute hash).</p> </dd>
</dl> <h3>DBI::DBD::SqlEngine::st</h3>
<p>Contains the methods to deal with prepared statement handles:</p>
<dl> 
<dt>bind_param</dt> 
<dd>Common routine to bind placeholders to a statement for execution. It is dangerous to override this method without detailed knowledge about the DBI::DBD::SqlEngine internal storage structure.</dd> 
<dt>execute</dt> 
<dd>Executes a previously prepared statement (with placeholders, if any).</dd> 
<dt>finish</dt> 
<dd>Finishes a statement handle, discards all buffered results. The prepared statement is not discarded so the statement can be executed again.</dd> 
<dt>fetch</dt> 
<dd>Fetches the next row from the result-set. This method may be rewritten in a later version and if it's overridden in a derived class, the derived implementation should not rely on the storage details.</dd> 
<dt>fetchrow_arrayref</dt> 
<dd>Alias for &quot;fetch&quot;.</dd> 
<dt>FETCH</dt> 
<dd>Fetches statement handle attributes. Supported attributes (for full overview see &quot;Statement Handle Attributes&quot; in DBI) are &quot;NAME&quot;, &quot;TYPE&quot;, &quot;PRECISION&quot; and &quot;NULLABLE&quot;. Each column is returned as &quot;NULLABLE&quot; which might be wrong depending on the derived backend storage. If the statement handle has private attributes, they can be fetched using this method, too. <b>Note</b> that statement attributes are not associated with any table used in this statement. <p>This method usually requires extending in a derived implementation. See DBD::CSV or DBD::DBM for some example.</p> </dd> 
<dt>STORE</dt> 
<dd>Allows storing of statement private attributes. No special handling is currently implemented here.</dd> 
<dt>rows</dt> 
<dd>Returns the number of rows affected by the last execute. This method might return &quot;undef&quot;.</dd>
</dl> <h3>DBI::DBD::SqlEngine::TableSource</h3>
<p>Provides data sources and table information on database driver and database handle level.</p>

<pre>  package DBI::DBD::SqlEngine::TableSource;
  sub data_sources ($;$) {
    my ( $class, $drh, $attrs ) = @_;
    ...
  }
  sub avail_tables {
    my ( $class, $drh ) = @_;
    ...
  }
</pre>
<p>The &quot;data_sources&quot; method is called when the user invokes any of the following:</p>

<pre>  @ary = DBI-&gt;data_sources($driver);
  @ary = DBI-&gt;data_sources($driver, \%attr);
  
  @ary = $dbh-&gt;data_sources();
  @ary = $dbh-&gt;data_sources(\%attr);
</pre>
<p>The &quot;avail_tables&quot; method is called when the user invokes any of the following:</p>

<pre>  @names = $dbh-&gt;tables( $catalog, $schema, $table, $type );
  
  $sth = $dbh-&gt;table_info( $catalog, $schema, $table, $type );
  $sth = $dbh-&gt;table_info( $catalog, $schema, $table, $type, \%attr );
  $dbh-&gt;func( &quot;list_tables&quot; );
</pre>
<p>Every time where an &quot;\%attr&quot; argument can be specified, this &quot;\%attr&quot; object's &quot;sql_table_source&quot; attribute is preferred over the $dbh attribute or the driver default.</p> <h3>DBI::DBD::SqlEngine::DataSource</h3>
<p>Provides base functionality for dealing with tables. It is primarily designed for allowing transparent access to files on disk or already opened (file-)streams (e.g. for DBD::CSV).</p>
<p>Derived classes shall be restricted to similar functionality, too (e.g. opening streams from an archive, transparently compress/uncompress log files before parsing them,</p>

<pre>  package DBI::DBD::SqlEngine::DataSource;
  sub complete_table_name ($$;$) {
    my ( $self, $meta, $table, $respect_case ) = @_;
    ...
  }
</pre>
<p>The method &quot;complete_table_name&quot; is called when first setting up the <i>meta information</i> for a table:</p>

<pre>  &quot;SELECT user.id, user.name, user.shell FROM user WHERE ...&quot;
</pre>
<p>results in opening the table &quot;user&quot;. First step of the table open process is completing the name. Let's imagine you're having a DBD::CSV handle with following settings:</p>

<pre>  $dbh-&gt;{sql_identifier_case} = SQL_IC_LOWER;
  $dbh-&gt;{f_ext} = '.lst';
  $dbh-&gt;{f_dir} = '/data/web/adrmgr';
</pre>
<p>Those settings will result in looking for files matching &quot;[Uu][Ss][Ee][Rr](\.lst)?$&quot; in &quot;/data/web/adrmgr/&quot;. The scanning of the directory &quot;/data/web/adrmgr/&quot; and the pattern match check will be done in &quot;DBD::File::DataSource::File&quot; by the &quot;complete_table_name&quot; method.</p>
<p>If you intend to provide other sources of data streams than files, in addition to provide an appropriate &quot;complete_table_name&quot; method, a method to open the resource is required:</p>

<pre>  package DBI::DBD::SqlEngine::DataSource;
  sub open_data ($) {
    my ( $self, $meta, $attrs, $flags ) = @_;
    ...
  }
</pre>
<p>After the method &quot;open_data&quot; has been run successfully, the table's meta information are in a state which allows the table's data accessor methods will be able to fetch/store row information. Implementation details heavily depends on the table implementation, whereby the most famous is surely DBD::File::Table.</p> <h3>DBI::DBD::SqlEngine::Statement</h3>
<p>Derives from DBI::SQL::Nano::Statement for unified naming when deriving new drivers. No additional feature is provided from here.</p> <h3>DBI::DBD::SqlEngine::Table</h3>
<p>Derives from DBI::SQL::Nano::Table for unified naming when deriving new drivers.</p>
<p>You should consult the documentation of &quot;SQL::Eval::Table&quot; (see SQL::Eval) to get more information about the abstract methods of the table's base class you have to override and a description of the table meta information expected by the SQL engines.</p>
<dl> 
<dt>bootstrap_table_meta</dt> 
<dd>Initializes a table meta structure. Can be safely overridden in a derived class, as long as the &quot;SUPER&quot; method is called at the end of the overridden method. <p>It copies the following attributes from the database into the table meta data &quot;$dbh-&gt;{ReadOnly}&quot; into &quot;$meta-&gt;{readonly}&quot;, &quot;sql_identifier_case&quot; and &quot;sql_data_source&quot; and makes them sticky to the table.</p> <p>This method should be called before you attempt to map between file name and table name to ensure the correct directory, extension etc. are used.</p> </dd> 
<dt>init_table_meta</dt> 
<dd>Initializes more attributes of the table meta data - usually more expensive ones (e.g. those which require class instantiations) - when the file name and the table name could mapped.</dd> 
<dt>get_table_meta</dt> 
<dd>Returns the table meta data. If there are none for the required table, a new one is initialized. When after bootstrapping a new <i>table_meta</i> and completing the table name a mapping can be established between an existing <i>table_meta</i> and the new bootstrapped one, the already existing is used and a mapping shortcut between the recent used table name and the already known table name is hold in &quot;$dbh-&gt;{sql_meta_map}&quot;. When it fails, nothing is returned. On success, the name of the table and the meta data structure is returned.</dd> 
<dt>get_table_meta_attr</dt> 
<dd>Returns a single attribute from the table meta data. If the attribute name appears in %compat_map, the attribute name is updated from there.</dd> 
<dt>set_table_meta_attr</dt> 
<dd>Sets a single attribute in the table meta data. If the attribute name appears in %compat_map, the attribute name is updated from there.</dd> 
<dt>table_meta_attr_changed</dt> 
<dd>Called when an attribute of the meta data is modified. <p>If the modified attribute requires to reset a calculated attribute, the calculated attribute is reset (deleted from meta data structure) and the <i>initialized</i> flag is removed, too. The decision is made based on %register_reset_on_modify.</p> </dd> 
<dt>register_reset_on_modify</dt> 
<dd>Allows &quot;set_table_meta_attr&quot; to reset meta attributes when special attributes are modified. For DBD::File, modifying one of &quot;f_file&quot;, &quot;f_dir&quot;, &quot;f_ext&quot; or &quot;f_lockfile&quot; will reset &quot;f_fqfn&quot;. DBD::DBM extends the list for &quot;dbm_type&quot; and &quot;dbm_mldbm&quot; to reset the value of &quot;dbm_tietype&quot;. <p>If your DBD has calculated values in the meta data area, then call &quot;register_reset_on_modify&quot;:</p>  <pre>    my %reset_on_modify = ( &quot;xxx_foo&quot; =&gt; &quot;xxx_bar&quot; );
    __PACKAGE__-&gt;register_reset_on_modify( \%reset_on_modify );
    </pre> </dd> 
<dt>register_compat_map</dt> 
<dd>Allows &quot;get_table_meta_attr&quot; and &quot;set_table_meta_attr&quot; to update the attribute name to the current favored one:  <pre>    # from DBD::DBM
    my %compat_map = ( &quot;dbm_ext&quot; =&gt; &quot;f_ext&quot; );
    __PACKAGE__-&gt;register_compat_map( \%compat_map );
    </pre> </dd> 
<dt>open_data</dt> 
<dd>Called to open the table's data storage. This is silently forwarded to &quot;$meta-&gt;{sql_data_source}-&gt;open_data()&quot;. <p>After this is done, a derived class might add more steps in an overridden &quot;open_file&quot; method.</p> </dd> 
<dt>new</dt> 
<dd>Instantiates the table. This is done in 3 steps:  <pre> 1. get the table meta data
 2. open the data file
 3. bless the table data structure using inherited constructor new
    </pre> <p>It is not recommended to override the constructor of the table class. Find a reasonable place to add you extensions in one of the above four methods.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>The module DBI::DBD::SqlEngine is currently maintained by</p>
<p>H.Merijn Brand &lt; hmbrand at cpan.org &gt; and Jens Rehsack &lt; rehsack at googlemail.com &gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010-2026 by H.Merijn Brand &amp; Jens Rehsack</p>
<p>All rights reserved.</p>
<p>You may freely distribute and/or modify this module under the terms of either the GNU General Public License (GPL) or the Artistic License, as specified in the Perl README file.</p>
