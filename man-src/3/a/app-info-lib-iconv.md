---
title: "App::Info::Lib::Iconv(3)"
name: "app-info-lib-iconv"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-lib-iconv/"
description: "App::Info::Lib::Iconv – Information about libiconv"
---

<p>App::Info::Lib::Iconv – Information about libiconv</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::Lib::Iconv;
  my $iconv = App::Info::Lib::Iconv-&gt;new;
  if ($iconv-&gt;installed) {
      print "App name: ", $iconv-&gt;name, "\n";
      print "Version:  ", $iconv-&gt;version, "\n";
      print "Bin dir:  ", $iconv-&gt;bin_dir, "\n";
  } else {
      print "libiconv is not installed. :-(\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>App::Info::Lib::Iconv supplies information about the libiconv library installed on the local system. It implements all of the methods defined by App::Info::Lib. Methods that trigger events will trigger them only the first time they're called (See App::Info for documentation on handling events). To start over (after, say, someone has installed libiconv) construct a new App::Info::Lib::Iconv object to aggregate new meta data.</p>
<p>Some of the methods trigger the same events. This is due to cross-calling of shared subroutines. However, any one event should be triggered no more than once. For example, although the info event &quot;Searching for 'iconv.h'&quot; is documented for the methods &quot;version()&quot;, &quot;major_version()&quot;, and &quot;minor_version()&quot;, rest assured that it will only be triggered once, by whichever of those four methods is called first.</p> <h2>INTERFACE</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $iconv = App::Info::Lib::Iconv-&gt;new(@params);
</pre>
<p>Returns an App::Info::Lib::Iconv object. See App::Info for a complete description of argument parameters.</p>
<p>When called, &quot;new()&quot; searches the the list of directories returned by the &quot;search_bin_dirs()&quot; method for an executable file with a name returned by the &quot;search_exe_names()&quot; method. If the executable is found, libiconv will be assumed to be installed. Otherwise, most of the object methods will return &quot;undef&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for iconv</dd> 
<dt>unknown</dt> 
<dd>Path to iconv executable?</dd> 
<dt>confirm</dt> 
<dd>Path to iconv executable?</dd>
</dl> <h3>Class Method</h3>
<p><i>key_name</i></p>

<pre>  my $key_name = App::Info::Lib::Iconv-&gt;key_name;
</pre>
<p>Returns the unique key name that describes this class. The value returned is the string &quot;libiconv&quot;.</p> <h3>Object Methods</h3>
<p><i>installed</i></p>

<pre>  print &quot;libiconv is &quot;, ($iconv-&gt;installed ? '' : 'not '),
    &quot;installed.\n&quot;;
</pre>
<p>Returns true if libiconv is installed, and false if it is not. App::Info::Lib::Iconv determines whether libiconv is installed based on the presence or absence of the <i>iconv</i> application, as found when &quot;new()&quot; constructed the object. If libiconv does not appear to be installed, then most of the other object methods will return empty values.</p>
<p><i>name</i></p>

<pre>  my $name = $iconv-&gt;name;
</pre>
<p>Returns the name of the application. In this case, &quot;name()&quot; simply returns the string &quot;libiconv&quot;.</p>
<p><i>version</i></p>

<pre>  my $version = $iconv-&gt;version;
</pre>
<p>Returns the full version number for libiconv. App::Info::Lib::Iconv attempts to parse the version number from the <i>iconv.h</i> file, if it exists.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for 'iconv.h' <p>Searching for include directory</p> </dd> 
<dt>error</dt> 
<dd>Cannot find include directory <p>Cannot find 'iconv.h'</p> <p>Cannot parse version number from file 'iconv.h'</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid libiconv include directory <p>Enter a valid libiconv version number</p> </dd>
</dl>
<p><i>major_version</i></p>

<pre>  my $major_version = $iconv-&gt;major_version;
</pre>
<p>Returns the libiconv major version number. App::Info::Lib::Iconv attempts to parse the version number from the <i>iconv.h</i> file, if it exists. For example, if &quot;version()&quot; returns &quot;1.7&quot;, then this method returns &quot;1&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for 'iconv.h' <p>Searching for include directory</p> </dd> 
<dt>error</dt> 
<dd>Cannot find include directory <p>Cannot find 'iconv.h'</p> <p>Cannot parse version number from file 'iconv.h'</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid libiconv include directory <p>Enter a valid libiconv version number</p> </dd>
</dl>
<p><i>minor_version</i></p>

<pre>  my $minor_version = $iconv-&gt;minor_version;
</pre>
<p>Returns the libiconv minor version number. App::Info::Lib::Iconv attempts to parse the version number from the <i>iconv.h</i> file, if it exists. For example, if &quot;version()&quot; returns &quot;1.7&quot;, then this method returns &quot;7&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for 'iconv.h' <p>Searching for include directory</p> </dd> 
<dt>error</dt> 
<dd>Cannot find include directory <p>Cannot find 'iconv.h'</p> <p>Cannot parse version number from file 'iconv.h'</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid libiconv include directory <p>Enter a valid libiconv version number</p> </dd>
</dl>
<p><i>patch_version</i></p>

<pre>  my $patch_version = $iconv-&gt;patch_version;
</pre>
<p>Since libiconv has no patch number in its version number, this method will always return false.</p>
<p><i>executable</i></p>

<pre>  my $executable = $iconv-&gt;executable;
</pre>
<p>Returns the path to the Iconv executable, which will be defined by one of the names returned by &quot;search_exe_names()&quot;. The executable is searched for in &quot;new()&quot;, so there are no events for this method.</p>
<p><i>bin_dir</i></p>

<pre>  my $bin_dir = $iconv-&gt;bin_dir;
</pre>
<p>Returns the path of the directory in which the <i>iconv</i> application was found when the object was constructed by &quot;new()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for bin directory</dd> 
<dt>error</dt> 
<dd>Cannot find bin directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid libiconv bin directory</dd>
</dl>
<p><i>inc_dir</i></p>

<pre>  my $inc_dir = $iconv-&gt;inc_dir;
</pre>
<p>Returns the directory path in which the file <i>iconv.h</i> was found. App::Info::Lib::Iconv searches for <i>iconv.h</i> in the following directories:</p>
<dl> 
<dt>/usr/local/include</dt> 
 
<dt>/usr/include</dt> 
 
<dt>/sw/include</dt> 

</dl>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for include directory</dd> 
<dt>error</dt> 
<dd>Cannot find include directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid libiconv include directory</dd>
</dl>
<p><i>lib_dir</i></p>

<pre>  my $lib_dir = $iconv-&gt;lib_dir;
</pre>
<p>Returns the directory path in which a libiconv library was found. The search looks for a file with a name returned by &quot;search_lib_names()&quot; in a directory returned by &quot;search_lib_dirs()&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for library directory</dd> 
<dt>error</dt> 
<dd>Cannot find library directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid libiconv library directory</dd>
</dl>
<p><i>so_lib_dir</i></p>

<pre>  my $so_lib_dir = $iconv-&gt;so_lib_dir;
</pre>
<p>Returns the directory path in which a libiconv shared object library was found. The search looks for a file with a name returned by &quot;search_so_lib_names()&quot; in a directory returned by &quot;search_lib_dirs()&quot;.</p>
<p>Returns the directory path in which a libiconv shared object library was found. App::Info::Lib::Iconv searches for these files:</p>
<p>&lt;Events:&gt;</p>
<dl> 
<dt>info</dt> 
<dd>Searching for shared object library directory</dd> 
<dt>error</dt> 
<dd>Cannot find shared object library directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid libiconv shared object library directory</dd>
</dl>
<p><i>home_url</i></p>

<pre>  my $home_url = $iconv-&gt;home_url;
</pre>
<p>Returns the libiconv home page URL.</p>
<p><i>download_url</i></p>

<pre>  my $download_url = $iconv-&gt;download_url;
</pre>
<p>Returns the libiconv download URL.</p>
<p><i>search_exe_names</i></p>

<pre>  my @search_exe_names = $iconv-&gt;search_exe_names;
</pre>
<p>Returns a list of possible names for the Iconv executable. By default, the only name returned is <i>iconv</i> (<i>iconv.exe</i> on Win32).</p>
<p><i>search_bin_dirs</i></p>

<pre>  my @search_bin_dirs = $iconv-&gt;search_bin_dirs;
</pre>
<p>Returns a list of possible directories in which to search an executable. Used by the &quot;new()&quot; constructor to find an executable to execute and collect application info. The found directory will also be returned by the &quot;bin_dir&quot; method. By default, the directories returned are those in your path, followed by these:</p>
<dl> 
<dt><i>/usr/local/bin</i></dt> 
 
<dt><i>/usr/bin</i></dt> 
 
<dt><i>/bin</i></dt> 
 
<dt><i>/sw/bin</i></dt> 
 
<dt><i>/usr/local/sbin</i></dt> 
 
<dt><i>/usr/sbin</i></dt> 
 
<dt><i>/sbin</i></dt> 
 
<dt><i>/sw/sbin</i></dt> 

</dl>
<p><i>search_lib_names</i></p>

<pre>  my @seach_lib_names = $self-&gt;search_lib_nams
</pre>
<p>Returns a list of possible names for library files. Used by &quot;lib_dir()&quot; to search for library files. By default, the list is:</p>
<dl> 
<dt>libiconv3.a</dt> 
 
<dt>libiconv3.la</dt> 
 
<dt>libiconv3.so</dt> 
 
<dt>libiconv3.so.0</dt> 
 
<dt>libiconv3.so.0.0.1</dt> 
 
<dt>libiconv3.dylib</dt> 
 
<dt>libiconv3.0.dylib</dt> 
 
<dt>libiconv3.0.0.1.dylib</dt> 
 
<dt>libiconv.a</dt> 
 
<dt>libiconv.la</dt> 
 
<dt>libiconv.so</dt> 
 
<dt>libiconv.so.0</dt> 
 
<dt>libiconv.so.0.0.1</dt> 
 
<dt>libiconv.dylib</dt> 
 
<dt>libiconv.2.dylib</dt> 
 
<dt>libiconv.2.0.4.dylib</dt> 
 
<dt>libiconv.0.dylib</dt> 
 
<dt>libiconv.0.0.1.dylib</dt> 

</dl>
<p><i>search_so_lib_names</i></p>

<pre>  my @seach_so_lib_names = $self-&gt;search_so_lib_nams
</pre>
<p>Returns a list of possible names for shared object library files. Used by &quot;so_lib_dir()&quot; to search for library files. By default, the list is:</p>
<dl> 
<dt>libiconv3.so</dt> 
 
<dt>libiconv3.so.0</dt> 
 
<dt>libiconv3.so.0.0.1</dt> 
 
<dt>libiconv3.dylib</dt> 
 
<dt>libiconv3.0.dylib</dt> 
 
<dt>libiconv3.0.0.1.dylib</dt> 
 
<dt>libiconv.so</dt> 
 
<dt>libiconv.so.0</dt> 
 
<dt>libiconv.so.0.0.1</dt> 
 
<dt>libiconv.dylib</dt> 
 
<dt>libiconv.0.dylib</dt> 
 
<dt>libiconv.0.0.1.dylib</dt> 

</dl>
<p><i>search_lib_dirs</i></p>

<pre>  my @search_lib_dirs = $iconv-&gt;search_lib_dirs;
</pre>
<p>Returns a list of possible directories in which to search for libraries. By default, it returns all of the paths in the &quot;libsdirs&quot; and &quot;loclibpth&quot; attributes defined by the Perl Config module -- plus <i>/sw/lib</i> (in support of all you Fink users out there).</p>
<p><i>search_inc_names</i></p>

<pre>  my @search_inc_names = $iconv-&gt;search_inc_names;
</pre>
<p>Returns a list of include file names to search for. Used by &quot;inc_dir()&quot; to search for an include file. By default, the only name returned is <i>iconv.h</i>.</p>
<p><i>search_inc_dirs</i></p>

<pre>  my @search_inc_dirs = $iconv-&gt;search_inc_dirs;
</pre>
<p>Returns a list of possible directories in which to search for include files. Used by &quot;inc_dir()&quot; to search for an include file. By default, the directories are:</p>
<dl> 
<dt>/usr/local/include</dt> 
 
<dt>/usr/include</dt> 
 
<dt>/sw/include</dt> 

</dl> <h2>KNOWN ISSUES</h2>
<p>This is a pretty simple class. It's possible that there are more directories that ought to be searched for libraries and includes.</p> <h2>TO DO</h2>
<p>Improve this class by borrowing code from Matt Seargent's AxKit <i>Makefil.PL</i>.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt; based on code by Sam Tregar &lt;sam@tregar.com&gt;.</p> <h2>SEE ALSO</h2>
<p>App::Info, App::Info::Lib, Text::Iconv</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
