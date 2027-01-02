---
title: "App::Info::RDBMS::PostgreSQL(3)"
name: "app-info-rdbms-postgresql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-rdbms-postgresql/"
description: "App::Info::RDBMS::PostgreSQL – Information about PostgreSQL"
---

<p>App::Info::RDBMS::PostgreSQL – Information about PostgreSQL</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::RDBMS::PostgreSQL;
  my $pg = App::Info::RDBMS::PostgreSQL-&gt;new;
  if ($pg-&gt;installed) {
      print "App name: ", $pg-&gt;name, "\n";
      print "Version:  ", $pg-&gt;version, "\n";
      print "Bin dir:  ", $pg-&gt;bin_dir, "\n";
  } else {
      print "PostgreSQL is not installed. :-(\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>App::Info::RDBMS::PostgreSQL supplies information about the PostgreSQL database server installed on the local system. It implements all of the methods defined by App::Info::RDBMS. Methods that trigger events will trigger them only the first time they're called (See App::Info for documentation on handling events). To start over (after, say, someone has installed PostgreSQL) construct a new App::Info::RDBMS::PostgreSQL object to aggregate new meta data.</p>
<p>Some of the methods trigger the same events. This is due to cross-calling of shared subroutines. However, any one event should be triggered no more than once. For example, although the info event &quot;Executing `pg_config --version`&quot; is documented for the methods &quot;name()&quot;, &quot;version()&quot;, &quot;major_version()&quot;, &quot;minor_version()&quot;, and &quot;patch_version()&quot;, rest assured that it will only be triggered once, by whichever of those four methods is called first.</p> <h2>INTERFACE</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $pg = App::Info::RDBMS::PostgreSQL-&gt;new(@params);
</pre>
<p>Returns an App::Info::RDBMS::PostgreSQL object. See App::Info for a complete description of argument parameters.</p>
<p>When it called, &quot;new()&quot; searches the file system for an executable named for the list returned by &quot;search_exe_names()&quot;, usually <i>pg_config</i>, in the list of directories returned by &quot;search_bin_dirs()&quot;. If found, <i>pg_config</i> will be called by the object methods below to gather the data necessary for each. If <i>pg_config</i> cannot be found, then PostgreSQL is assumed not to be installed, and each of the object methods will return &quot;undef&quot;.</p>
<p>&quot;new()&quot; also takes a number of optional parameters in addition to those documented for App::Info. These parameters allow you to specify alternate names for PostgreSQL executables (other than <i>pg_config</i>, which you specify via the &quot;search_exe_names&quot; parameter). These parameters are:</p>
<dl> 
<dt>search_postgres_names</dt> 
 
<dt>search_createdb_names</dt> 
 
<dt>search_createlang_names</dt> 
 
<dt>search_createuser_names</dt> 
 
<dt>search_dropd_names</dt> 
 
<dt>search_droplang_names</dt> 
 
<dt>search_dropuser_names</dt> 
 
<dt>search_initdb_names</dt> 
 
<dt>search_pg_dump_names</dt> 
 
<dt>search_pg_dumpall_names</dt> 
 
<dt>search_pg_restore_names</dt> 
 
<dt>search_postmaster_names</dt> 
 
<dt>search_psql_names</dt> 
 
<dt>search_vacuumdb_names</dt> 

</dl>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Looking for pg_config</dd> 
<dt>confirm</dt> 
<dd>Path to pg_config?</dd> 
<dt>unknown</dt> 
<dd>Path to pg_config?</dd>
</dl> <h3>Class Method</h3>
<p><i>key_name</i></p>

<pre>  my $key_name = App::Info::RDBMS::PostgreSQL-&gt;key_name;
</pre>
<p>Returns the unique key name that describes this class. The value returned is the string &quot;PostgreSQL&quot;.</p> <h3>Object Methods</h3>
<p><i>installed</i></p>

<pre>  print &quot;PostgreSQL is &quot;, ($pg-&gt;installed ? '' : 'not '), &quot;installed.\n&quot;;
</pre>
<p>Returns true if PostgreSQL is installed, and false if it is not. App::Info::RDBMS::PostgreSQL determines whether PostgreSQL is installed based on the presence or absence of the <i>pg_config</i> application on the file system as found when &quot;new()&quot; constructed the object. If PostgreSQL does not appear to be installed, then all of the other object methods will return empty values.</p>
<p><i>name</i></p>

<pre>  my $name = $pg-&gt;name;
</pre>
<p>Returns the name of the application. App::Info::RDBMS::PostgreSQL parses the name from the system call &quot;`pg_config --version`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `pg_config --version`</dd> 
<dt>error</dt> 
<dd>Failed to find PostgreSQL version with `pg_config --version` <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse PostgreSQL version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid PostgreSQL name</dd>
</dl>
<p><i>version</i></p>

<pre>  my $version = $pg-&gt;version;
</pre>
<p>Returns the PostgreSQL version number. App::Info::RDBMS::PostgreSQL parses the version number from the system call &quot;`pg_config --version`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `pg_config --version`</dd> 
<dt>error</dt> 
<dd>Failed to find PostgreSQL version with `pg_config --version` <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse PostgreSQL version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid PostgreSQL version number</dd>
</dl>
<p><i>major version</i></p>

<pre>  my $major_version = $pg-&gt;major_version;
</pre>
<p>Returns the PostgreSQL major version number. App::Info::RDBMS::PostgreSQL parses the major version number from the system call &quot;`pg_config --version`&quot;. For example, if &quot;version()&quot; returns &quot;7.1.2&quot;, then this method returns &quot;7&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `pg_config --version`</dd> 
<dt>error</dt> 
<dd>Failed to find PostgreSQL version with `pg_config --version` <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse PostgreSQL version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid PostgreSQL major version number</dd>
</dl>
<p><i>minor version</i></p>

<pre>  my $minor_version = $pg-&gt;minor_version;
</pre>
<p>Returns the PostgreSQL minor version number. App::Info::RDBMS::PostgreSQL parses the minor version number from the system call &quot;`pg_config --version`&quot;. For example, if &quot;version()&quot; returns &quot;7.1.2&quot;, then this method returns &quot;2&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `pg_config --version`</dd> 
<dt>error</dt> 
<dd>Failed to find PostgreSQL version with `pg_config --version` <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse PostgreSQL version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid PostgreSQL minor version number</dd>
</dl>
<p><i>patch version</i></p>

<pre>  my $patch_version = $pg-&gt;patch_version;
</pre>
<p>Returns the PostgreSQL patch version number. App::Info::RDBMS::PostgreSQL parses the patch version number from the system call &quot;`pg_config --version`&quot;. For example, if &quot;version()&quot; returns &quot;7.1.2&quot;, then this method returns &quot;1&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `pg_config --version`</dd> 
<dt>error</dt> 
<dd>Failed to find PostgreSQL version with `pg_config --version` <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse PostgreSQL version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid PostgreSQL minor version number</dd>
</dl>
<p><i>executable</i></p>

<pre>  my $exe = $pg-&gt;executable;
</pre>
<p>Returns the full path to the PostgreSQL server executable, which is named <i>postgres</i>. This method does not use the executable names returned by &quot;search_exe_names()&quot;; those executable names are used to search for <i>pg_config</i> only (in &quot;new()&quot;).</p>
<p>When it called, &quot;executable()&quot; checks for an executable named <i>postgres</i> in the directory returned by &quot;bin_dir()&quot;.</p>
<p>Note that &quot;executable()&quot; is simply an alias for &quot;postgres()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Looking for postgres executable</dd> 
<dt>confirm</dt> 
<dd>Path to postgres executable?</dd> 
<dt>unknown</dt> 
<dd>Path to postgres executable?</dd>
</dl>
<p><i>bin_dir</i></p>

<pre>  my $bin_dir = $pg-&gt;bin_dir;
</pre>
<p>Returns the PostgreSQL binary directory path. App::Info::RDBMS::PostgreSQL gathers the path from the system call &quot;`pg_config --bindir`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `pg_config --bindir`</dd> 
<dt>error</dt> 
<dd>Cannot find bin directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid PostgreSQL bin directory</dd>
</dl>
<p><i>inc_dir</i></p>

<pre>  my $inc_dir = $pg-&gt;inc_dir;
</pre>
<p>Returns the PostgreSQL include directory path. App::Info::RDBMS::PostgreSQL gathers the path from the system call &quot;`pg_config --includedir`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `pg_config --includedir`</dd> 
<dt>error</dt> 
<dd>Cannot find include directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid PostgreSQL include directory</dd>
</dl>
<p><i>lib_dir</i></p>

<pre>  my $lib_dir = $pg-&gt;lib_dir;
</pre>
<p>Returns the PostgreSQL library directory path. App::Info::RDBMS::PostgreSQL gathers the path from the system call &quot;`pg_config --libdir`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `pg_config --libdir`</dd> 
<dt>error</dt> 
<dd>Cannot find library directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid PostgreSQL library directory</dd>
</dl>
<p><i>so_lib_dir</i></p>

<pre>  my $so_lib_dir = $pg-&gt;so_lib_dir;
</pre>
<p>Returns the PostgreSQL shared object library directory path. App::Info::RDBMS::PostgreSQL gathers the path from the system call &quot;`pg_config --pkglibdir`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `pg_config --pkglibdir`</dd> 
<dt>error</dt> 
<dd>Cannot find shared object library directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid PostgreSQL shared object library directory</dd>
</dl>
<p><i>configure options</i></p>

<pre>  my $configure = $pg-&gt;configure;
</pre>
<p>Returns the options with which the PostgreSQL server was configured. App::Info::RDBMS::PostgreSQL gathers the configure data from the system call &quot;`pg_config --configure`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `pg_config --configure`</dd> 
<dt>error</dt> 
<dd>Cannot find configure information</dd> 
<dt>unknown</dt> 
<dd>Enter PostgreSQL configuration options</dd>
</dl>
<p><i>home_url</i></p>

<pre>  my $home_url = $pg-&gt;home_url;
</pre>
<p>Returns the PostgreSQL home page URL.</p>
<p><i>download_url</i></p>

<pre>  my $download_url = $pg-&gt;download_url;
</pre>
<p>Returns the PostgreSQL download URL.</p>
<p><i>search_exe_names</i></p>

<pre>  my @search_exe_names = $app-&gt;search_exe_names;
</pre>
<p>Returns a list of possible names for <i>pg_config</i> executable. By default, only <i>pg_config</i> is returned (or <i>pg_config.exe</i> on Win32).</p>
<p>Note that this method is not used to search for the PostgreSQL server executable, only <i>pg_config</i>.</p>
<p><i>search_bin_dirs</i></p>

<pre>  my @search_bin_dirs = $app-&gt;search_bin_dirs;
</pre>
<p>Returns a list of possible directories in which to search an executable. Used by the &quot;new()&quot; constructor to find an executable to execute and collect application info. The found directory will also be returned by the &quot;bin_dir&quot; method.</p>
<p>The list of directories by default consists of the path as defined by &quot;File::Spec-&gt;path&quot;, as well as the following directories:</p>
<dl> 
<dt>$ENV{POSTGRES_HOME}/bin (if $ENV{POSTGRES_HOME} exists)</dt> 
 
<dt>$ENV{POSTGRES_LIB}/../bin (if $ENV{POSTGRES_LIB} exists)</dt> 
 
<dt>/usr/local/pgsql/bin</dt> 
 
<dt>/usr/local/postgres/bin</dt> 
 
<dt>/opt/pgsql/bin</dt> 
 
<dt>/usr/local/bin</dt> 
 
<dt>/usr/local/sbin</dt> 
 
<dt>/usr/bin</dt> 
 
<dt>/usr/sbin</dt> 
 
<dt>/bin</dt> 
 
<dt>C:\Program Files\PostgreSQL\bin</dt> 

</dl> <h3>Other Executable Methods</h3>
<p>These methods function just like the &quot;executable()&quot; method, except that they return different executables. PostgreSQL comes with a fair number of them; we provide these methods to provide a path to a subset of them. Each method, when called, checks for an executable in the directory returned by &quot;bin_dir()&quot;. The name of the executable must be one of the names returned by the corresponding &quot;search_*_names&quot; method.</p>
<p>The available executable methods are:</p>
<dl> 
<dt>postgres</dt> 
 
<dt>createdb</dt> 
 
<dt>createlang</dt> 
 
<dt>createuser</dt> 
 
<dt>dropdb</dt> 
 
<dt>droplang</dt> 
 
<dt>dropuser</dt> 
 
<dt>initdb</dt> 
 
<dt>pg_dump</dt> 
 
<dt>pg_dumpall</dt> 
 
<dt>pg_restore</dt> 
 
<dt>postmaster</dt> 
 
<dt>psql</dt> 
 
<dt>vacuumdb</dt> 

</dl>
<p>And the corresponding search names methods are:</p>
<dl> 
<dt>search_postgres_names</dt> 
 
<dt>search_createdb_names</dt> 
 
<dt>search_createlang_names</dt> 
 
<dt>search_createuser_names</dt> 
 
<dt>search_dropd_names</dt> 
 
<dt>search_droplang_names</dt> 
 
<dt>search_dropuser_names</dt> 
 
<dt>search_initdb_names</dt> 
 
<dt>search_pg_dump_names</dt> 
 
<dt>search_pg_dumpall_names</dt> 
 
<dt>search_pg_restore_names</dt> 
 
<dt>search_postmaster_names</dt> 
 
<dt>search_psql_names</dt> 
 
<dt>search_vacuumdb_names</dt> 

</dl>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Looking for executable</dd> 
<dt>confirm</dt> 
<dd>Path to executable?</dd> 
<dt>unknown</dt> 
<dd>Path to executable?</dd>
</dl> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt; based on code by Sam Tregar &lt;sam@tregar.com&gt;.</p> <h2>SEE ALSO</h2>
<p>App::Info documents the event handling interface.</p>
<p>App::Info::RDBMS is the App::Info::RDBMS::PostgreSQL parent class.</p>
<p>DBD::Pg is the DBI driver for connecting to PostgreSQL databases.</p>
<p>&lt;http://www.postgresql.org/&gt; is the PostgreSQL home page.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
