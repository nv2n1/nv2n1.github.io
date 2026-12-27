---
title: "DBD::DBM(3)"
name: "dbd-dbm"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-dbm/"
description: "DBD::DBM – a DBI driver for DBM & MLDBM files"
---

<p>DBD::DBM – a DBI driver for DBM &amp; MLDBM files</p> <h2>SYNOPSIS</h2>
<pre><code> use DBI;
 $dbh = DBI-&gt;connect('dbi:DBM:');                    # defaults to SDBM_File
 $dbh = DBI-&gt;connect('DBI:DBM(RaiseError=1):');      # defaults to SDBM_File
 $dbh = DBI-&gt;connect('dbi:DBM:dbm_type=DB_File');    # defaults to DB_File
 $dbh = DBI-&gt;connect('dbi:DBM:dbm_mldbm=Storable');  # MLDBM with SDBM_File
 # or
 $dbh = DBI-&gt;connect('dbi:DBM:', undef, undef);
 $dbh = DBI-&gt;connect('dbi:DBM:', undef, undef, {
     f_ext              =&gt; '.db/r',
     f_dir              =&gt; '/path/to/dbfiles/',
     f_lockfile         =&gt; '.lck',
     dbm_type           =&gt; 'BerkeleyDB',
     dbm_mldbm          =&gt; 'FreezeThaw',
     dbm_store_metadata =&gt; 1,
     dbm_berkeley_flags =&gt; {
         '-Cachesize' =&gt; 1000, # set a ::Hash flag
     },
 });</code></pre><p>and other variations on connect() as shown in the DBI docs, DBD::File metadata and "Metadata" shown below.</p><p>Use standard DBI prepare, execute, fetch, placeholders, etc., see "QUICK START" for an example.</p><h2>DESCRIPTION</h2>
<p>DBD::DBM is a database management system that works right out of the box. If you have a standard installation of Perl and DBI you can begin creating, accessing, and modifying simple database tables without any further modules. You can add other modules (e.g., SQL::Statement, DB_File etc) for improved functionality.</p>
<p>The module uses a DBM file storage layer. DBM file storage is common on many platforms and files can be created with it in many programming languages using different APIs. That means, in addition to creating files with DBI/SQL, you can also use DBI/SQL to access and modify files created by other DBM modules and programs and vice versa. <b>Note</b> that in those cases it might be necessary to use a common subset of the provided features.</p>
<p>DBM files are stored in binary format optimized for quick retrieval when using a key field. That optimization can be used advantageously to make DBD::DBM SQL operations that use key fields very fast. There are several different &quot;flavors&quot; of DBM which use different storage formats supported by perl modules such as SDBM_File and MLDBM. This module supports all of the flavors that perl supports and, when used with MLDBM, supports tables with any number of columns and insertion of Perl objects into tables.</p>
<p>DBD::DBM has been tested with the following DBM types: SDBM_File, NDBM_File, ODBM_File, GDBM_File, DB_File, BerkeleyDB. Each type was tested both with and without MLDBM and with the Data::Dumper, Storable, FreezeThaw, YAML and JSON serializers using the DBI::SQL::Nano or the SQL::Statement engines.</p> <h2>QUICK START</h2>
<p>DBD::DBM operates like all other DBD drivers - it's basic syntax and operation is specified by DBI. If you're not familiar with DBI, you should start by reading DBI and the documents it points to and then come back and read this file. If you are familiar with DBI, you already know most of what you need to know to operate this module. Just jump in and create a test script something like the one shown below.</p>
<p>You should be aware that there are several options for the SQL engine underlying DBD::DBM, see &quot;Supported SQL syntax&quot;. There are also many options for DBM support, see especially the section on &quot;Adding multi-column support with MLDBM&quot;.</p>
<p>But here's a sample to get you started.</p>

<pre> use DBI;
 my $dbh = DBI-&gt;connect('dbi:DBM:');
 $dbh-&gt;{RaiseError} = 1;
 for my $sql( split /;\n+/,&quot;
     CREATE TABLE user ( user_name TEXT, phone TEXT );
     INSERT INTO user VALUES ('Fred Bloggs','233-7777');
     INSERT INTO user VALUES ('Sanjay Patel','777-3333');
     INSERT INTO user VALUES ('Junk','xxx-xxxx');
     DELETE FROM user WHERE user_name = 'Junk';
     UPDATE user SET phone = '999-4444' WHERE user_name = 'Sanjay Patel';
     SELECT * FROM user
 &quot;){
     my $sth = $dbh-&gt;prepare($sql);
     $sth-&gt;execute;
     $sth-&gt;dump_results if $sth-&gt;{NUM_OF_FIELDS};
 }
 $dbh-&gt;disconnect;
