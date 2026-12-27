---
title: "DBD::File::Developers(3)"
name: "dbd-file-developers"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-file-developers/"
description: "DBD::File::Developers – Developers documentation for DBD::File"
---

<p>DBD::File::Developers – Developers documentation for DBD::File</p> <h2>SYNOPSIS</h2>
<pre><code>    package DBD::myDriver;
    use base qw( DBD::File );
    sub driver {
        ...
        my $drh = $proto-&gt;SUPER::driver ($attr);
        ...
        return $drh-&gt;{class};
        }
    sub CLONE { ... }
    package DBD::myDriver::dr;
    @ISA = qw( DBD::File::dr );
    sub data_sources { ... }
    ...
    package DBD::myDriver::db;
    @ISA = qw( DBD::File::db );
    sub init_valid_attributes { ... }
    sub init_default_attributes { ... }
    sub set_versions { ... }
    sub validate_STORE_attr { my ($dbh, $attrib, $value) = @_; ... }
    sub validate_FETCH_attr { my ($dbh, $attrib) = @_; ... }
    sub get_myd_versions { ... }
    package DBD::myDriver::st;
    @ISA = qw( DBD::File::st );
    sub FETCH { ... }
    sub STORE { ... }
    package DBD::myDriver::Statement;
    @ISA = qw( DBD::File::Statement );
    package DBD::myDriver::Table;
    @ISA = qw( DBD::File::Table );
    my %reset_on_modify = (
        myd_abc =&gt; "myd_foo",
        myd_mno =&gt; "myd_bar",
        );
    __PACKAGE__-&gt;register_reset_on_modify (\%reset_on_modify);
    my %compat_map = (
        abc =&gt; 'foo_abc',
        xyz =&gt; 'foo_xyz',
        );
    __PACKAGE__-&gt;register_compat_map (\%compat_map);
    sub bootstrap_table_meta { ... }
    sub init_table_meta { ... }
    sub table_meta_attr_changed { ... }
    sub open_data { ... }
    sub fetch_row { ... }
    sub push_row { ... }
    sub push_names { ... }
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
<p>This document describes how DBD developers can write DBD::File based DBI drivers. It supplements DBI::DBD and DBI::DBD::SqlEngine::Developers, which you should read first.</p> <h2>CLASSES</h2>
<p>Each DBI driver must provide a package global &quot;driver&quot; method and three DBI related classes:</p>
<dl> 
<dt>DBD::File::dr</dt> 
<dd>Driver package, contains the methods DBI calls indirectly via DBI interface:  <pre>  DBI-&gt;connect ('DBI:DBM:', undef, undef, {})
  # invokes
  package DBD::DBM::dr;
  @DBD::DBM::dr::ISA = qw( DBD::File::dr );
  sub connect ($$;$$$) {
      ...
      }
    </pre> <p>Similar for &quot;data_sources&quot; and &quot;disconnect_all&quot;.</p> <p>Pure Perl DBI drivers derived from DBD::File do not usually need to override any of the methods provided through the DBD::XXX::dr package however if you need additional initialization in the connect method you may need to.</p> </dd> 
<dt>DBD::File::db</dt> 
<dd>Contains the methods which are called through DBI database handles ($dbh). e.g.,  <pre>  $sth = $dbh-&gt;prepare (&quot;select * from foo&quot;);
  # returns the f_encoding setting for table foo
  $dbh-&gt;csv_get_meta (&quot;foo&quot;, &quot;f_encoding&quot;);
    </pre> <p>DBD::File provides the typical methods required here. Developers who write DBI drivers based on DBD::File need to override the methods &quot;set_versions&quot; and &quot;init_valid_attributes&quot;.</p> </dd> 
<dt>DBD::File::st</dt> 
<dd>Contains the methods to deal with prepared statement handles. e.g.,  <pre>  $sth-&gt;execute () or die $sth-&gt;errstr;
    </pre> </dd>
