---
title: "DBD::CSV(3)"
name: "dbd-csv"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-csv/"
description: "DBD::CSV – DBI driver for CSV files"
---

<p>DBD::CSV – DBI driver for CSV files</p> <h2>SYNOPSIS</h2>
<pre><code>    use DBI;
    # See "Creating database handle" below
    $dbh = DBI-&gt;connect ("dbi:CSV:", undef, undef, {
        f_ext      =&gt; ".csv/r",
        RaiseError =&gt; 1,
        }) or die "Cannot connect: $DBI::errstr";
    # Simple statements
    $dbh-&gt;do ("CREATE TABLE foo (id INTEGER, name CHAR (10))");
    # Selecting
    my $sth = $dbh-&gt;prepare ("select * from foo");
    $sth-&gt;execute;
    $sth-&gt;bind_columns (\my ($id, $name));
    while ($sth-&gt;fetch) {
        print "id: $id, name: $name\n";
        }
    # Updates
    my $sth = $dbh-&gt;prepare ("UPDATE foo SET name = ? WHERE id = ?");
    $sth-&gt;execute ("DBI rocks!", 1);
    $sth-&gt;finish;
    $dbh-&gt;disconnect;</code></pre><h2>DESCRIPTION</h2>
<p>The DBD::CSV module is yet another driver for the DBI (Database independent interface for Perl). This one is based on the SQL &quot;engine&quot; SQL::Statement and the abstract DBI driver DBD::File and implements access to so-called CSV files (Comma Separated Values). Such files are often used for exporting MS Access and MS Excel data.</p>
<p>See DBI for details on DBI, SQL::Statement for details on SQL::Statement and DBD::File for details on the base class DBD::File.</p> <h3>Prerequisites</h3>
<p>The only system dependent feature that DBD::File uses, is the &quot;flock ()&quot; function. Thus the module should run (in theory) on any system with a working &quot;flock ()&quot;, in particular on all Unix machines and on Windows NT. Under Windows 95 and MacOS the use of &quot;flock ()&quot; is disabled, thus the module should still be usable.</p>
<p>Unlike other DBI drivers, you don't need an external SQL engine or a running server. All you need are the following Perl modules, available from any CPAN mirror, for example</p>

<pre>  http://search.cpan.org/
</pre>
<dl> 
<dt>DBI</dt> 
<dd>A recent version of the DBI (Database independent interface for Perl). See below why.</dd> 
<dt>DBD::File</dt> 
<dd>This is the base class for DBD::CSV, and it is part of the DBI distribution. As DBD::CSV requires a matching version of DBD::File which is (partly) developed by the same team that maintains DBD::CSV. See META.json or Makefile.PL for the minimum versions.</dd> 
<dt>SQL::Statement</dt> 
<dd>A simple SQL engine. This module defines all of the SQL syntax for DBD::CSV, new SQL support is added with each release so you should look for updates to SQL::Statement regularly. <p>It is possible to run &quot;DBD::CSV&quot; without this module if you define the environment variable $DBI_SQL_NANO to 1. This will reduce the SQL support a lot though. See DBI::SQL::Nano for more details. Note that the test suite does only test in this mode in the development environment.</p> </dd> 
<dt>Text::CSV_XS</dt> 
<dd>This module is used to read and write rows in a CSV file.</dd>
</dl> <h3>Installation</h3>
<p>Installing this module (and the prerequisites from above) is quite simple. The simplest way is to install the bundle:</p>

<pre>    $ cpan Bundle::DBD::CSV
</pre>
<p>Alternatively, you can name them all</p>

<pre>    $ cpan Text::CSV_XS DBI DBD::CSV
</pre>
<p>or even trust &quot;cpan&quot; to resolve all dependencies for you:</p>

<pre>    $ cpan DBD::CSV
</pre>
<p>If you cannot, for whatever reason, use cpan, fetch all modules from CPAN, and build with a sequence like:</p>

<pre>    gzip -d &lt; DBD-CSV-0.40.tgz | tar xf -
</pre>
<p>(this is for Unix users, Windows users would prefer WinZip or something similar) and then enter the following:</p>