</pre> <h2>USAGE</h2>
<p>This section will explain some usage cases in more detail. To get an overview about the available attributes, see &quot;Metadata&quot;.</p> <h3>Specifying Files and Directories</h3>
<p>DBD::DBM will automatically supply an appropriate file extension for the type of DBM you are using. For example, if you use SDBM_File, a table called &quot;fruit&quot; will be stored in two files called &quot;fruit.pag&quot; and &quot;fruit.dir&quot;. You should <b>never</b> specify the file extensions in your SQL statements.</p>
<p>DBD::DBM recognizes following default extensions for following types:</p>
<dl> 
<dt>.pag/r</dt> 
<dd>Chosen for dbm_type &quot;SDBM_File&quot;, &quot;ODBM_File&quot; and &quot;NDBM_File&quot; when an implementation is detected which wraps &quot;-ldbm&quot; for &quot;NDBM_File&quot; (e.g. Solaris, AIX, ...). <p>For those types, the &quot;.dir&quot; extension is recognized, too (for being deleted when dropping a table).</p> </dd> 
<dt>.db/r</dt> 
<dd>Chosen for dbm_type &quot;NDBM_File&quot; when an implementation is detected which wraps BerkeleyDB 1.x for &quot;NDBM_File&quot; (typically BSD's, Darwin).</dd>
</dl>
<p>&quot;GDBM_File&quot;, &quot;DB_File&quot; and &quot;BerkeleyDB&quot; don't usually use a file extension.</p>
<p>If your DBM type uses an extension other than one of the recognized types of extensions, you should set the <i>f_ext</i> attribute to the extension <b>and</b> file a bug report as described in DBI with the name of the implementation and extension so we can add it to DBD::DBM. Thanks in advance for that :-).</p>

<pre>  $dbh = DBI-&gt;connect('dbi:DBM:f_ext=.db');  # .db extension is used
  $dbh = DBI-&gt;connect('dbi:DBM:f_ext=');     # no extension is used
  # or
  $dbh-&gt;{f_ext}='.db';                       # global setting
  $dbh-&gt;{f_meta}-&gt;{'qux'}-&gt;{f_ext}='.db';    # setting for table 'qux'
</pre>
<p>By default files are assumed to be in the current working directory. To use other directories specify the <i>f_dir</i> attribute in either the connect string or by setting the database handle attribute.</p>
<p>For example, this will look for the file /foo/bar/fruit (or /foo/bar/fruit.pag for DBM types that use that extension)</p>

<pre>  my $dbh = DBI-&gt;connect('dbi:DBM:f_dir=/foo/bar');
  # and this will too:
  my $dbh = DBI-&gt;connect('dbi:DBM:');
  $dbh-&gt;{f_dir} = '/foo/bar';
  # but this is recommended
  my $dbh = DBI-&gt;connect('dbi:DBM:', undef, undef, { f_dir =&gt; '/foo/bar' } );
  # now you can do
  my $ary = $dbh-&gt;selectall_arrayref(q{ SELECT x FROM fruit });
</pre>
<p>You can also use delimited identifiers to specify paths directly in SQL statements. This looks in the same place as the two examples above but without setting <i>f_dir</i>:</p>

<pre>   my $dbh = DBI-&gt;connect('dbi:DBM:');
   my $ary = $dbh-&gt;selectall_arrayref(q{
       SELECT x FROM &quot;/foo/bar/fruit&quot;
   });
</pre>
<p>You can also tell DBD::DBM to use a specified path for a specific table:</p>

<pre>  $dbh-&gt;{dbm_tables}-&gt;{f}-&gt;{file} = q(/foo/bar/fruit);
</pre>
<p>Please be aware that you cannot specify this during connection.</p>
<p>If you have SQL::Statement installed, you can use table aliases:</p>

<pre>   my $dbh = DBI-&gt;connect('dbi:DBM:');
   my $ary = $dbh-&gt;selectall_arrayref(q{
       SELECT f.x FROM &quot;/foo/bar/fruit&quot; AS f
   });
