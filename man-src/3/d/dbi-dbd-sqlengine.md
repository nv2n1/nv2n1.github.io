---
title: "DBI::DBD::SqlEngine(3)"
name: "dbi-dbd-sqlengine"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-dbd-sqlengine/"
description: "DBI::DBD::SqlEngine – Base class for DBI drivers without their own SQL engine"
---

<p>DBI::DBD::SqlEngine – Base class for DBI drivers without their own SQL engine</p> <h2>SYNOPSIS</h2>
<pre><code>    package DBD::myDriver;
    use base qw(DBI::DBD::SqlEngine);
    sub driver {
        ...
        my $drh = $proto-&gt;SUPER::driver ($attr);
        ...
        return $drh-&gt;{class};
        }
    package DBD::myDriver::dr;
    our @ISA = qw(DBI::DBD::SqlEngine::dr);
    sub data_sources { ... }
    ...
    package DBD::myDriver::db;
    our @ISA = qw(DBI::DBD::SqlEngine::db);
    sub init_valid_attributes { ... }
    sub init_default_attributes { ... }
    sub set_versions { ... }
    sub validate_STORE_attr { my ($dbh, $attrib, $value) = @_; ... }
    sub validate_FETCH_attr { my ($dbh, $attrib) = @_; ... }
    sub get_myd_versions { ... }
    sub get_avail_tables { ... }
    package DBD::myDriver::st;
    our @ISA = qw(DBI::DBD::SqlEngine::st);
    sub FETCH { ... }
    sub STORE { ... }
    package DBD::myDriver::Statement;
    our @ISA = qw(DBI::DBD::SqlEngine::Statement);
    sub open_table { ... }
    package DBD::myDriver::Table;
    our @ISA = qw(DBI::DBD::SqlEngine::Table);
    sub new { ... }</code></pre><h2>DESCRIPTION</h2>
<p>DBI::DBD::SqlEngine abstracts the usage of SQL engines from the DBD. DBD authors can concentrate on the data retrieval they want to provide.</p>
<p>It is strongly recommended that you read DBD::File::Developers and DBD::File::Roadmap, because many of the DBD::File API is provided by DBI::DBD::SqlEngine.</p>
<p>Currently the API of DBI::DBD::SqlEngine is experimental and will likely change in the near future to provide the table meta data basics like DBD::File.</p>
<p>DBI::DBD::SqlEngine expects that any driver in inheritance chain has a DBI prefix.</p> <h3>Metadata</h3>
<p>The following attributes are handled by DBI itself and not by DBI::DBD::SqlEngine, thus they all work as expected:</p>

<pre>    Active
    ActiveKids
    CachedKids
    CompatMode             (Not used)
    InactiveDestroy
    AutoInactiveDestroy
    Kids
    PrintError
    RaiseError
    Warn                   (Not used)
</pre>
<p><i>The following DBI attributes are handled by DBI::DBD::SqlEngine:</i></p>
<p>AutoCommit</p>
<p>Always on.</p>
<p>ChopBlanks</p>
<p>Works.</p>
<p>NUM_OF_FIELDS</p>
<p>Valid after &quot;$sth-&gt;execute&quot;.</p>
<p>NUM_OF_PARAMS</p>
<p>Valid after &quot;$sth-&gt;prepare&quot;.</p>
<p>NAME</p>
<p>Valid after &quot;$sth-&gt;execute&quot;; probably undef for Non-Select statements.</p>
<p>NULLABLE</p>
<p>Not really working, always returns an array ref of ones, as DBD::CSV does not verify input data. Valid after &quot;$sth-&gt;execute&quot;; undef for non-select statements.</p>
<p><i>The following DBI attributes and methods are not supported:</i></p>
<dl> 
<dt>bind_param_inout</dt> 
 
<dt>CursorName</dt> 
 
<dt>LongReadLen</dt> 
 
<dt>LongTruncOk</dt> 