<pre>    cd DBD-CSV-0.40
    perl Makefile.PL
    make test
</pre>
<p>If any tests fail, let us know. Otherwise go on with</p>

<pre>    make install UNINST=1
</pre>
<p>Note that you almost definitely need root or administrator permissions. If you don't have them, read the ExtUtils::MakeMaker man page for details on installing in your own directories. ExtUtils::MakeMaker.</p> <h3>Supported SQL Syntax</h3>
<p>All SQL processing for DBD::CSV is done by SQL::Statement. See SQL::Statement for more specific information about its feature set. Features include joins, aliases, built-in and user-defined functions, and more. See SQL::Statement::Syntax for a description of the SQL syntax supported in DBD::CSV.</p>
<p>Table- and column-names are case insensitive unless quoted. Column names will be sanitized unless &quot;raw_header&quot; is true.</p> <h2>Using DBD::CSV with DBI</h2>
<p>For most things, DBD-CSV operates the same as any DBI driver. See DBI for detailed usage.</p> <h3>Creating a database handle (connect)</h3>
<p>Creating a database handle usually implies connecting to a database server. Thus this command reads</p>

<pre>    use DBI;
    my $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;, &quot;&quot;, &quot;&quot;, {
        f_dir =&gt; &quot;/home/user/folder&quot;,
        });
</pre>
<p>The directory tells the driver where it should create or open tables (a.k.a. files). It defaults to the current directory, so the following are equivalent:</p>

<pre>    $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;);
    $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;, undef, undef, { f_dir =&gt; &quot;.&quot; });
    $dbh = DBI-&gt;connect (&quot;dbi:CSV:f_dir=.&quot;);
</pre>
<p>We were told, that VMS might - for whatever reason - require:</p>

<pre>    $dbh = DBI-&gt;connect (&quot;dbi:CSV:f_dir=&quot;);
</pre>
<p>The preferred way of passing the arguments is by driver attributes:</p>

<pre>    # specify most possible flags via driver flags
    $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;, undef, undef, {
        f_schema         =&gt; undef,
        f_dir            =&gt; &quot;data&quot;,
        f_dir_search     =&gt; [],
        f_ext            =&gt; &quot;.csv/r&quot;,
        f_lock           =&gt; 2,
        f_encoding       =&gt; &quot;utf8&quot;,
        csv_eol          =&gt; &quot;\r\n&quot;,
        csv_sep_char     =&gt; &quot;,&quot;,
        csv_quote_char   =&gt; '&quot;',
        csv_escape_char  =&gt; '&quot;',
        csv_class        =&gt; &quot;Text::CSV_XS&quot;,
        csv_null         =&gt; 1,
        csv_bom          =&gt; 0,
        csv_tables       =&gt; {
            syspwd =&gt; {
                sep_char    =&gt; &quot;:&quot;,
                quote_char  =&gt; undef,
                escape_char =&gt; undef,
                file        =&gt; &quot;/etc/passwd&quot;,
                col_names   =&gt; [qw( login password
                                    uid gid realname
                                    directory shell )],
                },
            },
        RaiseError       =&gt; 1,
        PrintError       =&gt; 1,
        FetchHashKeyName =&gt; &quot;NAME_lc&quot;,
        }) or die $DBI::errstr;
</pre>
<p>but you may set these attributes in the DSN as well, separated by semicolons. Pay attention to the semi-colon for &quot;csv_sep_char&quot; (as seen in many CSV exports from MS Excel) is being escaped in below example, as is would otherwise be seen as attribute separator:</p>

<pre>    $dbh = DBI-&gt;connect (
        &quot;dbi:CSV:f_dir=$ENV{HOME}/csvdb;f_ext=.csv;f_lock=2;&quot; .
        &quot;f_encoding=utf8;csv_eol=\n;csv_sep_char=\\;;&quot; .
        &quot;csv_quote_char=\&quot;;csv_escape_char=\\;csv_class=Text::CSV_XS;&quot; .
        &quot;csv_null=1&quot;) or die $DBI::errstr;