</pre>
<p>See the &quot;GOTCHAS AND WARNINGS&quot; for using DROP on tables.</p> <h3>Table locking and <b>flock()</b></h3>
<p>Table locking is accomplished using a lockfile which has the same basename as the table's file but with the file extension '.lck' (or a lockfile extension that you supply, see below). This lock file is created with the table during a CREATE and removed during a DROP. Every time the table itself is opened, the lockfile is <b>flocked()</b>. For SELECT, this is a shared lock. For all other operations, it is an exclusive lock (except when you specify something different using the <i>f_lock</i> attribute).</p>
<p>Since the locking depends on <b>flock()</b>, it only works on operating systems that support <b>flock()</b>. In cases where <b>flock()</b> is not implemented, DBD::DBM will simply behave as if the <b>flock()</b> had occurred although no actual locking will happen. Read the documentation for <b>flock()</b> for more information.</p>
<p>Even on those systems that do support <b>flock()</b>, locking is only advisory - as is always the case with <b>flock()</b>. This means that if another program tries to access the table file while DBD::DBM has the table locked, that other program will *succeed* at opening unless it is also using flock on the '.lck' file. As a result DBD::DBM's locking only really applies to other programs using DBD::DBM or other program written to cooperate with DBD::DBM locking.</p> <h3>Specifying the DBM type</h3>
<p>Each &quot;flavor&quot; of DBM stores its files in a different format and has different capabilities and limitations. See AnyDBM_File for a comparison of DBM types.</p>
<p>By default, DBD::DBM uses the &quot;SDBM_File&quot; type of storage since &quot;SDBM_File&quot; comes with Perl itself. If you have other types of DBM storage available, you can use any of them with DBD::DBM. It is strongly recommended to use at least &quot;DB_File&quot;, because &quot;SDBM_File&quot; has quirks and limitations and &quot;ODBM_file&quot;, &quot;NDBM_File&quot; and &quot;GDBM_File&quot; are not always available.</p>
<p>You can specify the DBM type using the <i>dbm_type</i> attribute which can be set in the connection string or with &quot;$dbh-&gt;{dbm_type}&quot; and &quot;$dbh-&gt;{f_meta}-&gt;{$table_name}-&gt;{type}&quot; for per-table settings in cases where a single script is accessing more than one kind of DBM file.</p>
<p>In the connection string, just set &quot;dbm_type=TYPENAME&quot; where &quot;TYPENAME&quot; is any DBM type such as GDBM_File, DB_File, etc. Do <i>not</i> use MLDBM as your <i>dbm_type</i> as that is set differently, see below.</p>

<pre> my $dbh=DBI-&gt;connect('dbi:DBM:');                # uses the default SDBM_File
 my $dbh=DBI-&gt;connect('dbi:DBM:dbm_type=GDBM_File'); # uses the GDBM_File
 # You can also use $dbh-&gt;{dbm_type} to set the DBM type for the connection:
 $dbh-&gt;{dbm_type} = 'DB_File';    # set the global DBM type
 print $dbh-&gt;{dbm_type};          # display the global DBM type
</pre>
<p>If you have several tables in your script that use different DBM types, you can use the $dbh-&gt;{dbm_tables} hash to store different settings for the various tables. You can even use this to perform joins on files that have completely different storage mechanisms.</p>

<pre> # sets global default of GDBM_File
 my $dbh-&gt;('dbi:DBM:type=GDBM_File');
 # overrides the global setting, but only for the tables called
 # I&lt;foo&gt; and I&lt;bar&gt;
 my $dbh-&gt;{f_meta}-&gt;{foo}-&gt;{dbm_type} = 'DB_File';
 my $dbh-&gt;{f_meta}-&gt;{bar}-&gt;{dbm_type} = 'BerkeleyDB';
 # prints the dbm_type for the table &quot;foo&quot;
 print $dbh-&gt;{f_meta}-&gt;{foo}-&gt;{dbm_type};
