---
title: "DBD::File(3)"
name: "dbd-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-file/"
description: "DBD::File – Base class for writing file based DBI drivers"
---

<p>DBD::File – Base class for writing file based DBI drivers</p> <h2>SYNOPSIS</h2>
<p>This module is a base class for writing other DBDs. It is not intended to function as a DBD itself (though it is possible). If you want to access flat files, use DBD::AnyData, or DBD::CSV (both of which are subclasses of DBD::File).</p><h2>DESCRIPTION</h2>
<p>The DBD::File module is not a true DBI driver, but an abstract base class for deriving concrete DBI drivers from it. The implication is, that these drivers work with plain files, for example CSV files or INI files. The module is based on the SQL::Statement module, a simple SQL engine.</p>
<p>See DBI for details on DBI, SQL::Statement for details on SQL::Statement and DBD::CSV, DBD::DBM or DBD::AnyData for example drivers.</p> <h3>Metadata</h3>
<p>The following attributes are handled by DBI itself and not by DBD::File, thus they all work as expected:</p>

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
<p><i>The following DBI attributes are handled by DBD::File:</i></p>
<p>AutoCommit</p>
<p>Always on.</p>
<p>ChopBlanks</p>
<p>Works.</p>
<p>NUM_OF_FIELDS</p>
<p>Valid after &quot;$sth-&gt;execute&quot;.</p>
<p>NUM_OF_PARAMS</p>
<p>Valid after &quot;$sth-&gt;prepare&quot;.</p>
<p>NAME</p>
<p>Valid after &quot;$sth-&gt;execute&quot;; undef for Non-Select statements.</p>
<p>NULLABLE</p>
<p>Not really working, always returns an array ref of ones, except the affected table has been created in this session. Valid after &quot;$sth-&gt;execute&quot;; undef for non-select statements.</p>
<p><i>Unsupported DBI attributes and methods</i></p>
<dl> 
<dt>bind_param_inout</dt> 
 
<dt>CursorName</dt> 
 
<dt>LongReadLen</dt> 
 
<dt>LongTruncOk</dt> 

</dl>
<p><i>DBD::File specific attributes</i></p>
<p>In addition to the DBI attributes, you can use the following dbh attributes:</p>
<p>f_dir</p>
<p>This attribute is used for setting the directory where the files are opened and it defaults to the current directory (<i>.</i>). Usually you set it on the dbh but it may be overridden per table (see f_meta).</p>
<p>When the value for &quot;f_dir&quot; is a relative path, it is converted into the appropriate absolute path name (based on the current working directory) when the dbh attribute is set.</p>

<pre>  f_dir =&gt; &quot;/data/foo/csv&quot;,
</pre>
<p>If &quot;f_dir&quot; is set to a non-existing location, the connection will fail. See CVE-2014-10401 for reasoning. Because of this, folders to use cannot be created after the connection, but must exist before the connection is initiated.</p>
<p>See &quot;KNOWN BUGS AND LIMITATIONS&quot;.</p>
<p>f_dir_search</p>
<p>This optional attribute can be set to pass a list of folders to also find existing tables. It will <b>not</b> be used to create new files.</p>

<pre>  f_dir_search =&gt; [ &quot;/data/bar/csv&quot;, &quot;/dump/blargh/data&quot; ],
</pre>
<p>f_ext</p>
<p>This attribute is used for setting the file extension. The format is:</p>

<pre>  extension{/flag}
</pre>
<p>where the /flag is optional and the extension is case-insensitive. &quot;f_ext&quot; allows you to specify an extension which:</p>

<pre>  f_ext =&gt; &quot;.csv/r&quot;,
</pre>
<ul> <li>makes DBD::File prefer <i>table.extension</i> over <i>table</i>.</li> <li>makes the table name the filename minus the extension.</li>
</ul>

<pre>    DBI:CSV:f_dir=data;f_ext=.csv
</pre>
<p>In the above example and when &quot;f_dir&quot; contains both <i>table.csv</i> and <i>table</i>, DBD::File will open <i>table.csv</i> and the table will be named &quot;table&quot;. If <i>table.csv</i> does not exist but <i>table</i> does that file is opened and the table is also called &quot;table&quot;.</p>
<p>If &quot;f_ext&quot; is not specified and <i>table.csv</i> exists it will be opened and the table will be called &quot;table.csv&quot; which is probably not what you want.</p>
<p>NOTE: even though extensions are case-insensitive, table names are not.</p>