</dl> <h3>DBD::File</h3>
<p>This is the main package containing the routines to initialize DBD::File based DBI drivers. Primarily the &quot;DBD::File::driver&quot; method is invoked, either directly from DBI when the driver is initialized or from the derived class.</p>

<pre>  package DBD::DBM;
  use base qw( DBD::File );
  sub driver {
      my ($class, $attr) = @_;
      ...
      my $drh = $class-&gt;SUPER::driver ($attr);
      ...
      return $drh;
      }
</pre>
<p>It is not necessary to implement your own driver method as long as additional initialization (e.g. installing more private driver methods) is not required. You do not need to call &quot;setup_driver&quot; as DBD::File takes care of it.</p> <h3>DBD::File::dr</h3>
<p>The driver package contains the methods DBI calls indirectly via the DBI interface (see &quot;DBI Class Methods&quot; in DBI).</p>
<p>DBD::File based DBI drivers usually do not need to implement anything here, it is enough to do the basic initialization:</p>

<pre>  package DBD:XXX::dr;
  @DBD::XXX::dr::ISA = qw (DBD::File::dr);
  $DBD::XXX::dr::imp_data_size     = 0;
  $DBD::XXX::dr::data_sources_attr = undef;
  $DBD::XXX::ATTRIBUTION = &quot;DBD::XXX $DBD::XXX::VERSION by Hans Mustermann&quot;;
</pre> <h3>DBD::File::db</h3>
<p>This package defines the database methods, which are called via the DBI database handle $dbh.</p>
<p>Methods provided by DBD::File:</p>
<dl> 
<dt>ping</dt> 
<dd>Simply returns the content of the &quot;Active&quot; attribute. Override when your driver needs more complicated actions here.</dd> 
<dt>prepare</dt> 
<dd>Prepares a new SQL statement to execute. Returns a statement handle, $sth - instance of the DBD:XXX::st. It is neither required nor recommended to override this method.</dd> 
<dt>FETCH</dt> 
<dd>Fetches an attribute of a DBI database object. Private handle attributes must have a prefix (this is mandatory). If a requested attribute is detected as a private attribute without a valid prefix, the driver prefix (written as $drv_prefix) is added. <p>The driver prefix is extracted from the attribute name and verified against &quot;$dbh-&gt;{$drv_prefix . &quot;valid_attrs&quot;}&quot; (when it exists). If the requested attribute value is not listed as a valid attribute, this method croaks. If the attribute is valid and readonly (listed in &quot;$dbh-&gt;{ $drv_prefix . &quot;readonly_attrs&quot; }&quot; when it exists), a real copy of the attribute value is returned. So it's not possible to modify &quot;f_valid_attrs&quot; from outside of DBD::File::db or a derived class.</p> </dd> 
<dt>STORE</dt> 
<dd>Stores a database private attribute. Private handle attributes must have a prefix (this is mandatory). If a requested attribute is detected as a private attribute without a valid prefix, the driver prefix (written as $drv_prefix) is added. If the database handle has an attribute &quot;${drv_prefix}_valid_attrs&quot; - for attribute names which are not listed in that hash, this method croaks. If the database handle has an attribute &quot;${drv_prefix}_readonly_attrs&quot;, only attributes which are not listed there can be stored (once they are initialized). Trying to overwrite such an immutable attribute forces this method to croak. <p>An example of a valid attributes list can be found in &quot;DBD::File::db::init_valid_attributes&quot;.</p> </dd> 
<dt>set_versions</dt> 
<dd>This method sets the attribute &quot;f_version&quot; with the version of DBD::File. <p>This method is called at the begin of the &quot;connect ()&quot; phase.</p> <p>When overriding this method, do not forget to invoke the superior one.</p> </dd> 
<dt>init_valid_attributes</dt> 
<dd>This method is called after the database handle is instantiated as the first attribute initialization. <p>&quot;DBD::File::db::init_valid_attributes&quot; initializes the attributes &quot;f_valid_attrs&quot; and &quot;f_readonly_attrs&quot;.</p> <p>When overriding this method, do not forget to invoke the superior one, preferably before doing anything else. Compatibility table attribute access must be initialized here to allow DBD::File to instantiate the map tie:</p>  <pre>    # for DBD::CSV
    $dbh-&gt;{csv_meta} = &quot;csv_tables&quot;;
    # for DBD::DBM
    $dbh-&gt;{dbm_meta} = &quot;dbm_tables&quot;;
    # for DBD::AnyData
    $dbh-&gt;{ad_meta}  = &quot;ad_tables&quot;;
    </pre> </dd> 