</pre>
<p>Using attributes in the DSN is easier to use when the DSN is derived from an outside source (environment variable, database entry, or configure file), whereas specifying entries in the attribute hash is easier to read and to maintain.</p>
<p>The default value for &quot;csv_binary&quot; is 1 (True).</p>
<p>The default value for &quot;csv_auto_diag&quot; is &lt;1&gt;. Note that this might cause trouble on perl versions older than 5.8.9, so up to and including perl version 5.8.8 it might be required to use &quot;;csv_auto_diag=0&quot; inside the &quot;DSN&quot; or &quot;csv_auto_diag =&quot; 0&gt; inside the attributes.</p> <h3>Creating and dropping tables</h3>
<p>You can create and drop tables with commands like the following:</p>

<pre>    $dbh-&gt;do (&quot;CREATE TABLE $table (id INTEGER, name CHAR (64))&quot;);
    $dbh-&gt;do (&quot;DROP TABLE $table&quot;);
</pre>
<p>Note that currently only the column names will be stored and no other data. Thus all other information including column type (INTEGER or CHAR (x), for example), column attributes (NOT NULL, PRIMARY KEY, ...) will silently be discarded. This may change in a later release.</p>
<p>A drop just removes the file without any warning.</p>
<p>See DBI for more details.</p>
<p>Table names cannot be arbitrary, due to restrictions of the SQL syntax. I recommend that table names are valid SQL identifiers: The first character is alphabetic, followed by an arbitrary number of alphanumeric characters. If you want to use other files, the file names must start with &quot;/&quot;, &quot;./&quot; or &quot;../&quot; and they must not contain white space.</p> <h3>Inserting, fetching and modifying data</h3>
<p>The following examples insert some data in a table and fetch it back: First, an example where the column data is concatenated in the SQL string:</p>

<pre>    $dbh-&gt;do (&quot;INSERT INTO $table VALUES (1, &quot;.
               $dbh-&gt;quote (&quot;foobar&quot;) . &quot;)&quot;);
</pre>
<p>Note the use of the quote method for escaping the word &quot;foobar&quot;. Any string must be escaped, even if it does not contain binary data.</p>
<p>Next, an example using parameters:</p>