</pre>
<p><b>Note</b> that you must change the <i>dbm_type</i> of a table before you access it for first time.</p> <h3>Adding multi-column support with MLDBM</h3>
<p>Most of the DBM types only support two columns and even if it would support more, DBD::DBM would only use two. However a CPAN module called MLDBM overcomes this limitation by allowing more than two columns. MLDBM does this by serializing the data - basically it puts a reference to an array into the second column. It can also put almost any kind of Perl object or even <b>Perl coderefs</b> into columns.</p>
<p>If you want more than two columns, you <b>must</b> install MLDBM. It's available for many platforms and is easy to install.</p>
<p>MLDBM is by default distributed with three serializers - Data::Dumper, Storable, and FreezeThaw. Data::Dumper is the default and Storable is the fastest. MLDBM can also make use of user-defined serialization methods or other serialization modules (e.g. YAML::MLDBM or MLDBM::Serializer::JSON. You select the serializer using the <i>dbm_mldbm</i> attribute.</p>
<p>Some examples:</p>

<pre> $dbh=DBI-&gt;connect('dbi:DBM:dbm_mldbm=Storable');  # use MLDBM with Storable
 $dbh=DBI-&gt;connect(
    'dbi:DBM:dbm_mldbm=MySerializer' # use MLDBM with a user defined module
 );
 $dbh=DBI-&gt;connect('dbi::dbm:', undef,
     undef, { dbm_mldbm =&gt; 'YAML' }); # use 3rd party serializer
 $dbh-&gt;{dbm_mldbm} = 'YAML'; # same as above
 print $dbh-&gt;{dbm_mldbm} # show the MLDBM serializer
 $dbh-&gt;{f_meta}-&gt;{foo}-&gt;{dbm_mldbm}='Data::Dumper';   # set Data::Dumper for table &quot;foo&quot;
 print $dbh-&gt;{f_meta}-&gt;{foo}-&gt;{mldbm}; # show serializer for table &quot;foo&quot;
</pre>
<p>MLDBM works on top of other DBM modules so you can also set a DBM type along with setting dbm_mldbm. The examples above would default to using SDBM_File with MLDBM. If you wanted GDBM_File instead, here's how:</p>

<pre> # uses DB_File with MLDBM and Storable
 $dbh = DBI-&gt;connect('dbi:DBM:', undef, undef, {
     dbm_type  =&gt; 'DB_File',
     dbm_mldbm =&gt; 'Storable',
 });
</pre>
<p>SDBM_File, the default <i>dbm_type</i> is quite limited, so if you are going to use MLDBM, you should probably use a different type, see AnyDBM_File.</p>
<p>See below for some &quot;GOTCHAS AND WARNINGS&quot; about MLDBM.</p> <h3>Support for Berkeley DB</h3>
<p>The Berkeley DB storage type is supported through two different Perl modules - DB_File (which supports only features in old versions of Berkeley DB) and BerkeleyDB (which supports all versions). DBD::DBM supports specifying either &quot;DB_File&quot; or &quot;BerkeleyDB&quot; as a <i>dbm_type</i>, with or without MLDBM support.</p>
<p>The &quot;BerkeleyDB&quot; dbm_type is experimental and it's interface is likely to change. It currently defaults to BerkeleyDB::Hash and does not currently support ::Btree or ::Recno.</p>
<p>With BerkeleyDB, you can specify initialization flags by setting them in your script like this:</p>

<pre> use BerkeleyDB;
 my $env = new BerkeleyDB::Env -Home =&gt; $dir;  # and/or other Env flags
 $dbh = DBI-&gt;connect('dbi:DBM:', undef, undef, {
     dbm_type  =&gt; 'BerkeleyDB',
     dbm_mldbm =&gt; 'Storable',
     dbm_berkeley_flags =&gt; {
         'DB_CREATE'  =&gt; DB_CREATE,  # pass in constants
         'DB_RDONLY'  =&gt; DB_RDONLY,  # pass in constants
         '-Cachesize' =&gt; 1000,       # set a ::Hash flag
         '-Env'       =&gt; $env,       # pass in an environment
     },
 });
</pre>
<p>Do <i>not</i> set the -Flags or -Filename flags as those are determined and overwritten by the SQL (e.g. -Flags =&gt; DB_RDONLY is set automatically when you issue a SELECT statement).</p>
<p>Time has not permitted us to provide support in this release of DBD::DBM for further Berkeley DB features such as transactions, concurrency, locking, etc. We will be working on these in the future and would value suggestions, patches, etc.</p>
<p>See DB_File and BerkeleyDB for further details.</p> <h3>Optimizing the use of key fields</h3>
<p>Most &quot;flavors&quot; of DBM have only two physical columns (but can contain multiple logical columns as explained above in &quot;Adding multi-column support with MLDBM&quot;). They work similarly to a Perl hash with the first column serving as the key. Like a Perl hash, DBM files permit you to do quick lookups by specifying the key and thus avoid looping through all records (supported by DBI::SQL::Nano only). Also like a Perl hash, the keys must be unique. It is impossible to create two records with the same key. To put this more simply and in SQL terms, the key column functions as the <i>PRIMARY KEY</i> or UNIQUE INDEX.</p>
<p>In DBD::DBM, you can take advantage of the speed of keyed lookups by using DBI::SQL::Nano and a WHERE clause with a single equal comparison on the key field. For example, the following SQL statements are optimized for keyed lookup:</p>

<pre> CREATE TABLE user ( user_name TEXT, phone TEXT);
 INSERT INTO user VALUES ('Fred Bloggs','233-7777');
 # ... many more inserts
 SELECT phone FROM user WHERE user_name='Fred Bloggs';
</pre>
<p>The &quot;user_name&quot; column is the key column since it is the first column. The SELECT statement uses the key column in a single equal comparison - &quot;user_name='Fred Bloggs'&quot; - so the search will find it very quickly without having to loop through all the names which were inserted into the table.</p>
<p>In contrast, these searches on the same table are not optimized:</p>

<pre> 1. SELECT phone FROM user WHERE user_name &lt; 'Fred';
 2. SELECT user_name FROM user WHERE phone = '233-7777';
</pre>
<p>In #1, the operation uses a less-than (&lt;) comparison rather than an equals comparison, so it will not be optimized for key searching. In #2, the key field &quot;user_name&quot; is not specified in the WHERE clause, and therefore the search will need to loop through all rows to find the requested row(s).</p>
<p><b>Note</b> that the underlying DBM storage needs to loop over all <i>key/value</i> pairs when the optimized fetch is used. SQL::Statement has a massively improved where clause evaluation which costs around 15% of the evaluation in DBI::SQL::Nano - combined with the loop in the DBM storage the speed improvement isn't so impressive.</p>
<p>Even if lookups are faster by around 50%, DBI::SQL::Nano and SQL::Statement can benefit from the key field optimizations on updating and deleting rows - and here the improved where clause evaluation of SQL::Statement might beat DBI::SQL::Nano every time the where clause contains not only the key field (or more than one).</p> <h3>Updatable Keys</h3>
<p>The default behavior is that updating a key to the same value of an existing key will succeed, and the existing row will be overwritten.</p>
<p>There may be cases where this is undesirable.</p>
<p>This behavior can now be configured, by setting &quot;dbm_updatable_key&quot; attribute. To emit a warning when this happens, set it to 1:</p>

<pre>  $dbh = DBI-&gt;connect('dbi:DBM:', undef, undef, {
      dbm_updatable_key =&gt; 1,
  } );
</pre>
<p>To instead die when that happens, set it to 2:</p>

<pre>  $dbh = DBI-&gt;connect('dbi:DBM:', undef, undef, {
      dbm_updatable_key =&gt; 2,
  } );
</pre> <h3>Supported SQL syntax</h3>
<p>DBD::DBM uses a subset of SQL. The robustness of that subset depends on what other modules you have installed. Both options support basic SQL operations including CREATE TABLE, DROP TABLE, INSERT, DELETE, UPDATE, and SELECT.</p>
<p><b>Option #1:</b> By default, this module inherits its SQL support from DBI::SQL::Nano that comes with DBI. Nano is, as its name implies, a *very* small SQL engine. Although limited in scope, it is faster than option #2 for some operations (especially single <i>primary key</i> lookups). See DBI::SQL::Nano for a description of the SQL it supports and comparisons of it with option #2.</p>
<p><b>Option #2:</b> If you install the pure Perl CPAN module SQL::Statement, DBD::DBM will use it instead of Nano. This adds support for table aliases, functions, joins, and much more. If you're going to use DBD::DBM for anything other than very simple tables and queries, you should install SQL::Statement. You don't have to change DBD::DBM or your scripts in any way, simply installing SQL::Statement will give you the more robust SQL capabilities without breaking scripts written for DBI::SQL::Nano. See SQL::Statement for a description of the SQL it supports.</p>
<p>To find out which SQL module is working in a given script, you can use the <b>dbm_versions()</b> method or, if you don't need the full output and version numbers, just do this:</p>

<pre> print $dbh-&gt;{sql_handler}, &quot;\n&quot;;
</pre>
<p>That will print out either &quot;SQL::Statement&quot; or &quot;DBI::SQL::Nano&quot;.</p>
<p>Baring the section about optimized access to the DBM storage in mind, comparing the benefits of both engines:</p>

<pre>  # DBI::SQL::Nano is faster
  $sth = $dbh-&gt;prepare( &quot;update foo set value='new' where key=15&quot; );
  $sth-&gt;execute();
  $sth = $dbh-&gt;prepare( &quot;delete from foo where key=27&quot; );
  $sth-&gt;execute();
  $sth = $dbh-&gt;prepare( &quot;select * from foo where key='abc'&quot; );
  # SQL::Statement might faster (depending on DB size)
  $sth = $dbh-&gt;prepare( &quot;update foo set value='new' where key=?&quot; );
  $sth-&gt;execute(15);
  $sth = $dbh-&gt;prepare( &quot;update foo set value=? where key=15&quot; );
  $sth-&gt;execute('new');
  $sth = $dbh-&gt;prepare( &quot;delete from foo where key=?&quot; );
  $sth-&gt;execute(27);
  # SQL::Statement is faster
  $sth = $dbh-&gt;prepare( &quot;update foo set value='new' where value='old'&quot; );
  $sth-&gt;execute();
  # must be expressed using &quot;where key = 15 or key = 27 or key = 42 or key = 'abc'&quot;
  # in DBI::SQL::Nano
  $sth = $dbh-&gt;prepare( &quot;delete from foo where key in (15,27,42,'abc')&quot; );
  $sth-&gt;execute();
  # must be expressed using &quot;where key &gt; 10 and key &lt; 90&quot; in DBI::SQL::Nano
  $sth = $dbh-&gt;prepare( &quot;select * from foo where key between (10,90)&quot; );
  $sth-&gt;execute();
  # only SQL::Statement can handle
  $sth-&gt;prepare( &quot;select * from foo,bar where foo.name = bar.name&quot; );
  $sth-&gt;execute();
  $sth-&gt;prepare( &quot;insert into foo values ( 1, 'foo' ), ( 2, 'bar' )&quot; );
  $sth-&gt;execute();
</pre> <h3>Specifying Column Names</h3>
<p>DBM files don't have a standard way to store column names. DBD::DBM gets around this issue with a DBD::DBM specific way of storing the column names. <b>If you are working only with DBD::DBM and not using files created by or</b> <b>accessed with other DBM programs, you can ignore this section.</b></p>
<p>DBD::DBM stores column names as a row in the file with the key <i>_metadata</i> <i>\0</i>. So this code</p>

<pre> my $dbh = DBI-&gt;connect('dbi:DBM:');
 $dbh-&gt;do(&quot;CREATE TABLE baz (foo CHAR(10), bar INTEGER)&quot;);
 $dbh-&gt;do(&quot;INSERT INTO baz (foo,bar) VALUES ('zippy',1)&quot;);
</pre>
<p>Will create a file that has a structure something like this:</p>

<pre>  _metadata \0 | &lt;dbd_metadata&gt;&lt;schema&gt;&lt;/schema&gt;&lt;col_names&gt;foo,bar&lt;/col_names&gt;&lt;/dbd_metadata&gt;
  zippy        | 1
</pre>
<p>The next time you access this table with DBD::DBM, it will treat the <i>_metadata \0</i> row as a header rather than as data and will pull the column names from there. However, if you access the file with something other than DBD::DBM, the row will be treated as a regular data row.</p>
<p>If you do not want the column names stored as a data row in the table you can set the <i>dbm_store_metadata</i> attribute to 0.</p>

<pre> my $dbh = DBI-&gt;connect('dbi:DBM:', undef, undef, { dbm_store_metadata =&gt; 0 });
 # or
 $dbh-&gt;{dbm_store_metadata} = 0;
 # or for per-table setting
 $dbh-&gt;{f_meta}-&gt;{qux}-&gt;{dbm_store_metadata} = 0;
</pre>
<p>By default, DBD::DBM assumes that you have two columns named &quot;k&quot; and &quot;v&quot; (short for &quot;key&quot; and &quot;value&quot;). So if you have <i>dbm_store_metadata</i> set to 1 and you want to use alternate column names, you need to specify the column names like this:</p>

<pre> my $dbh = DBI-&gt;connect('dbi:DBM:', undef, undef, {
     dbm_store_metadata =&gt; 0,
     dbm_cols =&gt; [ qw(foo bar) ],
 });
 # or
 $dbh-&gt;{dbm_store_metadata} = 0;
 $dbh-&gt;{dbm_cols}           = 'foo,bar';
 # or to set the column names on per-table basis, do this:
 # sets the column names only for table &quot;qux&quot;
 $dbh-&gt;{f_meta}-&gt;{qux}-&gt;{dbm_store_metadata} = 0;
 $dbh-&gt;{f_meta}-&gt;{qux}-&gt;{col_names}          = [qw(foo bar)];
</pre>
<p>If you have a file that was created by another DBM program or created with <i>dbm_store_metadata</i> set to zero and you want to convert it to using DBD::DBM's column name storage, just use one of the methods above to name the columns but *without* specifying <i>dbm_store_metadata</i> as zero. You only have to do that once - thereafter you can get by without setting either <i>dbm_store_metadata</i> or setting <i>dbm_cols</i> because the names will be stored in the file.</p> <h2>DBI database handle attributes</h2> <h3>Metadata</h3>
<p><i>Statement handle ($sth) attributes and methods</i></p>
<p>Most statement handle attributes such as NAME, NUM_OF_FIELDS, etc. are available only after an execute. The same is true of $sth-&gt;rows which is available after the execute but does <i>not</i> require a fetch.</p>
<p><i>Driver handle ($dbh) attributes</i></p>
<p>It is not supported anymore to use dbm-attributes without the dbm_-prefix. Currently, if an DBD::DBM private attribute is accessed without an underscore in it's name, dbm_ is prepended to that attribute and it's processed further. If the resulting attribute name is invalid, an error is thrown.</p>
<p>dbm_cols</p>
<p>Contains a comma separated list of column names or an array reference to the column names.</p>
<p>dbm_type</p>
<p>Contains the DBM storage type. Currently known supported type are &quot;ODBM_File&quot;, &quot;NDBM_File&quot;, &quot;SDBM_File&quot;, &quot;GDBM_File&quot;, &quot;DB_File&quot; and &quot;BerkeleyDB&quot;. It is not recommended to use one of the first three types - even if &quot;SDBM_File&quot; is the most commonly available <i>dbm_type</i>.</p>
<p>dbm_mldbm</p>
<p>Contains the serializer for DBM storage (value column). Requires the CPAN module MLDBM installed. Currently known supported serializers are:</p>
<dl> 
<dt>Data::Dumper</dt> 
<dd>Default serializer. Deployed with Perl core.</dd> 
<dt>Storable</dt> 
<dd>Faster serializer. Deployed with Perl core.</dd> 
<dt>FreezeThaw</dt> 
<dd>Pure Perl serializer, requires FreezeThaw to be installed.</dd> 
<dt>YAML</dt> 
<dd>Portable serializer (between languages but not architectures). Requires YAML::MLDBM installation.</dd> 
<dt>JSON</dt> 
<dd>Portable, fast serializer (between languages but not architectures). Requires MLDBM::Serializer::JSON installation.</dd>
</dl>
<p>dbm_store_metadata</p>
<p>Boolean value which determines if the metadata in DBM is stored or not.</p>
<p>dbm_berkeley_flags</p>
<p>Hash reference with additional flags for BerkeleyDB::Hash instantiation.</p>
<p>dbm_version</p>
<p>Readonly attribute containing the version of DBD::DBM.</p>
<p>f_meta</p>
<p>In addition to the attributes DBD::File recognizes, DBD::DBM knows about the (public) attributes &quot;col_names&quot; (<b>Note</b> not <i>dbm_cols</i> here!), &quot;dbm_type&quot;, &quot;dbm_mldbm&quot;, &quot;dbm_store_metadata&quot; and &quot;dbm_berkeley_flags&quot;. As in DBD::File, there are undocumented, internal attributes in DBD::DBM. Be very careful when modifying attributes you do not know; the consequence might a destroyed or corrupted table.</p>
<p>dbm_tables</p>
<p>This attribute provides restricted access to the table meta data. See f_meta and &quot;f_meta&quot; in DBD::File for attribute details.</p>
<p>dbm_tables is a tied hash providing the internal table names as keys (accessing unknown tables might create an entry) and their meta data as another tied hash. The table meta storage is obtained via the &quot;get_table_meta&quot; method from the table implementation (see DBD::File::Developers). Attribute setting and getting within the table meta data is handled via the methods &quot;set_table_meta_attr&quot; and &quot;get_table_meta_attr&quot;.</p>
<p><i>Following attributes are no longer handled by DBD::DBM:</i></p>
<p>dbm_ext</p>
<p>This attribute is silently mapped to DBD::File's attribute <i>f_ext</i>. Later versions of DBI might show a depreciated warning when this attribute is used and eventually it will be removed.</p>
<p>dbm_lockfile</p>
<p>This attribute is silently mapped to DBD::File's attribute <i>f_lockfile</i>. Later versions of DBI might show a depreciated warning when this attribute is used and eventually it will be removed.</p> <h2>DBI database handle methods</h2> <h3>The $dbh-&gt;<b>dbm_versions()</b> method</h3>
<p>The private method <b>dbm_versions()</b> returns a summary of what other modules are being used at any given time. DBD::DBM can work with or without many other modules - it can use either SQL::Statement or DBI::SQL::Nano as its SQL engine, it can be run with DBI or DBI::PurePerl, it can use many kinds of DBM modules, and many kinds of serializers when run with MLDBM. The <b>dbm_versions()</b> method reports all of that and more.</p>

<pre>  print $dbh-&gt;dbm_versions;               # displays global settings
  print $dbh-&gt;dbm_versions($table_name);  # displays per table settings
</pre>
<p>An important thing to note about this method is that when it called with no arguments, it displays the *global* settings. If you override these by setting per-table attributes, these will <i>not</i> be shown unless you specify a table name as an argument to the method call.</p> <h3>Storing Objects</h3>
<p>If you are using MLDBM, you can use DBD::DBM to take advantage of its serializing abilities to serialize any Perl object that MLDBM can handle. To store objects in columns, you should (but don't absolutely need to) declare it as a column of type BLOB (the type is *currently* ignored by the SQL engine, but it's good form).</p> <h2>EXTENSIBILITY</h2>
<dl> 
<dt>&quot;SQL::Statement&quot;</dt> 
<dd>Improved SQL engine compared to the built-in DBI::SQL::Nano - see &quot;Supported SQL syntax&quot;.</dd> 
<dt>&quot;DB_File&quot;</dt> 
<dd>Berkeley DB version 1. This database library is available on many systems without additional installation and most systems are supported.</dd> 
<dt>&quot;GDBM_File&quot;</dt> 
<dd>Simple dbm type (comparable to &quot;DB_File&quot;) under the GNU license. Typically not available (or requires extra installation) on non-GNU operating systems.</dd> 
<dt>&quot;BerkeleyDB&quot;</dt> 
<dd>Berkeley DB version up to v4 (and maybe higher) - requires additional installation but is easier than GDBM_File on non-GNU systems. <p>db4 comes with a many tools which allow repairing and migrating databases. This is the <b>recommended</b> dbm type for production use.</p> </dd> 
<dt>&quot;MLDBM&quot;</dt> 
<dd>Serializer wrapper to support more than one column for the files. Comes with serializers using &quot;Data::Dumper&quot;, &quot;FreezeThaw&quot; and &quot;Storable&quot;.</dd> 
<dt>&quot;YAML::MLDBM&quot;</dt> 
<dd>Additional serializer for MLDBM. YAML is very portable between languages.</dd> 
<dt>&quot;MLDBM::Serializer::JSON&quot;</dt> 
<dd>Additional serializer for MLDBM. JSON is very portable between languages, probably more than YAML.</dd>
</dl> <h2>GOTCHAS AND WARNINGS</h2>
<p>Using the SQL DROP command will remove any file that has the name specified in the command with either '.pag' and '.dir', '.db' or your {f_ext} appended to it. So this be dangerous if you aren't sure what file it refers to:</p>

<pre> $dbh-&gt;do(qq{DROP TABLE &quot;/path/to/any/file&quot;});
</pre>
<p>Each DBM type has limitations. SDBM_File, for example, can only store values of less than 1,000 characters. *You* as the script author must ensure that you don't exceed those bounds. If you try to insert a value that is larger than DBM can store, the results will be unpredictable. See the documentation for whatever DBM you are using for details.</p>
<p>Different DBM implementations return records in different orders. That means that you <i>should not</i> rely on the order of records unless you use an ORDER BY statement.</p>
<p>DBM data files are platform-specific. To move them from one platform to another, you'll need to do something along the lines of dumping your data to CSV on platform #1 and then dumping from CSV to DBM on platform #2. DBD::AnyData and DBD::CSV can help with that. There may also be DBM conversion tools for your platforms which would probably be quicker.</p>
<p>When using MLDBM, there is a very powerful serializer - it will allow you to store Perl code or objects in database columns. When these get de-serialized, they may be eval'ed - in other words MLDBM (or actually Data::Dumper when used by MLDBM) may take the values and try to execute them in Perl. Obviously, this can present dangers, so if you do not know what is in a file, be careful before you access it with MLDBM turned on!</p>
<p>See the entire section on &quot;Table locking and <b>flock()</b>&quot; for gotchas and warnings about the use of <b>flock()</b>.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>This module uses hash interfaces of two column file databases. While none of supported SQL engines have support for indices, the following statements really do the same (even if they mean something completely different) for each dbm type which lacks &quot;EXISTS&quot; support:</p>

<pre>  $sth-&gt;do( &quot;insert into foo values (1, 'hello')&quot; );
  # this statement does ...
  $sth-&gt;do( &quot;update foo set v='world' where k=1&quot; );
  # ... the same as this statement
  $sth-&gt;do( &quot;insert into foo values (1, 'world')&quot; );
</pre>
<p>This is considered to be a bug and might change in a future release.</p>
<p>Known affected dbm types are &quot;ODBM_File&quot; and &quot;NDBM_File&quot;. We highly recommended you use a more modern dbm type such as &quot;DB_File&quot;.</p> <h2>GETTING HELP, MAKING SUGGESTIONS, AND REPORTING BUGS</h2>
<p>If you need help installing or using DBD::DBM, please write to the DBI users mailing list at dbi-users@perl.org or to the comp.lang.perl.modules newsgroup on usenet. I cannot always answer every question quickly but there are many on the mailing list or in the newsgroup who can.</p>
<p>DBD developers for DBD's which rely on DBD::File or DBD::DBM or use one of them as an example are suggested to join the DBI developers mailing list at dbi-dev@perl.org and strongly encouraged to join our IRC channel at &lt;irc://irc.perl.org/dbi&gt;.</p>
<p>If you have suggestions, ideas for improvements, or bugs to report, please report a bug as described in DBI. Do not mail any of the authors directly, you might not get an answer.</p>
<p>When reporting bugs, please send the output of $dbh-&gt;dbm_versions($table) for a table that exhibits the bug and as small a sample as you can make of the code that produces the bug. And of course, patches are welcome, too :-).</p>
<p>If you need enhancements quickly, you can get commercial support as described at &lt;http://dbi.perl.org/support/&gt; or you can contact Jens Rehsack at rehsack@cpan.org for commercial support in Germany.</p>
<p>Please don't bother Jochen Wiedmann or Jeff Zucker for support - they handed over further maintenance to H.Merijn Brand and Jens Rehsack.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many, many thanks to Tim Bunce for prodding me to write this, and for copious, wise, and patient suggestions all along the way. (Jeff Zucker)</p>
<p>I send my thanks and acknowledgements to H.Merijn Brand for his initial refactoring of DBD::File and his strong and ongoing support of SQL::Statement. Without him, the current progress would never have been made. And I have to name Martin J. Evans for each laugh (and correction) of all those funny word creations I (as non-native speaker) made to the documentation. And - of course - I have to thank all those unnamed contributors and testers from the Perl community. (Jens Rehsack)</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>This module is written by Jeff Zucker &lt; jzucker AT cpan.org &gt;, who also maintained it till 2007. After that, in 2010, Jens Rehsack &amp; H.Merijn Brand took over maintenance.</p>

<pre> Copyright (c) 2004 by Jeff Zucker, all rights reserved.
 Copyright (c) 2010-2013 by Jens Rehsack &amp; H.Merijn Brand, all rights reserved.
</pre>
<p>You may freely distribute and/or modify this module under the terms of either the GNU General Public License (GPL) or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>DBI, SQL::Statement, DBI::SQL::Nano, AnyDBM_File, DB_File, BerkeleyDB, MLDBM, YAML::MLDBM, MLDBM::Serializer::JSON</p>