<dt>init_default_attributes</dt> 
<dd>This method is called after the database handle is instantiated to initialize the default attributes. <p>&quot;DBD::File::db::init_default_attributes&quot; initializes the attributes &quot;f_dir&quot;, &quot;f_meta&quot;, &quot;f_meta_map&quot;, &quot;f_version&quot;.</p> <p>When the derived implementor class provides the attribute to validate attributes (e.g. &quot;$dbh-&gt;{dbm_valid_attrs} = {...};&quot;) or the attribute containing the immutable attributes (e.g. &quot;$dbh-&gt;{dbm_readonly_attrs} = {...};&quot;), the attributes &quot;drv_valid_attrs&quot;, &quot;drv_readonly_attrs&quot;, &quot;drv_version&quot; and &quot;drv_meta&quot; are added (when available) to the list of valid and immutable attributes (where &quot;drv_&quot; is interpreted as the driver prefix).</p> <p>If &quot;drv_meta&quot; is set, an attribute with the name in &quot;drv_meta&quot; is initialized providing restricted read/write access to the meta data of the tables using &quot;DBD::File::TieTables&quot; in the first (table) level and &quot;DBD::File::TieMeta&quot; for the meta attribute level. &quot;DBD::File::TieTables&quot; uses &quot;DBD::DRV::Table::get_table_meta&quot; to initialize the second level tied hash on FETCH/STORE. The &quot;DBD::File::TieMeta&quot; class uses &quot;DBD::DRV::Table::get_table_meta_attr&quot; to FETCH attribute values and &quot;DBD::DRV::Table::set_table_meta_attr&quot; to STORE attribute values. This allows it to map meta attributes for compatibility reasons.</p> </dd> 
<dt>get_single_table_meta</dt> 
 
<dt>get_file_meta</dt> 
<dd>Retrieve an attribute from a table's meta information. The method signature is &quot;get_file_meta ($dbh, $table, $attr)&quot;. This method is called by the injected db handle method &quot;${drv_prefix}get_meta&quot;. <p>While get_file_meta allows $table or $attr to be a list of tables or attributes to retrieve, get_single_table_meta allows only one table name and only one attribute name. A table name of '.' (single dot) is interpreted as the default table and this will retrieve the appropriate attribute globally from the dbh. This has the same restrictions as &quot;$dbh-&gt;{$attrib}&quot;.</p> <p>get_file_meta allows '+' and '*' as wildcards for table names and $table being a regular expression matching against the table names (evaluated without the default table). The table name '*' is <i>all currently known tables, including the default one</i>. The table name '+' is <i>all table names which conform to</i> <i>ANSI file name restrictions</i> (/^[_A-Za-z0-9]+$/).</p> <p>The table meta information is retrieved using the get_table_meta and get_table_meta_attr methods of the table class of the implementation.</p> </dd> 
<dt>set_single_table_meta</dt> 
 