<pre>    $dbh-&gt;do (&quot;INSERT INTO $table VALUES (?, ?)&quot;, undef, 2,
              &quot;It's a string!&quot;);
</pre>
<p>Note that you don't need to quote column data passed as parameters. This version is particularly well designed for loops. Whenever performance is an issue, I recommend using this method.</p>
<p>You might wonder about the &quot;undef&quot;. Don't wonder, just take it as it is. :-) It's an attribute argument that I have never used and will be passed to the prepare method as the second argument.</p>
<p>To retrieve data, you can use the following:</p>

<pre>    my $query = &quot;SELECT * FROM $table WHERE id &gt; 1 ORDER BY id&quot;;
    my $sth   = $dbh-&gt;prepare ($query);
    $sth-&gt;execute ();
    while (my $row = $sth-&gt;fetchrow_hashref) {
        print &quot;Found result row: id = &quot;, $row-&gt;{id},
              &quot;, name = &quot;, $row-&gt;{name};
        }
    $sth-&gt;finish ();
</pre>
<p>Again, column binding works: The same example again.</p>

<pre>    my $sth = $dbh-&gt;prepare (qq;
        SELECT * FROM $table WHERE id &gt; 1 ORDER BY id;
        ;);
    $sth-&gt;execute;
    my ($id, $name);
    $sth-&gt;bind_columns (undef, \$id, \$name);
    while ($sth-&gt;fetch) {
        print &quot;Found result row: id = $id, name = $name\n&quot;;
        }
    $sth-&gt;finish;
</pre>
<p>Of course you can even use input parameters. Here's the same example for the third time:</p>

<pre>    my $sth = $dbh-&gt;prepare (&quot;SELECT * FROM $table WHERE id = ?&quot;);
    $sth-&gt;bind_columns (undef, \$id, \$name);
    for (my $i = 1; $i &lt;= 2; $i++) {
        $sth-&gt;execute ($id);
        if ($sth-&gt;fetch) {
            print &quot;Found result row: id = $id, name = $name\n&quot;;
            }
        $sth-&gt;finish;
        }
</pre>
<p>See DBI for details on these methods. See SQL::Statement for details on the WHERE clause.</p>
<p>Data rows are modified with the UPDATE statement:</p>

<pre>    $dbh-&gt;do (&quot;UPDATE $table SET id = 3 WHERE id = 1&quot;);
</pre>
<p>Likewise you use the DELETE statement for removing rows:</p>

<pre>    $dbh-&gt;do (&quot;DELETE FROM $table WHERE id &gt; 1&quot;);
</pre> <h3>Error handling</h3>
<p>In the above examples we have never cared about return codes. Of course, this is not recommended. Instead we should have written (for example):</p>

<pre>    my $sth = $dbh-&gt;prepare (&quot;SELECT * FROM $table WHERE id = ?&quot;) or
        die &quot;prepare: &quot; . $dbh-&gt;errstr ();
    $sth-&gt;bind_columns (undef, \$id, \$name) or
        die &quot;bind_columns: &quot; . $dbh-&gt;errstr ();
    for (my $i = 1; $i &lt;= 2; $i++) {
        $sth-&gt;execute ($id) or
            die &quot;execute: &quot; . $dbh-&gt;errstr ();
        $sth-&gt;fetch and
            print &quot;Found result row: id = $id, name = $name\n&quot;;
        }
    $sth-&gt;finish ($id) or die &quot;finish: &quot; . $dbh-&gt;errstr ();
</pre>
<p>Obviously this is tedious. Fortunately we have DBI's <i>RaiseError</i> attribute:</p>

<pre>    $dbh-&gt;{RaiseError} = 1;
    $@ = &quot;&quot;;
    eval {
        my $sth = $dbh-&gt;prepare (&quot;SELECT * FROM $table WHERE id = ?&quot;);
        $sth-&gt;bind_columns (undef, \$id, \$name);
        for (my $i = 1; $i &lt;= 2; $i++) {
            $sth-&gt;execute ($id);
            $sth-&gt;fetch and
                print &quot;Found result row: id = $id, name = $name\n&quot;;
            }
        $sth-&gt;finish ($id);
        };
    $@ and die &quot;SQL database error: $@&quot;;
</pre>
<p>This is not only shorter, it even works when using DBI methods within subroutines.</p> <h2>DBI database handle attributes</h2> <h3>Metadata</h3>
<p>The following attributes are handled by DBI itself and not by DBD::File, thus they all work as expected:</p>

<pre>    Active
    ActiveKids
    CachedKids
    CompatMode             (Not used)
    InactiveDestroy
    Kids
    PrintError
    RaiseError
    Warn                   (Not used)
</pre>
<p>The following DBI attributes are handled by DBD::File:</p>
<dl> 
<dt>AutoCommit</dt> 
<dd>Always on</dd> 
<dt>ChopBlanks</dt> 
<dd>Works</dd> 
<dt>NUM_OF_FIELDS</dt> 
<dd>Valid after &quot;$sth-&gt;execute&quot;</dd> 
<dt>NUM_OF_PARAMS</dt> 
<dd>Valid after &quot;$sth-&gt;prepare&quot;</dd> 
<dt>NAME</dt> 
 
<dt>NAME_lc</dt> 
 
<dt>NAME_uc</dt> 
<dd>Valid after &quot;$sth-&gt;execute&quot;; undef for Non-Select statements.</dd> 
<dt>NULLABLE</dt> 
<dd>Not really working. Always returns an array ref of one's, as DBD::CSV does not verify input data. Valid after &quot;$sth-&gt;execute&quot;; undef for non-Select statements.</dd>
</dl>
<p>These attributes and methods are not supported:</p>

<pre>    bind_param_inout
    CursorName
    LongReadLen
    LongTruncOk
</pre> <h2>DBD-CSV specific database handle attributes</h2>
<p>In addition to the DBI attributes, you can use the following dbh attributes:</p> <h3>DBD::File attributes</h3>
<dl> 
<dt>f_dir</dt> 
<dd>This attribute is used for setting the directory where CSV files are opened. Usually you set it in the dbh and it defaults to the current directory (&quot;.&quot;). However, it may be overridden in statement handles.</dd> 
<dt>f_dir_search</dt> 
<dd>This attribute optionally defines a list of extra directories to search when opening existing tables. It should be an anonymous list or an array reference listing all folders where tables could be found.  <pre>    my $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;, &quot;&quot;, &quot;&quot;, {
        f_dir        =&gt; &quot;data&quot;,
        f_dir_search =&gt; [ &quot;ref/data&quot;, &quot;ref/old&quot; ],
        f_ext        =&gt; &quot;.csv/r&quot;,
        }) or die $DBI::errstr;
    </pre> </dd> 
