---
title: "App::Info::Lib::OSSPUUID(3)"
name: "app-info-lib-osspuuid"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-lib-osspuuid/"
description: "App::Info::Lib::OSSPUUID – Information about the OSSP UUID library"
---

<p>App::Info::Lib::OSSPUUID – Information about the OSSP UUID library</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::Lib::OSSPUUID;
  my $uuid = App::Info::Lib::OSSPUUID-&gt;new;
  if ($uuid-&gt;installed) {
      print "App name: ", $uuid-&gt;name, "\n";
      print "Version:  ", $uuid-&gt;version, "\n";
      print "Bin dir:  ", $uuid-&gt;bin_dir, "\n";
  } else {
      print "Expat is not installed. :-(\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>App::Info::Lib::OSSPUUID supplies information about the OSSP UUID library installed on the local system. It implements all of the methods defined by App::Info::Lib. Methods that trigger events will trigger them only the first time they're called (See App::Info for documentation on handling events). To start over (after, say, someone has installed the OSSP UUID library) construct a new App::Info::Lib::OSSPUUID object to aggregate new meta data.</p>
<p>Some of the methods trigger the same events. This is due to cross-calling of shared subroutines. However, any one event should be triggered no more than once. For example, although the info event &quot;Executing `uuid-config --version`&quot; is documented for the methods &quot;name()&quot; &quot;version()&quot;, &quot;major_version()&quot;, &quot;minor_version()&quot;, and &quot;patch_version()&quot;, rest assured that it will only be triggered once, by whichever of those four methods is called first.</p> <h2>INTERFACE</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $expat = App::Info::Lib::OSSPUUID-&gt;new(@params);
</pre>
<p>Returns an App::Info::Lib::OSSPUUID object. See App::Info for a complete description of argument parameters.</p>
<p>When called, &quot;new()&quot; searches all of the paths returned by the &quot;search_lib_dirs()&quot; method for one of the files returned by the &quot;search_lib_names()&quot; method. If any of is found, then the OSSP UUID library is assumed to be installed. Otherwise, most of the object methods will return &quot;undef&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Looking for uuid-config</dd> 
<dt>confirm</dt> 
<dd>Path to uuid-config?</dd> 
<dt>unknown</dt> 
<dd>Path to uuid-config?</dd>
</dl> <h3>Class Method</h3>
<p><i>key_name</i></p>

<pre>  my $key_name = App::Info::Lib::OSSPUUID-&gt;key_name;
</pre>
<p>Returns the unique key name that describes this class. The value returned is the string &quot;OSSP UUID&quot;.</p> <h3>Object Methods</h3>
<p><i>installed</i></p>

<pre>  print &quot;UUID is &quot;, ($uuid-&gt;installed ? '' : 'not '), &quot;installed.\n&quot;;
</pre>
<p>Returns true if the OSSP UUID library is installed, and false if it is not. App::Info::Lib::OSSPUUID determines whether the library is installed based on the presence or absence on the file system of the &quot;uuid-config&quot; application, searched for when &quot;new()&quot; constructed the object. If the OSSP UUID library does not appear to be installed, then most of the other object methods will return empty values.</p>
<p><i>name</i></p>

<pre>  my $name = $uuid-&gt;name;
</pre>
<p>Returns the name of the library. App::Info::Lib::OSSPUUID parses the name from the system call &quot;`uuid-config --version`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --version`</dd> 
<dt>error</dt> 
<dd>Failed to find OSSP UUID version with `uuid-config --version` <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse OSSP UUID version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid OSSP UUID version number</dd>
</dl>
<p><i>version</i></p>

<pre>  my $version = $uuid-&gt;version;
</pre>
<p>Returns the OSSP UUID version number. App::Info::Lib::OSSPUUID parses the version number from the system call &quot;`uuid-config --version`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --version`</dd> 
<dt>error</dt> 
<dd>Failed to find OSSP UUID version with `uuid-config --version` <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse OSSP UUID version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid OSSP UUID version number</dd>
</dl>
<p><i>major version</i></p>

<pre>  my $major_version = $uuid-&gt;major_version;
</pre>
<p>Returns the OSSP UUID library major version number. App::Info::Lib::OSSPUUID parses the major version number from the system call &quot;`uuid-config --version`&quot;. For example, if &quot;version()&quot; returns &quot;1.3.0&quot;, then this method returns &quot;1&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --version`</dd> 
<dt>error</dt> 
<dd>Failed to find OSSP UUID version with `uuid-config --version` <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse OSSP UUID version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid OSSP UUID major version number</dd>
</dl>
<p><i>minor version</i></p>

<pre>  my $minor_version = $uuid-&gt;minor_version;
</pre>
<p>Returns the OSSP UUID library minor version number. App::Info::Lib::OSSPUUID parses the minor version number from the system call &quot;`uuid-config --version`&quot;. For example, if &quot;version()&quot; returns &quot;1.3.0&quot;, then this method returns &quot;3&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --version`</dd> 
<dt>error</dt> 
<dd>Failed to find OSSP UUID version with `uuid-config --version` <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse OSSP UUID version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid OSSP UUID minor version number</dd>
</dl>
<p><i>patch version</i></p>

<pre>  my $patch_version = $uuid-&gt;patch_version;
</pre>
<p>Returns the OSSP UUID library patch version number. App::Info::Lib::OSSPUUID parses the patch version number from the system call &quot;`uuid-config --version`&quot;. For example, if &quot;version()&quot; returns &quot;1.3.0&quot;, then this method returns &quot;0&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --version`</dd> 
<dt>error</dt> 
<dd>Failed to find OSSP UUID version with `uuid-config --version` <p>Unable to parse name from string</p> <p>Unable to parse version from string</p> <p>Failed to parse OSSP UUID version parts from string</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid OSSP UUID minor version number</dd>
</dl>
<p><i>executable</i></p>

<pre>  my $exe = $uuid-&gt;executable;
</pre>
<p>Returns the full path to the OSSP UUID executable, which is named <i>uuid</i>. This method does not use the executable names returned by &quot;search_exe_names()&quot;; those executable names are used to search for <i>uuid-config</i> only (in &quot;new()&quot;).</p>
<p>When it called, &quot;executable()&quot; checks for an executable named <i>uuid</i> in the directory returned by &quot;bin_dir()&quot;.</p>
<p>Note that &quot;executable()&quot; is simply an alias for &quot;uuid()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Looking for uuid executable</dd> 
<dt>confirm</dt> 
<dd>Path to uuid executable?</dd> 
<dt>unknown</dt> 
<dd>Path to uuid executable?</dd>
</dl>
<p><i>bin_dir</i></p>

<pre>  my $bin_dir = $uuid-&gt;bin_dir;
</pre>
<p>Returns the OSSP UUID binary directory path. App::Info::Lib::OSSPUUID gathers the path from the system call &quot;`uuid-config --bindir`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --bindir`</dd> 
<dt>error</dt> 
<dd>Cannot find bin directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid OSSP UUID bin directory</dd>
</dl>
<p><i>inc_dir</i></p>

<pre>  my $inc_dir = $uuid-&gt;inc_dir;
</pre>
<p>Returns the OSSP UUID include directory path. App::Info::Lib::OSSPUUID gathers the path from the system call &quot;`uuid-config --includedir`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --includedir`</dd> 
<dt>error</dt> 
<dd>Cannot find include directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid OSSP UUID include directory</dd>
</dl>
<p><i>lib_dir</i></p>

<pre>  my $lib_dir = $uuid-&gt;lib_dir;
</pre>
<p>Returns the OSSP UUID library directory path. App::Info::Lib::OSSPUUID gathers the path from the system call &quot;`uuid-config --libdir`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --libdir`</dd> 
<dt>error</dt> 
<dd>Cannot find library directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid OSSP UUID library directory</dd>
</dl>
<p><i>so_lib_dir</i></p>

<pre>  my $so_lib_dir = $uuid-&gt;so_lib_dir;
</pre>
<p>Returns the OSSP UUID shared object library directory path. This is actually just an alias for &quot;lib_dir()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --libdir`</dd> 
<dt>error</dt> 
<dd>Cannot find library directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid OSSP UUID library directory</dd>
</dl>
<p><i>cflags</i></p>

<pre>  my $configure = $uuid-&gt;cflags;
</pre>
<p>Returns the C flags used when compiling the OSSP UUID library. App::Info::Lib::OSSPUUID gathers the configure data from the system call &quot;`uuid-config --cflags`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --configure`</dd> 
<dt>error</dt> 
<dd>Cannot find configure information</dd> 
<dt>unknown</dt> 
<dd>Enter OSSP UUID configuration options</dd>
</dl>
<p><i>ldflags</i></p>

<pre>  my $configure = $uuid-&gt;ldflags;
</pre>
<p>Returns the LD flags used when compiling the OSSP UUID library. App::Info::Lib::OSSPUUID gathers the configure data from the system call &quot;`uuid-config --ldflags`&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Executing `uuid-config --configure`</dd> 
<dt>error</dt> 
<dd>Cannot find configure information</dd> 
<dt>unknown</dt> 
<dd>Enter OSSP UUID configuration options</dd>
</dl>
<p><i>perl_module</i></p>

<pre>  my $bool = $uuid-&gt;perl_module;
</pre>
<p>Return true if &quot;OSSP::uuid&quot; is installed and can be loaded, and false if not. &quot;OSSP::uuid&quot; must be able to be loaded by the currently running instance of the Perl interpreter.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Loading OSSP::uuid</dd>
</dl>
<p><i>home_url</i></p>

<pre>  my $home_url = $uuid-&gt;home_url;
</pre>
<p>Returns the OSSP UUID home page URL.</p>
<p><i>download_url</i></p>

<pre>  my $download_url = $uuid-&gt;download_url;
</pre>
<p>Returns the OSSP UUID download URL.</p>
<p><i>search_exe_names</i></p>

<pre>  my @search_exe_names = $app-&gt;search_exe_names;
</pre>
<p>Returns a list of possible names for <i>uuid-config</i> executable. By default, only <i>uuid-config</i> is returned (or <i>uuid-config.exe</i> on Win32).</p>
<p>Note that this method is not used to search for the OSSP UUID server executable, only <i>uuid-config</i>.</p>
<p><i>search_bin_dirs</i></p>

<pre>  my @search_bin_dirs = $app-&gt;search_bin_dirs;
</pre>
<p>Returns a list of possible directories in which to search an executable. Used by the &quot;new()&quot; constructor to find an executable to execute and collect application info. The found directory will also be returned by the &quot;bin_dir&quot; method.</p>
<p>The list of directories by default consists of the path as defined by &quot;File::Spec-&gt;path&quot;, as well as the following directories:</p>
<dl> 
<dt>/usr/local/bin</dt> 
 
<dt>/usr/local/sbin</dt> 
 
<dt>/usr/bin</dt> 
 
<dt>/usr/sbin</dt> 
 
<dt>/bin</dt> 
 
<dt>C:\Program Files\uid\bin</dt> 

</dl> <h3>Other Executable Methods</h3>
<p>These methods function just like the &quot;executable()&quot; method, except that they return different executables. OSSP UUID comes with a fair number of them; we provide these methods to provide a path to a subset of them. Each method, when called, checks for an executable in the directory returned by &quot;bin_dir()&quot;. The name of the executable must be one of the names returned by the corresponding &quot;search_*_names&quot; method.</p>
<p>The available executable methods are:</p>
<dl> 
<dt>uuid</dt> 
 
<dt>uuid_config</dt> 

</dl>
<p>And the corresponding search names methods are:</p>
<dl> 
<dt>search_postgres_names</dt> 
 
<dt>search_createdb_names</dt> 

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
<p>David E. Wheeler &lt;david@justatheory.com&gt;.</p> <h2>SEE ALSO</h2>
<p>App::Info documents the event handling interface.</p>
<p>App::Info::Lib is the App::Info::Lib::Expat parent class.</p>
<p>OSSP::uuid is the Perl interface to the OSSP UUID library.</p>
<p>&lt;http://www.ossp.org/pkg/lib/uuid/&gt; is the OSSP UUID home page.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