<dt>set_file_meta</dt> 
<dd>Sets an attribute in a table's meta information. The method signature is &quot;set_file_meta ($dbh, $table, $attr, $value)&quot;. This method is called by the injected db handle method &quot;${drv_prefix}set_meta&quot;. <p>While set_file_meta allows $table to be a list of tables and $attr to be a hash of several attributes to set, set_single_table_meta allows only one table name and only one attribute name/value pair.</p> <p>The wildcard characters for the table name are the same as for get_file_meta.</p> <p>The table meta information is updated using the get_table_meta and set_table_meta_attr methods of the table class of the implementation.</p> </dd> 
<dt>clear_file_meta</dt> 
<dd>Clears all meta information cached about a table. The method signature is &quot;clear_file_meta ($dbh, $table)&quot;. This method is called by the injected db handle method &quot;${drv_prefix}clear_meta&quot;.</dd>
</dl> <h3>DBD::File::st</h3>
<p>Contains the methods to deal with prepared statement handles:</p>
<dl> 
<dt>FETCH</dt> 
<dd>Fetches statement handle attributes. Supported attributes (for full overview see &quot;Statement Handle Attributes&quot; in DBI) are &quot;NAME&quot;, &quot;TYPE&quot;, &quot;PRECISION&quot; and &quot;NULLABLE&quot; in case that SQL::Statement is used as SQL execution engine and a statement is successful prepared. When SQL::Statement has additional information about a table, those information are returned. Otherwise, the same defaults as in DBI::DBD::SqlEngine are used. <p>This method usually requires extending in a derived implementation. See DBD::CSV or DBD::DBM for some example.</p> </dd>
</dl> <h3>DBD::File::TableSource::FileSystem</h3>
<p>Provides data sources and table information on database driver and database handle level.</p>

<pre>  package DBD::File::TableSource::FileSystem;
  sub data_sources ($;$) {
      my ($class, $drh, $attrs) = @_;
      ...
      }
  sub avail_tables {
      my ($class, $drh) = @_;
      ...
      }
</pre>
<p>The &quot;data_sources&quot; method is called when the user invokes any of the following:</p>

<pre>  @ary = DBI-&gt;data_sources ($driver);
  @ary = DBI-&gt;data_sources ($driver, \%attr);
  
  @ary = $dbh-&gt;data_sources ();
  @ary = $dbh-&gt;data_sources (\%attr);
</pre>
<p>The &quot;avail_tables&quot; method is called when the user invokes any of the following:</p>

<pre>  @names = $dbh-&gt;tables ($catalog, $schema, $table, $type);
  
  $sth   = $dbh-&gt;table_info ($catalog, $schema, $table, $type);
  $sth   = $dbh-&gt;table_info ($catalog, $schema, $table, $type, \%attr);
  $dbh-&gt;func (&quot;list_tables&quot;);
</pre>
<p>Every time where an &quot;\%attr&quot; argument can be specified, this &quot;\%attr&quot; object's &quot;sql_table_source&quot; attribute is preferred over the $dbh attribute or the driver default.</p> <h3>DBD::File::DataSource::Stream</h3>
<pre>  package DBD::File::DataSource::Stream;
  @DBD::File::DataSource::Stream::ISA = 'DBI::DBD::SqlEngine::DataSource';
  sub complete_table_name {
      my ($self, $meta, $file, $respect_case) = @_;
      ...
      }
</pre>
<p>Clears all meta attributes identifying a file: &quot;f_fqfn&quot;, &quot;f_fqbn&quot; and &quot;f_fqln&quot;. The table name is set according to $respect_case and &quot;$meta-&gt;{sql_identifier_case}&quot; (SQL_IC_LOWER, SQL_IC_UPPER).</p>

<pre>  package DBD::File::DataSource::Stream;
  sub apply_encoding {
      my ($self, $meta, $fn) = @_;
      ...
      }
</pre>
<p>Applies the encoding from <i>meta information</i> (&quot;$meta-&gt;{f_encoding}&quot;) to the file handled opened in &quot;open_data&quot;.</p>

<pre>  package DBD::File::DataSource::Stream;
  sub open_data {
      my ($self, $meta, $attrs, $flags) = @_;
      ...
      }
</pre>
<p>Opens (&quot;dup (2)&quot;) the file handle provided in &quot;$meta-&gt;{f_file}&quot;.</p>

<pre>  package DBD::File::DataSource::Stream;
  sub can_flock { ... }
</pre>
<p>Returns whether &quot;flock (2)&quot; is available or not (avoids retesting in subclasses).</p> <h3>DBD::File::DataSource::File</h3>
<pre>  package DBD::File::DataSource::File;
  sub complete_table_name ($$;$) {
      my ($self, $meta, $table, $respect_case) = @_;
      ...
      }