<dt>f_ext</dt> 
<dd>This attribute is used for setting the file extension.</dd> 
<dt>f_schema</dt> 
<dd>This attribute allows you to set the database schema name. The default is to use the owner of &quot;f_dir&quot;. &quot;undef&quot; is allowed, but not in the DSN part.  <pre>    my $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;, &quot;&quot;, &quot;&quot;, {
        f_schema =&gt; undef,
        f_dir    =&gt; &quot;data&quot;,
        f_ext    =&gt; &quot;.csv/r&quot;,
        }) or die $DBI::errstr;
    </pre> </dd> 
<dt>f_encoding</dt> 
<dd>This attribute allows you to set the encoding of the data. With CSV, it is not possible to set (and remember) the encoding on a column basis, but DBD::File now allows the encoding to be set on the underlying file. If this attribute is not set, or undef is passed, the file will be seen as binary.</dd> 
<dt>f_lock</dt> 
<dd>With this attribute you can specify a locking mode to be used (if locking is supported at all) for opening tables. By default, tables are opened with a shared lock for reading, and with an exclusive lock for writing. The supported modes are:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Force no locking at all.</dd> 
<dt>1</dt> 
<dd>Only shared locks will be used.</dd> 
<dt>2</dt> 
<dd>Only exclusive locks will be used.</dd>
</dl> 
<p>But see &quot;KNOWN BUGS&quot; in DBD::File.</p> <h3>DBD::CSV specific attributes</h3>
<dl> 
<dt>csv_class</dt> 
<dd>The attribute <i>csv_class</i> controls the CSV parsing engine. This defaults to &quot;Text::CSV_XS&quot;, but &quot;Text::CSV&quot; can be used in some cases, too. Please be aware that &quot;Text::CSV&quot; does not care about any edge case as &quot;Text::CSV_XS&quot; does and that &quot;Text::CSV&quot; is probably about 100 times slower than &quot;Text::CSV_XS&quot;. <p>In order to use the specified class other than &quot;Text::CSV_XS&quot;, it needs to be loaded before use. &quot;DBD::CSV&quot; does not &quot;require&quot;/&quot;use&quot; the specified class itself.</p> </dd>
</dl> <h3>Text::CSV_XS specific attributes</h3>
<dl> 
<dt>csv_eol</dt> 
 
<dt>csv_sep_char</dt> 
 
<dt>csv_quote_char</dt> 
 
<dt>csv_escape_char</dt> 
 
