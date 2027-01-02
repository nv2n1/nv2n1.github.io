---
title: "App::Info::Lib::Expat(3)"
name: "app-info-lib-expat"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-lib-expat/"
description: "App::Info::Lib::Expat – Information about the Expat XML parser"
---

<p>App::Info::Lib::Expat – Information about the Expat XML parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::Lib::Expat;
  my $expat = App::Info::Lib::Expat-&gt;new;
  if ($expat-&gt;installed) {
      print "App name: ", $expat-&gt;name, "\n";
      print "Version:  ", $expat-&gt;version, "\n";
      print "Bin dir:  ", $expat-&gt;bin_dir, "\n";
  } else {
      print "Expat is not installed. :-(\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>App::Info::Lib::Expat supplies information about the Expat XML parser installed on the local system. It implements all of the methods defined by App::Info::Lib. Methods that trigger events will trigger them only the first time they're called (See App::Info for documentation on handling events). To start over (after, say, someone has installed Expat) construct a new App::Info::Lib::Expat object to aggregate new meta data.</p>
<p>Some of the methods trigger the same events. This is due to cross-calling of shared subroutines. However, any one event should be triggered no more than once. For example, although the info event &quot;Searching for 'expat.h'&quot; is documented for the methods &quot;version()&quot;, &quot;major_version()&quot;, &quot;minor_version()&quot;, and &quot;patch_version()&quot;, rest assured that it will only be triggered once, by whichever of those four methods is called first.</p> <h2>INTERFACE</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $expat = App::Info::Lib::Expat-&gt;new(@params);
</pre>
<p>Returns an App::Info::Lib::Expat object. See App::Info for a complete description of argument parameters.</p>
<p>When called, &quot;new()&quot; searches all of the paths returned by the &quot;search_lib_dirs()&quot; method for one of the files returned by the &quot;search_lib_names()&quot; method. If any of is found, then Expat is assumed to be installed. Otherwise, most of the object methods will return &quot;undef&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for Expat libraries</dd> 
<dt>confirm</dt> 
<dd>Path to Expat library directory?</dd> 
<dt>unknown</dt> 
<dd>Path to Expat library directory?</dd>
</dl> <h3>Class Method</h3>
<p><i>key_name</i></p>

<pre>  my $key_name = App::Info::Lib::Expat-&gt;key_name;
</pre>
<p>Returns the unique key name that describes this class. The value returned is the string &quot;Expat&quot;.</p> <h3>Object Methods</h3>
<p><i>installed</i></p>

<pre>  print &quot;Expat is &quot;, ($expat-&gt;installed ? '' : 'not '),
    &quot;installed.\n&quot;;
</pre>
<p>Returns true if Expat is installed, and false if it is not. App::Info::Lib::Expat determines whether Expat is installed based on the presence or absence on the file system of one of the files searched for when &quot;new()&quot; constructed the object. If Expat does not appear to be installed, then most of the other object methods will return empty values.</p>
<p><i>name</i></p>

<pre>  my $name = $expat-&gt;name;
</pre>
<p>Returns the name of the application. In this case, &quot;name()&quot; simply returns the string &quot;Expat&quot;.</p>
<p><i>version</i></p>
<p>Returns the full version number for Expat. App::Info::Lib::Expat attempts parse the version number from the <i>expat.h</i> file, if it exists.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for 'expat.h' <p>Searching for include directory</p> </dd> 
<dt>error</dt> 
<dd>Cannot find include directory <p>Cannot find 'expat.h'</p> <p>Failed to parse version from 'expat.h'</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid Expat include directory <p>Enter a valid Expat version number</p> </dd>
</dl>
<p><i>major_version</i></p>

<pre>  my $major_version = $expat-&gt;major_version;
</pre>
<p>Returns the Expat major version number. App::Info::Lib::Expat attempts to parse the version number from the <i>expat.h</i> file, if it exists. For example, if &quot;version()&quot; returns &quot;1.95.2&quot;, then this method returns &quot;1&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for 'expat.h' <p>Searching for include directory</p> </dd> 
<dt>error</dt> 
<dd>Cannot find include directory <p>Cannot find 'expat.h'</p> <p>Failed to parse version from 'expat.h'</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid Expat include directory <p>Enter a valid Expat major version number</p> </dd>
</dl>
<p><i>minor_version</i></p>

<pre>  my $minor_version = $expat-&gt;minor_version;
</pre>
<p>Returns the Expat minor version number. App::Info::Lib::Expat attempts to parse the version number from the <i>expat.h</i> file, if it exists. For example, if &quot;version()&quot; returns &quot;1.95.2&quot;, then this method returns &quot;95&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for 'expat.h' <p>Searching for include directory</p> </dd> 
<dt>error</dt> 
<dd>Cannot find include directory <p>Cannot find 'expat.h'</p> <p>Failed to parse version from 'expat.h'</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid Expat include directory <p>Enter a valid Expat minor version number</p> </dd>
</dl>
<p><i>patch_version</i></p>

<pre>  my $patch_version = $expat-&gt;patch_version;
</pre>
<p>Returns the Expat patch version number. App::Info::Lib::Expat attempts to parse the version number from the <i>expat.h</i> file, if it exists. For example, &quot;version()&quot; returns &quot;1.95.2&quot;, then this method returns &quot;2&quot;.</p>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for 'expat.h' <p>Searching for include directory</p> </dd> 
<dt>error</dt> 
<dd>Cannot find include directory <p>Cannot find 'expat.h'</p> <p>Failed to parse version from 'expat.h'</p> </dd> 
<dt>unknown</dt> 
<dd>Enter a valid Expat include directory <p>Enter a valid Expat patch version number</p> </dd>
</dl>
<p><i>bin_dir</i></p>

<pre>  my $bin_dir = $expat-&gt;bin_dir;
</pre>
<p>Since Expat includes no binaries, this method always returns false.</p>
<p><i>executable</i></p>

<pre>  my $executable = $expat-&gt;executable;
</pre>
<p>Since Expat includes no executable program, this method always returns false.</p>
<p><i>inc_dir</i></p>

<pre>  my $inc_dir = $expat-&gt;inc_dir;
</pre>
<p>Returns the directory path in which the file <i>expat.h</i> was found. App::Info::Lib::Expat searches for <i>expat.h</i> in the following directories:</p>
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
<dd>Enter a valid Expat include directory</dd>
</dl>
<p><i>lib_dir</i></p>

<pre>  my $lib_dir = $expat-&gt;lib_dir;
</pre>
<p>Returns the directory path in which a Expat library was found. The files and paths searched are as described for the &quot;new&quot; constructor, as are the events.</p>
<p><i>so_lib_dir</i></p>

<pre>  my $so_lib_dir = $expat-&gt;so_lib_dir;
</pre>
<p>Returns the directory path in which a Expat shared object library was found. It searches all of the paths in the &quot;libsdirs&quot; and &quot;loclibpth&quot; attributes defined by the Perl Config module -- plus <i>/sw/lib</i> (for all you Fink fans) -- for one of the following files:</p>
<dl> 
<dt>libexpat.so</dt> 
 
<dt>libexpat.so.0</dt> 
 
<dt>libexpat.so.0.0.1</dt> 
 
<dt>libexpat.dylib</dt> 
 
<dt>libexpat.0.dylib</dt> 
 
<dt>libexpat.0.0.1.dylib</dt> 

</dl>
<p><b>Events:</b></p>
<dl> 
<dt>info</dt> 
<dd>Searching for shared object library directory</dd> 
<dt>error</dt> 
<dd>Cannot find shared object library directory</dd> 
<dt>unknown</dt> 
<dd>Enter a valid Expat shared object library directory</dd>
</dl>
<p><i>home_url</i></p>

<pre>  my $home_url = $expat-&gt;home_url;
</pre>
<p>Returns the libexpat home page URL.</p>
<p><i>download_url</i></p>

<pre>  my $download_url = $expat-&gt;download_url;
</pre>
<p>Returns the libexpat download URL.</p>
<p><i>search_lib_names</i></p>

<pre>  my @seach_lib_names = $self-&gt;search_lib_nams
</pre>
<p>Returns a list of possible names for library files. Used by &quot;lib_dir()&quot; to search for library files. By default, the list is:</p>
<dl> 
<dt>libexpat.a</dt> 
 
<dt>libexpat.la</dt> 
 
<dt>libexpat.so</dt> 
 
<dt>libexpat.so.0</dt> 
 
<dt>libexpat.so.0.0.1</dt> 
 
<dt>libexpat.dylib</dt> 
 
<dt>libexpat.0.dylib</dt> 
 
<dt>libexpat.0.0.1.dylib</dt> 

</dl>
<p><i>search_so_lib_names</i></p>

<pre>  my @seach_so_lib_names = $self-&gt;search_so_lib_nams
</pre>
<p>Returns a list of possible names for shared object library files. Used by &quot;so_lib_dir()&quot; to search for library files. By default, the list is:</p>
<dl> 
<dt>libexpat.so</dt> 
 
<dt>libexpat.so.0</dt> 
 
<dt>libexpat.so.0.0.1</dt> 
 
<dt>libexpat.dylib</dt> 
 
<dt>libexpat.0.dylib</dt> 
 
<dt>libexpat.0.0.1.dylib</dt> 

</dl>
<p><i>search_lib_dirs</i></p>

<pre>  my @search_lib_dirs = $expat-&gt;search_lib_dirs;
</pre>
<p>Returns a list of possible directories in which to search for libraries. By default, it returns all of the paths in the &quot;libsdirs&quot; and &quot;loclibpth&quot; attributes defined by the Perl Config module -- plus <i>/sw/lib</i> (in support of all you Fink users out there).</p>
<p><i>search_inc_names</i></p>

<pre>  my @search_inc_names = $expat-&gt;search_inc_names;
</pre>
<p>Returns a list of include file names to search for. Used by &quot;inc_dir()&quot; to search for an include file. By default, the only name returned is <i>expat.h</i>.</p>
<p><i>search_inc_dirs</i></p>

<pre>  my @search_inc_dirs = $expat-&gt;search_inc_dirs;
</pre>
<p>Returns a list of possible directories in which to search for include files. Used by &quot;inc_dir()&quot; to search for an include file. By default, the directories are:</p>
<dl> 
<dt>/usr/local/include</dt> 
 
<dt>/usr/include</dt> 
 
<dt>/sw/include</dt> 

</dl> <h2>KNOWN ISSUES</h2>
<p>This is a pretty simple class. It's possible that there are more directories that ought to be searched for libraries and includes. And if anyone knows how to get the version numbers, let me know!</p>
<p>The format of the version number seems to have changed recently (1.95.1-2), and now I don't know where to find the version number. Patches welcome.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt; based on code by Sam Tregar &lt;sam@tregar.com&gt; that Sam, in turn, borrowed from Clark Cooper's XML::Parser module.</p> <h2>SEE ALSO</h2>
<p>App::Info documents the event handling interface.</p>
<p>App::Info::Lib is the App::Info::Lib::Expat parent class.</p>
<p>XML::Parser uses Expat to parse XML.</p>
<p>Config provides Perl configure-time information used by App::Info::Lib::Expat to locate Expat libraries and files.</p>
<p>&lt;http://expat.sourceforge.net/&gt; is the Expat home page.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