</pre>
<p>The method &quot;complete_table_name&quot; tries to map a filename to the associated table name. It is called with a partially filled meta structure for the resulting table containing at least the following attributes: &quot;f_ext&quot;, &quot;f_dir&quot;, &quot;f_lockfile&quot; and &quot;sql_identifier_case&quot;.</p>
<p>If a file/table map can be found then this method sets the &quot;f_fqfn&quot;, &quot;f_fqbn&quot;, &quot;f_fqln&quot; and &quot;table_name&quot; attributes in the meta structure. If a map cannot be found the table name will be undef.</p>

<pre>  package DBD::File::DataSource::File;
  sub open_data ($) {
      my ($self, $meta, $attrs, $flags) = @_;
      ...
      }
</pre>
<p>Depending on the attributes set in the table's meta data, the following steps are performed. Unless &quot;f_dontopen&quot; is set to a true value, &quot;f_fqfn&quot; must contain the full qualified file name for the table to work on (file2table ensures this). The encoding in &quot;f_encoding&quot; is applied if set and the file is opened. If &quot;&lt;f_fqln &quot;&gt; (full qualified lock name) is set, this file is opened, too. Depending on the value in &quot;f_lock&quot;, the appropriate lock is set on the opened data file or lock file.</p> <h3>DBD::File::Statement</h3>
<p>Derives from DBI::SQL::Nano::Statement to provide following method:</p>
<dl> 
<dt>open_table</dt> 
<dd>Implements the open_table method required by SQL::Statement and DBI::SQL::Nano. All the work for opening the file(s) belonging to the table is handled and parametrized in DBD::File::Table. Unless you intend to add anything to the following implementation, an empty DBD::XXX::Statement package satisfies DBD::File.  <pre>  sub open_table ($$$$$) {
      my ($self, $data, $table, $createMode, $lockMode) = @_;
      my $class = ref $self;
      $class =~ s/::Statement/::Table/;
      my $flags = {
          createMode =&gt; $createMode,
          lockMode   =&gt; $lockMode,
          };
      $self-&gt;{command} eq &quot;DROP&quot; and $flags-&gt;{dropMode} = 1;
      return $class-&gt;new ($data, { table =&gt; $table }, $flags);
      } # open_table
    </pre> </dd>
</dl> <h3>DBD::File::Table</h3>
<p>Derives from DBI::SQL::Nano::Table and provides physical file access for the table data which are stored in the files.</p>
<dl> 
<dt>bootstrap_table_meta</dt> 
<dd>Initializes a table meta structure. Can be safely overridden in a derived class, as long as the &quot;SUPER&quot; method is called at the end of the overridden method. <p>It copies the following attributes from the database into the table meta data &quot;f_dir&quot;, &quot;f_ext&quot;, &quot;f_encoding&quot;, &quot;f_lock&quot;, &quot;f_schema&quot; and &quot;f_lockfile&quot; and makes them sticky to the table.</p> <p>This method should be called before you attempt to map between file name and table name to ensure the correct directory, extension etc. are used.</p> </dd> 
<dt>init_table_meta</dt> 
<dd>Initializes more attributes of the table meta data - usually more expensive ones (e.g. those which require class instantiations) - when the file name and the table name could mapped.</dd> 
<dt>get_table_meta</dt> 
<dd>Returns the table meta data. If there are none for the required table, a new one is initialized. When it fails, nothing is returned. On success, the name of the table and the meta data structure is returned.</dd> 
<dt>get_table_meta_attr</dt> 
<dd>Returns a single attribute from the table meta data. If the attribute name appears in %compat_map, the attribute name is updated from there.</dd> 
<dt>set_table_meta_attr</dt> 
<dd>Sets a single attribute in the table meta data. If the attribute name appears in %compat_map, the attribute name is updated from there.</dd> 
<dt>table_meta_attr_changed</dt> 
<dd>Called when an attribute of the meta data is modified. <p>If the modified attribute requires to reset a calculated attribute, the calculated attribute is reset (deleted from meta data structure) and the <i>initialized</i> flag is removed, too. The decision is made based on %register_reset_on_modify.</p> </dd> 
<dt>register_reset_on_modify</dt> 
<dd>Allows &quot;set_table_meta_attr&quot; to reset meta attributes when special attributes are modified. For DBD::File, modifying one of &quot;f_file&quot;, &quot;f_dir&quot;, &quot;f_ext&quot; or &quot;f_lockfile&quot; will reset &quot;f_fqfn&quot;. DBD::DBM extends the list for &quot;dbm_type&quot; and &quot;dbm_mldbm&quot; to reset the value of &quot;dbm_tietype&quot;. <p>If your DBD has calculated values in the meta data area, then call &quot;register_reset_on_modify&quot;:</p>  <pre>  my %reset_on_modify = (xxx_foo =&gt; &quot;xxx_bar&quot;);
  __PACKAGE__-&gt;register_reset_on_modify (\%reset_on_modify);
    </pre> </dd> 