</dl>
<p><i>DBI::DBD::SqlEngine specific attributes</i></p>
<p>In addition to the DBI attributes, you can use the following dbh attributes:</p>
<p>sql_engine_version</p>
<p>Contains the module version of this driver (<b>readonly</b>)</p>
<p>sql_nano_version</p>
<p>Contains the module version of DBI::SQL::Nano (<b>readonly</b>)</p>
<p>sql_statement_version</p>
<p>Contains the module version of SQL::Statement, if available (<b>readonly</b>)</p>
<p>sql_handler</p>
<p>Contains the SQL Statement engine, either DBI::SQL::Nano or SQL::Statement (<b>readonly</b>).</p>
<p>sql_parser_object</p>
<p>Contains an instantiated instance of SQL::Parser (<b>readonly</b>). This is filled when used first time (only when used with SQL::Statement).</p>
<p>sql_sponge_driver</p>
<p>Contains an internally used DBD::Sponge handle (<b>readonly</b>).</p>
<p>sql_valid_attrs</p>
<p>Contains the list of valid attributes for each DBI::DBD::SqlEngine based driver (<b>readonly</b>).</p>
<p>sql_readonly_attrs</p>
<p>Contains the list of those attributes which are readonly (<b>readonly</b>).</p>
<p>sql_identifier_case</p>
<p>Contains how DBI::DBD::SqlEngine deals with non-quoted SQL identifiers:</p>

<pre>  * SQL_IC_UPPER (1) means all identifiers are internally converted
    into upper-cased pendants
  * SQL_IC_LOWER (2) means all identifiers are internally converted
    into lower-cased pendants
  * SQL_IC_MIXED (4) means all identifiers are taken as they are
</pre>
<p>These conversions happen if (and only if) no existing identifier matches. Once existing identifier is used as known.</p>
<p>The SQL statement execution classes doesn't have to care, so don't expect &quot;sql_identifier_case&quot; affects column names in statements like</p>

<pre>  SELECT * FROM foo
</pre>
<p>sql_quoted_identifier_case</p>
<p>Contains how DBI::DBD::SqlEngine deals with quoted SQL identifiers (<b>readonly</b>). It's fixated to SQL_IC_SENSITIVE (3), which is interpreted as SQL_IC_MIXED.</p>
<p>sql_flags</p>
<p>Contains additional flags to instantiate an SQL::Parser. Because an SQL::Parser is instantiated only once, it's recommended to set this flag before any statement is executed.</p>
<p>sql_dialect</p>
<p>Controls the dialect understood by SQL::Parser. Possible values (delivery state of SQL::Statement):</p>

<pre>  * ANSI
  * CSV
  * AnyData
