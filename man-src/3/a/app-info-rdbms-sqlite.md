---
title: "App::Info::RDBMS::SQLite(3)"
name: "app-info-rdbms-sqlite"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-rdbms-sqlite/"
description: "App::Info::RDBMS::SQLite – Information about SQLite"
---

<p>App::Info::RDBMS::SQLite – Information about SQLite</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::RDBMS::SQLite;
  my $sqlite = App::Info::RDBMS::SQLite-&gt;new;
  if ($sqlite-&gt;installed) {
      print "App name: ", $sqlite-&gt;name, "\n";
      print "Version:  ", $sqlite-&gt;version, "\n";
      print "Bin dir:  ", $sqlite-&gt;bin_dir, "\n";
  } else {
      print "SQLite is not installed. :-(\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>App::Info::RDBMS::SQLite supplies information about the SQLite application installed on the local system. It implements all of the methods defined by App::Info::RDBMS. Methods that trigger events will trigger them only the first time they're called (See App::Info for documentation on handling events). To start over (after, say, someone has installed SQLite) construct a new App::Info::RDBMS::SQLite object to aggregate new meta data.</p>
<p>Some of the methods trigger the same events. This is due to cross-calling of shared subroutines. However, any one event should be triggered no more than once. For example, although the info event &quot;Executing `pg_config --version`&quot; is documented for the methods &quot;name()&quot;, &quot;version()&quot;, &quot;major_version()&quot;, &quot;minor_version()&quot;, and &quot;patch_version()&quot;, rest assured that it will only be triggered once, by whichever of those four methods is called first.</p> <h2>INTERFACE</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $sqlite = App::Info::RDBMS::SQLite-&gt;new(@params);
</pre>
<p>Returns an App::Info::RDBMS::SQLite object. See App::Info for a complete description of argument parameters.</p>
<p>When it called, &quot;new()&quot; searches the directories returned by <i>search_bin_dirs</i> for an executable with a name returned by &quot;search_exe_names&quot;. If found, it will be called by the object methods below to gather the data necessary for each. If it cannot be found, then &quot;new()&quot; will attempt to load DBD::SQLite or DBD::SQLite2. These DBI drivers have SQLite embedded in them but do not install the application. If these fail, then SQLite is assumed not to be installed, and each of the object methods will return &quot;undef&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Looking for SQLite.</dd> 
<dt>confirm</dt> 
<dd>Path to SQLite executable?</dd> 
<dt>unknown</dt> 
<dd>Path to SQLite executable?</dd>
</dl> <h3>Class Method</h3>
<p><i>key_name</i></p>

<pre>  my $key_name = App::Info::RDBMS::SQLite-&gt;key_name;
</pre>
<p>Returns the unique key name that describes this class. The value returned is the string &quot;SQLite&quot;.</p> <h3>Object Methods</h3>
<p><i>installed</i></p>

<pre>  print &quot;SQLite is &quot;, ($sqlite-&gt;installed ? '' : 'not '), &quot;installed.\n&quot;;
</pre>
<p>Returns true if SQLite is installed, and false if it is not.</p>
<p>App::Info::RDBMS::SQLite determines whether SQLite is installed based on the presence or absence of the <i>sqlite3</i> or <i>sqlite</i> application on the file system as found when &quot;new()&quot; constructed the object. If SQLite does not appear to be installed, then all of the other object methods will return empty values.</p>
<p><i>name</i></p>

<pre>  my $name = $sqlite-&gt;name;
</pre>
<p>Returns the name of the application. App::Info::RDBMS::SQLite simply returns the value returned by &quot;key_name&quot; if SQLite is installed, and &quot;undef&quot; if it is not installed.</p>
<p><i>version</i></p>

<pre>  my $version = $sqlite-&gt;version;
</pre>
<p>Returns the SQLite version number. App::Info::RDBMS::SQLite parses the version number from the system call &quot;`sqlite -version`&quot; or retrieves it from DBD::SQLite.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `sqlite -version`</dd> 
<dt>error</dt> 
<dd>Failed to find SQLite version with `sqlite -version` <p>Failed to retrieve SQLite version from DBD::SQLite</p> <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse SQLite version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid SQLite version number</dd>
</dl>
<p><i>major version</i></p>

<pre>  my $major_version = $sqlite-&gt;major_version;
</pre>
<p>Returns the SQLite major version number. App::Info::RDBMS::SQLite parses the version number from the system call &quot;`sqlite -version`&quot; or retrieves it from DBD::SQLite. For example, if &quot;version()&quot; returns &quot;3.0.8&quot;, then this method returns &quot;3&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `sqlite -version`</dd> 
<dt>error</dt> 
<dd>Failed to find SQLite version with `sqlite -version` <p>Failed to retrieve SQLite version from DBD::SQLite</p> <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse SQLite version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid SQLite version number</dd>
</dl>
<p><i>minor version</i></p>

<pre>  my $minor_version = $sqlite-&gt;minor_version;
</pre>
<p>Returns the SQLite minor version number. App::Info::RDBMS::SQLite parses the version number from the system call &quot;`sqlite -version`&quot; or retrieves it from DBD::SQLite. For example, if &quot;version()&quot; returns &quot;3.0.8&quot;, then this method returns &quot;0&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `sqlite -version`</dd> 
<dt>error</dt> 
<dd>Failed to find SQLite version with `sqlite -version` <p>Failed to retrieve SQLite version from DBD::SQLite</p> <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse SQLite version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid SQLite version number</dd>
</dl>
<p><i>patch version</i></p>

<pre>  my $patch_version = $sqlite-&gt;patch_version;
</pre>
<p>Returns the SQLite patch version number. App::Info::RDBMS::SQLite parses the version number from the system call &quot;`sqlite -version`&quot; or retrieves it from DBD::SQLite. For example, if &quot;version()&quot; returns &quot;3.0.8&quot;, then this method returns &quot;8&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `sqlite -version`</dd> 
<dt>error</dt> 
<dd>Failed to find SQLite version with `sqlite -version` <p>Failed to retrieve SQLite version from DBD::SQLite</p> <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse SQLite version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid SQLite version number</dd>
</dl>
<p><i>executable</i></p>

<pre>  my $executable = $sqlite-&gt;executable;
</pre>
<p>Returns the path to the SQLite executable, usually <i>sqlite3</i> or <i>sqlite</i>, which will be defined by one of the names returned by&quot;search_exe_names()&quot;. The executable is searched for in &quot;new()&quot;, so there are no events for this method.</p>
<p><i>bin_dir</i></p>

<pre>  my $bin_dir = $sqlite-&gt;bin_dir;
</pre>
<p>Returns the SQLite binary directory path. App::Info::RDBMS::SQLite simply retrieves it as the directory part of the path to the SQLite executable.</p>
<p><i>lib_dir</i></p>

<pre>  my $lib_dir = $expat-&gt;lib_dir;
</pre>
<p>Returns the directory path in which an SQLite library was found. The directory path will be one of the values returned by &quot;search_lib_dirs()&quot;, where a file with a name as returned by &quot;search_lib_names()&quot; was found. No search is performed if SQLite is not installed or if only DBD::SQLite is installed.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for shared object library directory</dd> 
<dt>error</dt> 
<dd>Cannot find shared object library directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid Expat shared object library directory</dd>
</dl>
<p><i>so_lib_dir</i></p>

<pre>  my $so_lib_dir = $expat-&gt;so_lib_dir;
</pre>
<p>Returns the directory path in which an SQLite shared object library was found. The directory path will be one of the values returned by &quot;search_lib_dirs()&quot;, where a file with a name as returned by &quot;search_so_lib_names()&quot; was found. No search is performed if SQLite is not installed or if only DBD::SQLite is installed.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for shared object library directory</dd> 
<dt>error</dt> 
<dd>Cannot find shared object library directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid Expat shared object library directory</dd>
</dl>
<p><i>inc_dir</i></p>

<pre>  my $inc_dir = $sqlite-&gt;inc_dir;
</pre>
<p>Returns the directory path in which an SQLite include file was found. The directory path will be one of the values returned by &quot;search_inc_dirs()&quot;, where a file with a name as returned by &quot;search_inc_names()&quot; was found. No search is performed if SQLite is not installed or if only DBD::SQLite is installed.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for include directory</dd> 
<dt>error</dt> 
<dd>Cannot find include directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid SQLite include directory</dd>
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

<pre>  my @search_exe_names = $sqlite-&gt;search_exe_names;
</pre>
<p>Returns a list of possible names for the SQLite executable. The names are <i>sqlite3</i> and <i>sqlite</i> by default (<i>sqlite3.exe</i> and <i>sqlite.exe</i> on Win32).</p>
<p><i>search_bin_dirs</i></p>

<pre>  my @search_bin_dirs = $sqlite-&gt;search_bin_dirs;
</pre>
<p>Returns a list of possible directories in which to search an executable. Used by the &quot;new()&quot; constructor to find an executable to execute and collect application info. The found directory will also be returned by the &quot;bin_dir&quot; method.</p>
<p><i>search_lib_names</i></p>

<pre>  my @seach_lib_names = $self-&gt;search_lib_nams
</pre>
<p>Returns a list of possible names for library files. Used by &quot;lib_dir()&quot; to search for library files. By default, the list is:</p>
<dl> 
<dt>libsqlite3.a</dt> 
 
<dt>libsqlite3.la</dt> 
 
<dt>libsqlite3.so</dt> 
 
<dt>libsqlite3.so.0</dt> 
 
<dt>libsqlite3.so.0.0.1</dt> 
 
<dt>libsqlite3.dylib</dt> 
 
<dt>libsqlite3.0.dylib</dt> 
 
<dt>libsqlite3.0.0.1.dylib</dt> 
 
<dt>libsqlite.a</dt> 
 
<dt>libsqlite.la</dt> 
 
<dt>libsqlite.so</dt> 
 
<dt>libsqlite.so.0</dt> 
 
<dt>libsqlite.so.0.0.1</dt> 
 
<dt>libsqlite.dylib</dt> 
 
<dt>libsqlite.0.dylib</dt> 
 
<dt>libsqlite.0.0.1.dylib</dt> 

</dl>
<p><i>search_so_lib_names</i></p>

<pre>  my @seach_so_lib_names = $self-&gt;search_so_lib_nams
</pre>
<p>Returns a list of possible names for shared object library files. Used by &quot;so_lib_dir()&quot; to search for library files. By default, the list is:</p>
<dl> 
<dt>libsqlite3.so</dt> 
 
<dt>libsqlite3.so.0</dt> 
 
<dt>libsqlite3.so.0.0.1</dt> 
 
<dt>libsqlite3.dylib</dt> 
 
<dt>libsqlite3.0.dylib</dt> 
 
<dt>libsqlite3.0.0.1.dylib</dt> 
 
<dt>libsqlite.so</dt> 
 
<dt>libsqlite.so.0</dt> 
 
<dt>libsqlite.so.0.0.1</dt> 
 
<dt>libsqlite.dylib</dt> 
 
<dt>libsqlite.0.dylib</dt> 
 
<dt>libsqlite.0.0.1.dylib</dt> 

</dl>
<p><i>search_lib_dirs</i></p>

<pre>  my @search_lib_dirs = $sqlite-&gt;search_lib_dirs;
</pre>
<p>Returns a list of possible directories in which to search for libraries. By default, it returns all of the paths in the &quot;libsdirs&quot; and &quot;loclibpth&quot; attributes defined by the Perl Config module -- plus <i>/sw/lib</i> (in support of all you Fink users out there).</p>
<p><i>search_inc_names</i></p>

<pre>  my @search_inc_names = $sqlite-&gt;search_inc_names;
</pre>
<p>Returns a list of include file names to search for. Used by &quot;inc_dir()&quot; to search for an include file. By default, the names are <i>sqlite3.h</i> and <i>sqlite.h</i>.</p>
<p><i>search_inc_dirs</i></p>

<pre>  my @search_inc_dirs = $sqlite-&gt;search_inc_dirs;
</pre>
<p>Returns a list of possible directories in which to search for include files. Used by &quot;inc_dir()&quot; to search for an include file. By default, the directories are:</p>
<dl> 
<dt>/usr/local/include</dt> 
 
<dt>/usr/include</dt> 
 
<dt>/sw/include</dt> 

</dl> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>App::Info documents the event handling interface.</p>
<p>App::Info::RDBMS is the App::Info::RDBMS parent class from which App::Info::RDBMS::SQLite inherits.</p>
<p>DBD::SQLite is the DBI driver for connecting to SQLite databases.</p>
<p>&lt;http://www.sqlite.org/&gt; is the SQLite home page.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2004-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