<dt>register_compat_map</dt> 
<dd>Allows &quot;get_table_meta_attr&quot; and &quot;set_table_meta_attr&quot; to update the attribute name to the current favored one:  <pre>  # from DBD::DBM
  my %compat_map = (dbm_ext =&gt; &quot;f_ext&quot;);
  __PACKAGE__-&gt;register_compat_map (\%compat_map);
    </pre> </dd> 
<dt>open_file</dt> 
<dd>Called to open the table's data file. <p>Depending on the attributes set in the table's meta data, the following steps are performed. Unless &quot;f_dontopen&quot; is set to a true value, &quot;f_fqfn&quot; must contain the full qualified file name for the table to work on (file2table ensures this). The encoding in &quot;f_encoding&quot; is applied if set and the file is opened. If &quot;&lt;f_fqln &quot;&gt; (full qualified lock name) is set, this file is opened, too. Depending on the value in &quot;f_lock&quot;, the appropriate lock is set on the opened data file or lock file.</p> <p>After this is done, a derived class might add more steps in an overridden &quot;open_file&quot; method.</p> </dd> 
<dt>new</dt> 
<dd>Instantiates the table. This is done in 3 steps:  <pre> 1. get the table meta data
 2. open the data file
 3. bless the table data structure using inherited constructor new
    </pre> <p>It is not recommended to override the constructor of the table class. Find a reasonable place to add you extensions in one of the above four methods.</p> </dd> 
<dt>drop</dt> 
<dd>Implements the abstract table method for the &quot;DROP&quot; command. Discards table meta data after all files belonging to the table are closed and unlinked. <p>Overriding this method might be reasonable in very rare cases.</p> </dd> 
<dt>seek</dt> 
<dd>Implements the abstract table method used when accessing the table from the engine. &quot;seek&quot; is called every time the engine uses dumb algorithms for iterating over the table content.</dd> 
<dt>truncate</dt> 
<dd>Implements the abstract table method used when dumb table algorithms for &quot;UPDATE&quot; or &quot;DELETE&quot; need to truncate the table storage after the last written row.</dd>
</dl>
<p>You should consult the documentation of &quot;SQL::Eval::Table&quot; (see SQL::Eval) to get more information about the abstract methods of the table's base class you have to override and a description of the table meta information expected by the SQL engines.</p> <h2>AUTHOR</h2>
<p>The module DBD::File is currently maintained by</p>
<p>H.Merijn Brand &lt; hmbrand at cpan.org &gt; and Jens Rehsack &lt; rehsack at googlemail.com &gt;</p>
<p>The original author is Jochen Wiedmann.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010-2026 by H.Merijn Brand &amp; Jens Rehsack</p>
<p>All rights reserved.</p>
<p>You may freely distribute and/or modify this module under the terms of either the GNU General Public License (GPL) or the Artistic License, as specified in the Perl README file.</p>