<dt>csv_csv</dt> 
<dd>The attributes <i>csv_eol</i>, <i>csv_sep_char</i>, <i>csv_quote_char</i> and <i>csv_escape_char</i> are corresponding to the respective attributes of the <i>csv_class</i> (usually Text::CSV_CS) object. You may want to set these attributes if you have unusual CSV files like <i>/etc/passwd</i> or MS Excel generated CSV files with a semicolon as separator. Defaults are &quot;\015\012&quot;&quot;, &quot;,&quot;, &quot;&quot;&quot; and &quot;&quot;&quot;, respectively. <p>The <i>csv_eol</i> attribute defines the end-of-line pattern, which is better known as a record separator pattern since it separates records. The default is windows-style end-of-lines &quot;\015\012&quot; for output (writing) and unset for input (reading), so if on unix you may want to set this to newline (&quot;\n&quot;) like this:</p>  <pre>  $dbh-&gt;{csv_eol} = &quot;\n&quot;;
    </pre> <p>It is also possible to use multi-character patterns as record separators. For example this file uses newlines as field separators (sep_char) and the pattern &quot;\n__ENDREC__\n&quot; as the record separators (eol):</p>  <pre>  name
  city
  __ENDREC__
  joe
  seattle
  __ENDREC__
  sue
  portland
  __ENDREC__
    </pre> <p>To handle this file, you'd do this:</p>  <pre>  $dbh-&gt;{eol}      = &quot;\n__ENDREC__\n&quot; ,
  $dbh-&gt;{sep_char} = &quot;\n&quot;
    </pre> <p>The attributes are used to create an instance of the class <i>csv_class</i>, by default Text::CSV_XS. Alternatively you may pass an instance as <i>csv_csv</i>, the latter takes precedence. Note that the <i>binary</i> attribute <i>must</i> be set to a true value in that case.</p> <p>Additionally you may overwrite these attributes on a per-table base in the <i>csv_tables</i> attribute.</p> </dd> 
<dt>csv_null</dt> 
<dd>With this option set, all new statement handles will set &quot;always_quote&quot; and &quot;blank_is_undef&quot; in the CSV parser and writer, so it knows how to distinguish between the empty string and &quot;undef&quot; or &quot;NULL&quot;. You cannot reset it with a false value. You can pass it to connect, or set it later:  <pre>  $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;, &quot;&quot;, &quot;&quot;, { csv_null =&gt; 1 });
  $dbh-&gt;{csv_null} = 1;
    </pre> </dd> 
<dt>csv_bom</dt> 
<dd>With this option set, the CSV parser will try to detect BOM (Byte Order Mark) in the header line. This requires Text::CSV_XS version 1.22 or higher.  <pre>  $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;, &quot;&quot;, &quot;&quot;, { csv_bom =&gt; 1 });
  $dbh-&gt;{csv_bom} = 1;
    </pre> </dd> 
<dt>csv_tables</dt> 
<dd>This hash ref is used for storing table dependent metadata. For any table it contains an element with the table name as key and another hash ref with the following attributes:</dd>
</dl> <dl> 
<dt>o</dt> 
<dd>All valid attributes to the CSV parsing module. Any of them can optionally be prefixed with &quot;csv_&quot;.</dd> 
<dt>o</dt> 
<dd>All attributes valid to DBD::File</dd>
</dl> <p>If you pass it &quot;f_file&quot; or its alias &quot;file&quot;, &quot;f_ext&quot; has no effect, but &quot;f_dir&quot; and &quot;f_encoding&quot; still have.</p>

<pre>  csv_tables =&gt; {
      syspwd =&gt; {                   # Table name
          csv_sep_char =&gt; &quot;:&quot;,      # Text::CSV_XS
          quote_char   =&gt; undef,    # Text::CSV_XS
          escape_char  =&gt; undef,    # Text::CSV_XS
          f_dir        =&gt; &quot;/etc&quot;,   # DBD::File
          f_file       =&gt; &quot;passwd&quot;, # DBD::File
          col_names    =&gt;           # DBD::File
            [qw( login password uid gid realname directory shell )],
          },
      },
</pre> <dl> 
<dt>csv_*</dt> 
<dd>All other attributes that start with &quot;csv_&quot; and are not described above will be passed to &quot;Text::CSV_XS&quot; (without the &quot;csv_&quot; prefix). These extra options are only likely to be useful for reading (select) handles. Examples:  <pre>  $dbh-&gt;{csv_allow_whitespace}    = 1;
  $dbh-&gt;{csv_allow_loose_quotes}  = 1;
  $dbh-&gt;{csv_allow_loose_escapes} = 1;
    </pre> <p>See the &quot;Text::CSV_XS&quot; documentation for the full list and the documentation.</p> </dd>
</dl> <h3>Driver specific attributes</h3>
<dl> 
<dt>f_file</dt> 
<dd>The name of the file used for the table; defaults to  <pre>    &quot;$dbh-&gt;{f_dir}/$table&quot;
    </pre> </dd> 