<pre>    DBI:CSV:f_dir=data;f_ext=.csv/r
</pre>
<p>The &quot;r&quot; flag means the file extension is required and any filename that does not match the extension is ignored.</p>
<p>Usually you set it on the dbh but it may be overridden per table (see f_meta).</p>
<p>f_schema</p>
<p>This will set the schema name and defaults to the owner of the directory in which the table file resides. You can set &quot;f_schema&quot; to &quot;undef&quot;.</p>

<pre>    my $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;, &quot;&quot;, &quot;&quot;, {
        f_schema =&gt; undef,
        f_dir    =&gt; &quot;data&quot;,
        f_ext    =&gt; &quot;.csv/r&quot;,
        }) or die $DBI::errstr;
</pre>
<p>By setting the schema you affect the results from the tables call:</p>

<pre>    my @tables = $dbh-&gt;tables ();
    # no f_schema
    &quot;merijn&quot;.foo
    &quot;merijn&quot;.bar
    # f_schema =&gt; &quot;dbi&quot;
    &quot;dbi&quot;.foo
    &quot;dbi&quot;.bar
    # f_schema =&gt; undef
    foo
    bar
</pre>
<p>Defining &quot;f_schema&quot; to the empty string is equal to setting it to &quot;undef&quot; so the DSN can be &quot;dbi:CSV:f_schema=;f_dir=.&quot;.</p>
<p>f_lock</p>
<p>The &quot;f_lock&quot; attribute is used to set the locking mode on the opened table files. Note that not all platforms support locking. By default, tables are opened with a shared lock for reading, and with an exclusive lock for writing. The supported modes are:</p>

<pre>  0: No locking at all.
  1: Shared locks will be used.
  2: Exclusive locks will be used.
</pre>
<p>But see KNOWN BUGS below.</p>
<p>f_lockfile</p>
<p>If you wish to use a lockfile extension other than &quot;.lck&quot;, simply specify the &quot;f_lockfile&quot; attribute:</p>

<pre>  $dbh = DBI-&gt;connect (&quot;dbi:DBM:f_lockfile=.foo&quot;);
  $dbh-&gt;{f_lockfile} = &quot;.foo&quot;;
  $dbh-&gt;{dbm_tables}{qux}{f_lockfile} = &quot;.foo&quot;;
</pre>
<p>If you wish to disable locking, set the &quot;f_lockfile&quot; to 0.</p>

<pre>  $dbh = DBI-&gt;connect (&quot;dbi:DBM:f_lockfile=0&quot;);
  $dbh-&gt;{f_lockfile} = 0;
  $dbh-&gt;{dbm_tables}{qux}{f_lockfile} = 0;
</pre>
<p>f_encoding</p>
<p>With this attribute, you can set the encoding in which the file is opened. This is implemented using &quot;binmode $fh, &quot;:encoding(&lt;f_encoding&gt;)&quot;&quot;.</p>
<p>f_meta</p>
<p>Private data area aliasing &quot;sql_meta&quot; in DBI::DBD::SqlEngine which contains information about the tables this module handles. Table meta data might not be available until the table has been accessed for the first time e.g., by issuing a select on it however it is possible to pre-initialize attributes for each table you use.</p>
<p>DBD::File recognizes the (public) attributes &quot;f_ext&quot;, &quot;f_dir&quot;, &quot;f_file&quot;, &quot;f_encoding&quot;, &quot;f_lock&quot;, &quot;f_lockfile&quot;, &quot;f_schema&quot;, in addition to the attributes &quot;sql_meta&quot; in DBI::DBD::SqlEngine already supports. Be very careful when modifying attributes you do not know, the consequence might be a destroyed or corrupted table.</p>
<p>&quot;f_file&quot; is an attribute applicable to table meta data only and you will not find a corresponding attribute in the dbh. Whilst it may be reasonable to have several tables with the same column names, it is not for the same file name. If you need access to the same file using different table names, use &quot;SQL::Statement&quot; as the SQL engine and the &quot;AS&quot; keyword:</p>