</pre>
<p>Defaults to &quot;CSV&quot;. Because an SQL::Parser is instantiated only once and SQL::Parser doesn't allow one to modify the dialect once instantiated, it's strongly recommended to set this flag before any statement is executed (best place is connect attribute hash).</p>
<p>sql_engine_in_gofer</p>
<p>This value has a true value in case of this driver is operated via DBD::Gofer. The impact of being operated via Gofer is a read-only driver (not read-only databases!), so you cannot modify any attributes later - neither any table settings. <b>But</b> you won't get an error in cases you modify table attributes, so please carefully watch &quot;sql_engine_in_gofer&quot;.</p>
<p>sql_meta</p>
<p>Private data area which contains information about the tables this module handles. Table meta data might not be available until the table has been accessed for the first time e.g., by issuing a select on it however it is possible to pre-initialize attributes for each table you use.</p>
<p>DBI::DBD::SqlEngine recognizes the (public) attributes &quot;col_names&quot;, &quot;table_name&quot;, &quot;readonly&quot;, &quot;sql_data_source&quot; and &quot;sql_identifier_case&quot;. Be very careful when modifying attributes you do not know, the consequence might be a destroyed or corrupted table.</p>
<p>While &quot;sql_meta&quot; is a private and readonly attribute (which means, you cannot modify it's values), derived drivers might provide restricted write access through another attribute. Well known accessors are &quot;csv_tables&quot; for DBD::CSV, &quot;ad_tables&quot; for DBD::AnyData and &quot;dbm_tables&quot; for DBD::DBM.</p>
<p>sql_table_source</p>
<p>Controls the class which will be used for fetching available tables.</p>
<p>See &quot;DBI::DBD::SqlEngine::TableSource&quot; for details.</p>
<p>sql_data_source</p>
<p>Contains the class name to be used for opening tables.</p>
<p>See &quot;DBI::DBD::SqlEngine::DataSource&quot; for details.</p> <h3>Driver private methods</h3>
<p><i>Default DBI methods</i></p>
<p>data_sources</p>
<p>The &quot;data_sources&quot; method returns a list of subdirectories of the current directory in the form &quot;dbi:CSV:f_dir=$dirname&quot;.</p>
<p>If you want to read the subdirectories of another directory, use</p>

<pre>    my ($drh)  = DBI-&gt;install_driver (&quot;CSV&quot;);
    my (@list) = $drh-&gt;data_sources (f_dir =&gt; &quot;/usr/local/csv_data&quot;);
</pre>
<p>list_tables</p>
<p>This method returns a list of file names inside $dbh-&gt;{f_dir}. Example:</p>

<pre>    my ($dbh)  = DBI-&gt;connect (&quot;dbi:CSV:f_dir=/usr/local/csv_data&quot;);
    my (@list) = $dbh-&gt;func (&quot;list_tables&quot;);
</pre>
<p>Note that the list includes all files contained in the directory, even those that have non-valid table names, from the view of SQL.</p>
<p><i>Additional methods</i></p>
<p>The following methods are only available via their documented name when DBI::DBD::SQlEngine is used directly. Because this is only reasonable for testing purposes, the real names must be used instead. Those names can be computed by replacing the &quot;sql_&quot; in the method name with the driver prefix.</p>
<p>sql_versions</p>
<p>Signature:</p>

<pre>  sub sql_versions (;$) {
    my ($table_name) = @_;
    $table_name ||= &quot;.&quot;;
    ...
    }
</pre>
<p>Returns the versions of the driver, including the DBI version, the Perl version, DBI::PurePerl version (if DBI::PurePerl is active) and the version of the SQL engine in use.</p>

<pre>    my $dbh = DBI-&gt;connect (&quot;dbi:File:&quot;);
    my $sql_versions = $dbh-&gt;func( &quot;sql_versions&quot; );
    print &quot;$sql_versions\n&quot;;
    __END__
    # DBI::DBD::SqlEngine  0.05 using SQL::Statement 1.402
    # DBI                  1.623
    # OS                   netbsd (6.99.12)
    # Perl                 5.016002 (x86_64-netbsd-thread-multi)
</pre>
<p>Called in list context, sql_versions will return an array containing each line as single entry.</p>
<p>Some drivers might use the optional (table name) argument and modify version information related to the table (e.g. DBD::DBM provides storage backend information for the requested table, when it has a table name).</p>
<p>sql_get_meta</p>
<p>Signature:</p>

<pre>    sub sql_get_meta ($$) {
        my ($table_name, $attrib) = @_;
        ...
        }
</pre>
<p>Returns the value of a meta attribute set for a specific table, if any. See sql_meta for the possible attributes.</p>
<p>A table name of &quot;.&quot; (single dot) is interpreted as the default table. This will retrieve the appropriate attribute globally from the dbh. This has the same restrictions as &quot;$dbh-&gt;{$attrib}&quot;.</p>
<p>sql_set_meta</p>
<p>Signature:</p>

<pre>    sub sql_set_meta ($$$) {
        my ($table_name, $attrib, $value) = @_;
        ...
        }
</pre>
<p>Sets the value of a meta attribute set for a specific table. See sql_meta for the possible attributes.</p>
<p>A table name of &quot;.&quot; (single dot) is interpreted as the default table which will set the specified attribute globally for the dbh. This has the same restrictions as &quot;$dbh-&gt;{$attrib} = $value&quot;.</p>
<p>sql_clear_meta</p>
<p>Signature:</p>

<pre>    sub sql_clear_meta ($) {
        my ($table_name) = @_;
        ...
        }
</pre>
<p>Clears the table specific meta information in the private storage of the dbh.</p> <h3>Extensibility</h3>
<p><i>DBI::DBD::SqlEngine::TableSource</i></p>
<p>Provides data sources and table information on database driver and database handle level.</p>

<pre>  package DBI::DBD::SqlEngine::TableSource;
  sub data_sources ($;$) {
    my ($class, $drh, $attrs) = @_;
    ...
    }
  sub avail_tables {
    my ( $class, $drh ) = @_;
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
  $sth = $dbh-&gt;table_info ($catalog, $schema, $table, $type);
  $sth = $dbh-&gt;table_info ($catalog, $schema, $table, $type, \%attr);
  $dbh-&gt;func (&quot;list_tables&quot;);
</pre>
<p>Every time where an &quot;\%attr&quot; argument can be specified, this &quot;\%attr&quot; object's &quot;sql_table_source&quot; attribute is preferred over the $dbh attribute or the driver default, e.g.</p>

<pre>  @ary = DBI-&gt;data_sources (&quot;dbi:CSV:&quot;, {
    f_dir =&gt; &quot;/your/csv/tables&quot;,
    # note: this class doesn't comes with DBI
    sql_table_source =&gt; &quot;DBD::File::Archive::Tar::TableSource&quot;,
    # scan tarballs instead of directories
    });
</pre>
<p>When you're going to implement such a DBD::File::Archive::Tar::TableSource class, remember to add correct attributes (including &quot;sql_table_source&quot; and &quot;sql_data_source&quot;) to the returned DSN's.</p>
<p><i>DBI::DBD::SqlEngine::DataSource</i></p>
<p>Provides base functionality for dealing with tables. It is primarily designed for allowing transparent access to files on disk or already opened (file-)streams (e.g. for DBD::CSV).</p>
<p>Derived classes shall be restricted to similar functionality, too (e.g. opening streams from an archive, transparently compress/uncompress log files before parsing them,</p>

<pre>  package DBI::DBD::SqlEngine::DataSource;
  sub complete_table_name ($$;$) {
    my ($self, $meta, $table, $respect_case) = @_;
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
    my ($self, $meta, $attrs, $flags) = @_;
    ...
    }
</pre>
<p>After the method &quot;open_data&quot; has been run successfully, the table's meta information are in a state which allows the table's data accessor methods will be able to fetch/store row information. Implementation details heavily depends on the table implementation, whereby the most famous is surely DBD::File::Table.</p> <h2>SQL ENGINES</h2>
<p>DBI::DBD::SqlEngine currently supports two SQL engines: SQL::Statement and DBI::SQL::Nano::Statement_. DBI::SQL::Nano supports a <i>very</i> limited subset of SQL statements, but it might be faster for some very simple tasks. SQL::Statement in contrast supports a much larger subset of ANSI SQL.</p>
<p>To use SQL::Statement, you need at least version 1.401 of SQL::Statement and the environment variable &quot;DBI_SQL_NANO&quot; must not be set to a true value.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc DBI::DBD::SqlEngine
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=DBI&gt; &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=SQL-Statement&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/DBI&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/DBI/&gt;</p> </li>
</ul> <h3>Where can I go for more help?</h3>
<p>For questions about installation or usage, please ask on the dbi-dev@perl.org mailing list.</p>
<p>If you have a bug report, patch or suggestion, please open a new report ticket on CPAN, if there is not already one for the issue you want to report. Of course, you can mail any of the module maintainers, but it is less likely to be missed if it is reported on RT.</p>
<p>Report tickets should contain a detailed description of the bug or enhancement request you want to report and at least an easy way to verify/reproduce the issue and any supplied fix. Patches are always welcome, too.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Tim Bunce, Martin Evans and H.Merijn Brand for their continued support while developing DBD::File, DBD::DBM and DBD::AnyData. Their support, hints and feedback helped to design and implement this module.</p> <h2>AUTHOR</h2>
<p>This module is currently maintained by</p>
<p>H.Merijn Brand &lt; hmbrand at cpan.org &gt; and Jens Rehsack &lt; rehsack at googlemail.com &gt;</p>
<p>The original authors are Jochen Wiedmann and Jeff Zucker.</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2009-2026 by H.Merijn Brand &amp; Jens Rehsack
 Copyright (C) 2004-2009 by Jeff Zucker
 Copyright (C) 1998-2004 by Jochen Wiedmann
</pre>
<p>All rights reserved.</p>
<p>You may freely distribute and/or modify this module under the terms of either the GNU General Public License (GPL) or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>DBI, DBD::File, DBD::AnyData and DBD::Sys.</p>