<dt>eol</dt> 
 
<dt>sep_char</dt> 
 
<dt>quote_char</dt> 
 
<dt>escape_char</dt> 
 
<dt>class</dt> 
 
<dt>csv</dt> 
<dd>These correspond to the attributes <i>csv_eol</i>, <i>csv_sep_char</i>, <i>csv_quote_char</i>, <i>csv_escape_char</i>, <i>csv_class</i> and <i>csv_csv</i>. The difference is that they work on a per-table basis.</dd> 
<dt>col_names</dt> 
 
<dt>skip_first_row</dt> 
<dd>By default DBD::CSV assumes that column names are stored in the first row of the CSV file and sanitizes them (see &quot;raw_header&quot; below). If this is not the case, you can supply an array ref of table names with the <i>col_names</i> attribute. In that case the attribute <i>skip_first_row</i> will be set to FALSE. <p>If you supply an empty array ref, the driver will read the first row for you, count the number of columns and create column names like &quot;col0&quot;, &quot;col1&quot;, ...</p> <p>Note that column names that match reserved SQL words will cause unwanted and sometimes confusing errors. If your CSV has headers that match reserved words, you will require these two attributes.</p> <p>If &quot;test.csv&quot; looks like</p>  <pre> select,from
 1,2
    </pre> <p>the select query would result in &quot;select select, from from test;&quot;, which obviously is illegal SQL.</p> </dd> 
<dt>raw_header</dt> 
<dd>Due to the SQL standard, field names cannot contain special characters like a dot (&quot;.&quot;) or a space (&quot; &quot;) unless the column names are quoted. Following the approach of mdb_tools, all these tokens are translated to an underscore (&quot;_&quot;) when reading the first line of the CSV file, so all field names are 'sanitized'. If you do not want this to happen, set &quot;raw_header&quot; to a true value and the entries in the first line of the CSV data will be used verbatim for column headers and field names. DBD::CSV cannot guarantee that any part in the toolchain will work if field names have those characters, and the chances are high that the SQL statements will fail. <p>Currently, the sanitizing of headers is as simple as</p>  <pre>  s/\W/_/g;
    </pre> <p>Note that headers (column names) might be folded in other parts of the code stack, specifically SQL::Statement, whose docs mention:</p>  <pre> Wildcards are expanded to lower cased identifiers. This might
 confuse some people, but it was easier to implement.
    </pre> <p>That means that in</p>  <pre> my $sth = $dbh-&gt;prepare (&quot;select * from foo&quot;);
 $sth-&gt;execute;
 while (my $row = $sth-&gt;fetchrow_hashref) {
     say for keys %$row;
     }
    </pre> <p>all keys will show as all lower case, regardless of the original header.</p> </dd>
</dl>
<p>It's strongly recommended to check the attributes supported by &quot;Metadata&quot; in DBD::File.</p>
<p>Example: Suppose you want to use <i>/etc/passwd</i> as a CSV file. :-) There simplest way is:</p>

<pre>    use DBI;
    my $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;, undef, undef, {
        f_dir           =&gt; &quot;/etc&quot;,
        csv_sep_char    =&gt; &quot;:&quot;,
        csv_quote_char  =&gt; undef,
        csv_escape_char =&gt; undef,
        });
    $dbh-&gt;{csv_tables}{passwd} = {
        col_names =&gt; [qw( login password uid gid realname
                          directory shell )];
        };
    $sth = $dbh-&gt;prepare (&quot;SELECT * FROM passwd&quot;);
</pre>
<p>Another possibility where you leave all the defaults as they are and override them on a per table basis:</p>

<pre>    require DBI;
    my $dbh = DBI-&gt;connect (&quot;dbi:CSV:&quot;);
    $dbh-&gt;{csv_tables}{passwd} = {
        eol         =&gt; &quot;\n&quot;,
        sep_char    =&gt; &quot;:&quot;,
        quote_char  =&gt; undef,
        escape_char =&gt; undef,
        f_file      =&gt; &quot;/etc/passwd&quot;,
        col_names   =&gt; [qw( login password uid gid
                            realname directory shell )],
        };
    $sth = $dbh-&gt;prepare (&quot;SELECT * FROM passwd&quot;);