<pre>    SELECT * FROM tbl AS t1, tbl AS t2 WHERE t1.id = t2.id
</pre>
<p>&quot;f_file&quot; can be an absolute path name or a relative path name but if it is relative, it is interpreted as being relative to the &quot;f_dir&quot; attribute of the table meta data. When &quot;f_file&quot; is set DBD::File will use &quot;f_file&quot; as specified and will not attempt to work out an alternative for &quot;f_file&quot; using the &quot;table name&quot; and &quot;f_ext&quot; attribute.</p>
<p>While &quot;f_meta&quot; is a private and readonly attribute (which means, you cannot modify it's values), derived drivers might provide restricted write access through another attribute. Well known accessors are &quot;csv_tables&quot; for DBD::CSV, &quot;ad_tables&quot; for DBD::AnyData and &quot;dbm_tables&quot; for DBD::DBM.</p>
<p><i>New opportunities for attributes from DBI::DBD::SqlEngine</i></p>
<p>sql_table_source</p>
<p>&quot;$dbh-&gt;{sql_table_source}&quot; can be set to <i>DBD::File::TableSource::FileSystem</i> (and is the default setting of DBD::File). This provides usual behaviour of previous DBD::File releases on</p>

<pre>  @ary = DBI-&gt;data_sources ($driver);
  @ary = DBI-&gt;data_sources ($driver, \%attr);
  @ary = $dbh-&gt;data_sources ();
  @ary = $dbh-&gt;data_sources (\%attr);
  @names = $dbh-&gt;tables ($catalog, $schema, $table, $type);
  $sth = $dbh-&gt;table_info ($catalog, $schema, $table, $type);
  $sth = $dbh-&gt;table_info ($catalog, $schema, $table, $type, \%attr);
  $dbh-&gt;func (&quot;list_tables&quot;);
</pre>
<p>sql_data_source</p>
<p>&quot;$dbh-&gt;{sql_data_source}&quot; can be set to either <i>DBD::File::DataSource::File</i>, which is default and provides the well known behavior of DBD::File releases prior to 0.41, or <i>DBD::File::DataSource::Stream</i>, which reuses already opened file-handle for operations.</p>
<p><i>Internally private attributes to deal with SQL backends</i></p>
<p>Do not modify any of these private attributes unless you understand the implications of doing so. The behavior of DBD::File and derived DBDs might be unpredictable when one or more of those attributes are modified.</p>
<p>sql_nano_version</p>
<p>Contains the version of loaded DBI::SQL::Nano.</p>
<p>sql_statement_version</p>
<p>Contains the version of loaded SQL::Statement.</p>
<p>sql_handler</p>
<p>Contains either the text 'SQL::Statement' or 'DBI::SQL::Nano'.</p>
<p>sql_ram_tables</p>
<p>Contains optionally temporary tables.</p>
<p>sql_flags</p>
<p>Contains optional flags to instantiate the SQL::Parser parsing engine when SQL::Statement is used as SQL engine. See SQL::Parser for valid flags.</p> <h3>Driver private methods</h3>
<p><i>Default DBI methods</i></p>
<p>data_sources</p>
<p>The &quot;data_sources&quot; method returns a list of subdirectories of the current directory in the form &quot;dbi:CSV:f_dir=$dirname&quot;.</p>
<p>If you want to read the subdirectories of another directory, use</p>

<pre>    my ($drh)  = DBI-&gt;install_driver (&quot;CSV&quot;);
    my (@list) = $drh-&gt;data_sources (f_dir =&gt; &quot;/usr/local/csv_data&quot;);
</pre>
<p><i>Additional methods</i></p>
<p>The following methods are only available via their documented name when DBD::File is used directly. Because this is only reasonable for testing purposes, the real names must be used instead. Those names can be computed by replacing the &quot;f_&quot; in the method name with the driver prefix.</p>
<p>f_versions</p>
<p>Signature:</p>

<pre>  sub f_versions (;$) {
    my ($table_name) = @_;
    $table_name ||= &quot;.&quot;;
    ...
    }
</pre>
<p>Returns the versions of the driver, including the DBI version, the Perl version, DBI::PurePerl version (if DBI::PurePerl is active) and the version of the SQL engine in use.</p>

<pre>    my $dbh = DBI-&gt;connect (&quot;dbi:File:&quot;);
    my $f_versions = $dbh-&gt;func (&quot;f_versions&quot;);
    print &quot;$f_versions\n&quot;;
    __END__
    # DBD::File              0.41 using IO::File (1.16)
    #   DBI::DBD::SqlEngine  0.05 using SQL::Statement 1.406
    # DBI                    1.623
    # OS                     darwin (12.2.1)
    # Perl                   5.017006 (darwin-thread-multi-ld-2level)
</pre>
<p>Called in list context, f_versions will return an array containing each line as single entry.</p>
<p>Some drivers might use the optional (table name) argument and modify version information related to the table (e.g. DBD::DBM provides storage backend information for the requested table, when it has a table name).</p> <h2>KNOWN BUGS AND LIMITATIONS</h2>
<ul> <li>This module uses flock () internally but flock is not available on all platforms. On MacOS and Windows 95 there is no locking at all (perhaps not so important on MacOS and Windows 95, as there is only a single user).</li> <li>The module stores details about the handled tables in a private area of the driver handle ($drh). This data area is not shared between different driver instances, so several &quot;DBI-&gt;connect ()&quot; calls will cause different table instances and private data areas. <p>This data area is filled for the first time when a table is accessed, either via an SQL statement or via &quot;table_info&quot; and is not destroyed until the table is dropped or the driver handle is released. Manual destruction is possible via f_clear_meta.</p> <p>The following attributes are preserved in the data area and will evaluated instead of driver globals:</p> </li>
</ul> <dl> 
<dt>f_ext</dt> 
 
<dt>f_dir</dt> 
 
<dt>f_dir_search</dt> 
 
<dt>f_lock</dt> 
 
<dt>f_lockfile</dt> 
 
<dt>f_encoding</dt> 
 
<dt>f_schema</dt> 
 
<dt>col_names</dt> 
 
<dt>sql_identifier_case</dt> 

</dl> <p>The following attributes are preserved in the data area only and cannot be set globally.</p>
<dl> 
<dt>f_file</dt> 

</dl> <p>The following attributes are preserved in the data area only and are computed when initializing the data area:</p>
<dl> 
<dt>f_fqfn</dt> 
 
<dt>f_fqbn</dt> 
 
<dt>f_fqln</dt> 
 
<dt>table_name</dt> 

</dl> <p>For DBD::CSV tables this means, once opened &quot;foo.csv&quot; as table named &quot;foo&quot;, another table named &quot;foo&quot; accessing the file &quot;foo.txt&quot; cannot be opened. Accessing &quot;foo&quot; will always access the file &quot;foo.csv&quot; in memorized &quot;f_dir&quot;, locking &quot;f_lockfile&quot; via memorized &quot;f_lock&quot;.</p>
<p>You can use f_clear_meta or the &quot;f_file&quot; attribute for a specific table to work around this.</p> <dl> 
<dt>•</dt> 
<dd>When used with SQL::Statement and temporary tables e.g.,  <pre>  CREATE TEMP TABLE ...
    </pre> <p>the table data processing bypasses DBD::File::Table. No file system calls will be made and there are no clashes with existing (file based) tables with the same name. Temporary tables are chosen over file tables, but they will not covered by &quot;table_info&quot;.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>This module is currently maintained by</p>
<p>H.Merijn Brand &lt; hmbrand at cpan.org &gt; and Jens Rehsack &lt; rehsack at googlemail.com &gt;</p>
<p>The original author is Jochen Wiedmann.</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2009-2026 by H.Merijn Brand &amp; Jens Rehsack
 Copyright (C) 2004-2009 by Jeff Zucker
 Copyright (C) 1998-2004 by Jochen Wiedmann
</pre>
<p>All rights reserved.</p>
<p>You may freely distribute and/or modify this module under the terms of either the GNU General Public License (GPL) or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>DBI, DBD::DBM, DBD::CSV, Text::CSV, Text::CSV_XS, SQL::Statement, and DBI::SQL::Nano</p>