</pre> <h3>Driver private methods</h3>
<p>These methods are inherited from DBD::File:</p>
<dl> 
<dt>data_sources</dt> 
<dd>The &quot;data_sources&quot; method returns a list of sub-directories of the current directory in the form &quot;dbi:CSV:directory=$dirname&quot;. <p>If you want to read the sub-directories of another directory, use</p>  <pre>    my $drh  = DBI-&gt;install_driver (&quot;CSV&quot;);
    my @list = $drh-&gt;data_sources (f_dir =&gt; &quot;/usr/local/csv_data&quot;);
    </pre> </dd> 
<dt>list_tables</dt> 
<dd>This method returns a list of file-names inside $dbh-&gt;{directory}. Example:  <pre>    my $dbh  = DBI-&gt;connect (&quot;dbi:CSV:directory=/usr/local/csv_data&quot;);
    my @list = $dbh-&gt;func (&quot;list_tables&quot;);
    </pre> <p>Note that the list includes all files contained in the directory, even those that have non-valid table names, from the view of SQL. See &quot;Creating and dropping tables&quot; above.</p> </dd>
</dl> <h2>KNOWN ISSUES</h2>
<dl> 
<dt>•</dt> 
<dd>The module is using flock () internally. However, this function is not available on some platforms. Use of flock () is disabled on MacOS and Windows 95: There's no locking at all (perhaps not so important on these operating systems, as they are for single users anyways).</dd>
</dl> <h2>TODO</h2>
<dl> 
<dt>Tests</dt> 
<dd>Aim for a full 100% code coverage  <pre> - eol      Make tests for different record separators.
 - csv_xs   Test with a variety of combinations for
            sep_char, quote_char, and escape_char testing
 - quoting  $dbh-&gt;do (&quot;drop table $_&quot;) for DBI-tables ();
 - errors   Make sure that all documented exceptions are tested.
            . write to write-protected file
            . read from badly formatted csv
            . pass bad arguments to csv parser while fetching
    </pre> <p>Add tests that specifically test DBD::File functionality where that is useful.</p> </dd> 
<dt>RT</dt> 
<dd>Attack all open DBD::CSV bugs in RT</dd> 
<dt>CPAN::Forum</dt> 
<dd>Attack all items in http://www.cpanforum.com/dist/DBD-CSV</dd> 
<dt>Documentation</dt> 
<dd>Expand on error-handling, and document all possible errors. Use Text::CSV_XS::error_diag () wherever possible.</dd> 
<dt>Debugging</dt> 
<dd>Implement and document dbd_verbose.</dd> 
<dt>Data dictionary</dt> 
<dd>Investigate the possibility to store the data dictionary in a file like .sys$columns that can store the field attributes (type, key, nullable).</dd> 
<dt>Examples</dt> 
<dd>Make more real-life examples from the docs in examples/</dd>
</dl> <h2>SEE ALSO</h2>
<p>DBI, Text::CSV_XS, SQL::Statement, DBI::SQL::Nano</p>
<p>For help on the use of DBD::CSV, see the DBI users mailing list:</p>

<pre>  http://lists.cpan.org/showlist.cgi?name=dbi-users
</pre>
<p>For general information on DBI see</p>

<pre>  http://dbi.perl.org/ and http://faq.dbi-support.com/
</pre> <h2>AUTHORS and MAINTAINERS</h2>
<p>This module is currently maintained by</p>

<pre>    H.Merijn Brand &lt;h.m.brand@xs4all.nl&gt;
</pre>
<p>in close cooperation with and help from</p>

<pre>    Jens Rehsack &lt;sno@NetBSD.org&gt;
</pre>
<p>The original author is Jochen Wiedmann. Previous maintainer was Jeff Zucker</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 by H.Merijn Brand Copyright (C) 2004-2009 by Jeff Zucker Copyright (C) 1998-2004 by Jochen Wiedmann</p>
<p>All rights reserved.</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
