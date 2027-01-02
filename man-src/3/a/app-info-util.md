---
title: "App::Info::Util(3)"
name: "app-info-util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-util/"
description: "App::Info::Util – Utility class for App::Info subclasses"
---

<p>App::Info::Util – Utility class for App::Info subclasses</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::Util;
  my $util = App::Info::Util-&gt;new;
  # Subclasses File::Spec.
  my @paths = $util-&gt;paths;
  # First directory that exists in a list.
  my $dir = $util-&gt;first_dir(@paths);
  # First directory that exists in a path.
  $dir = $util-&gt;first_path($ENV{PATH});
  # First file that exists in a list.
  my $file = $util-&gt;first_file('this.txt', '/that.txt', 'C:\\foo.txt');
  # First file found among file base names and directories.
  my $files = ['this.txt', 'that.txt'];
  $file = $util-&gt;first_cat_file($files, @paths);</code></pre><h2>DESCRIPTION</h2>
<p>This class subclasses File::Spec and adds its own methods in order to offer utility methods to App::Info classes. Although intended to be used by App::Info subclasses, in truth App::Info::Util's utility may be considered more general, so feel free to use it elsewhere.</p>
<p>The methods added in addition to the usual File::Spec suspects are designed to facilitate locating files and directories on the file system, as well as searching those files. The assumption is that, in order to provide useful meta data about a given software package, an App::Info subclass must find relevant files and directories and parse them with regular expressions. This class offers methods that simplify those tasks.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $util = App::Info::Util-&gt;new;
</pre>
<p>This is a very simple constructor that merely returns an App::Info::Util object. Since, like its File::Spec super class, App::Info::Util manages no internal data itself, all methods may be used as class methods, if one prefers to. The constructor here is provided merely as a convenience.</p> <h2>OBJECT METHODS</h2>
<p>In addition to all of the methods offered by its super class, File::Spec, App::Info::Util offers the following methods.</p> <h3>first_dir</h3>
<pre>  my @paths = $util-&gt;paths;
  my $dir = $util-&gt;first_dir(@dirs);
</pre>
<p>Returns the first file system directory in @paths that exists on the local file system. Only the first item in @paths that exists as a directory will be returned; any other paths leading to non-directories will be ignored.</p> <h3>first_path</h3>
<pre>  my $path = $ENV{PATH};
  $dir = $util-&gt;first_path($path);
</pre>
<p>Takes the $path string and splits it into a list of directory paths, based on the path delimiter on the local file system. Then calls &quot;first_dir()&quot; to return the first directory in the path list that exists on the local file system. The path delimiter is specified for the following file systems:</p>
<ul> <li>MacOS: &quot;,&quot;</li> <li>MSWin32: &quot;;&quot;</li> <li>os2: &quot;;&quot;</li> <li>VMS: undef <p>This method always returns undef on VMS. Patches welcome.</p> </li> <li>epoc: undef <p>This method always returns undef on epoch. Patches welcome.</p> </li> <li>Unix: &quot;:&quot; <p>All other operating systems are assumed to be Unix-based.</p> </li>
</ul> <h3>first_file</h3>
<pre>  my $file = $util-&gt;first_file(@filelist);
</pre>
<p>Examines each of the files in @filelist and returns the first one that exists on the file system. The file must be a regular file -- directories will be ignored.</p> <h3>first_exe</h3>
<pre>  my $exe = $util-&gt;first_exe(@exelist);
</pre>
<p>Examines each of the files in @exelist and returns the first one that exists on the file system as an executable file. Directories will be ignored.</p> <h3>first_cat_path</h3>
<pre>  my $file = $util-&gt;first_cat_path('ick.txt', @paths);
  $file = $util-&gt;first_cat_path(['this.txt', 'that.txt'], @paths);
</pre>
<p>The first argument to this method may be either a file or directory base name (that is, a file or directory name without a full path specification), or a reference to an array of file or directory base names. The remaining arguments constitute a list of directory paths. &quot;first_cat_path()&quot; processes each of these directory paths, concatenates (by the method native to the local operating system) each of the file or directory base names, and returns the first one that exists on the file system.</p>
<p>For example, let us say that we were looking for a file called either <i>httpd</i> or <i>apache</i>, and it could be in any of the following paths: <i>/usr/local/bin</i>, <i>/usr/bin/</i>, <i>/bin</i>. The method call looks like this:</p>

<pre>  my $httpd = $util-&gt;first_cat_path(['httpd', 'apache'], '/usr/local/bin',
                                    '/usr/bin/', '/bin');
</pre>
<p>If the OS is a Unix variant, &quot;first_cat_path()&quot; will then look for the first file that exists in this order:</p>
<dl> 
<dt>/usr/local/bin/httpd</dt> 
 
<dt>/usr/local/bin/apache</dt> 
 
<dt>/usr/bin/httpd</dt> 
 
<dt>/usr/bin/apache</dt> 
 
<dt>/bin/httpd</dt> 
 
<dt>/bin/apache</dt> 

</dl>
<p>The first of these complete paths to be found will be returned. If none are found, then undef will be returned.</p> <h3>first_cat_dir</h3>
<pre>  my $dir = $util-&gt;first_cat_dir('ick.txt', @paths);
  $dir = $util-&gt;first_cat_dir(['this.txt', 'that.txt'], @paths);
</pre>
<p>Functionally identical to &quot;first_cat_path()&quot;, except that it returns the directory path in which the first file was found, rather than the full concatenated path. Thus, in the above example, if the file found was <i>/usr/bin/httpd</i>, while &quot;first_cat_path()&quot; would return that value, &quot;first_cat_dir()&quot; would return <i>/usr/bin</i> instead.</p> <h3>first_cat_exe</h3>
<pre>  my $exe = $util-&gt;first_cat_exe('ick.exe', @paths);
  $exe = $util-&gt;first_cat_exe(['this.exe', 'that.exe'], @paths);
</pre>
<p>Functionally identical to &quot;first_cat_path()&quot;, except that it returns the full path to the first executable file found, rather than simply the first file found.</p> <h3>search_file</h3>
<pre>  my $file = 'foo.txt';
  my $regex = qr/(text\s+to\s+find)/;
  my $value = $util-&gt;search_file($file, $regex);
</pre>
<p>Opens $file and executes the $regex regular expression against each line in the file. Once the line matches and one or more values is returned by the match, the file is closed and the value or values returned.</p>
<p>For example, say <i>foo.txt</i> contains the line &quot;Version 6.5, patch level 8&quot;, and you need to grab each of the three version parts. All three parts can be grabbed like this:</p>

<pre>  my $regex = qr/Version\s+(\d+)\.(\d+),[^\d]*(\d+)/;
  my @nums = $util-&gt;search_file($file, $regex);
</pre>
<p>Now @nums will contain the values &quot;(6, 5, 8)&quot;. Note that in a scalar context, the above search would yield an array reference:</p>

<pre>  my $regex = qr/Version\s+(\d+)\.(\d+),[^\d]*(\d+)/;
  my $nums = $util-&gt;search_file($file, $regex);
</pre>
<p>So now $nums contains &quot;[6, 5, 8]&quot;. The same does not hold true if the match returns only one value, however. Say <i>foo.txt</i> contains the line &quot;king of the who?&quot;, and you wish to know who the king is king of. Either of the following two calls would get you the data you need:</p>

<pre>  my $minions = $util-&gt;search_file($file, qr/King\s+of\s+(.*)/);
  my @minions = $util-&gt;search_file($file, qr/King\s+of\s+(.*)/);
</pre>
<p>In the first case, because the regular expression contains only one set of parentheses, &quot;search_file()&quot; will simply return that value: $minions contains the string &quot;the who?&quot;. In the latter case, @minions of course contains a single element: &quot;(&quot;the who?&quot;)&quot;.</p>
<p>Note that a regular expression without parentheses -- that is, one that doesn't grab values and put them into $1, $2, etc., will never successfully match a line in this method. You must include something to parenthetically match. If you just want to know the value of what was matched, parenthesize the whole thing and if the value returns, you have a match. Also, if you need to match patterns across lines, try using multiple regular expressions with &quot;multi_search_file()&quot;, instead.</p> <h3>files_in_dir</h3>
<pre>  my @files = $util-&gt;files_in_dir($dir);
     @files = $util-&gt;files_in_dir($dir, $filter);
  my $files = $util-&gt;files_in_dir($dir);
     $files = $util-&gt;files_in_dir($dir, $filter);
</pre>
<p>Returns an list or array reference of all of the files and directories in the file system directory $dir. An optional second argument is a code reference that filters the files. The code reference should examine the $_ for a file name and return true if it's a file that you're interested and false if it's not.</p> <h3>multi_search_file</h3>
<pre>  my @regexen = (qr/(one)/, qr/(two)\s+(three)/);
  my @matches = $util-&gt;multi_search_file($file, @regexen);
</pre>
<p>Like &quot;search_file()&quot;, this method opens $file and parses it for regular expression matches. This method, however, can take a list of regular expressions to look for, and will return the values found for all of them. Regular expressions that match and return multiple values will be returned as array references, while those that match and return a single value will return just that single value.</p>
<p>For example, say you are parsing a file with lines like the following:</p>

<pre>  #define XML_MAJOR_VERSION 1
  #define XML_MINOR_VERSION 95
  #define XML_MICRO_VERSION 2
</pre>
<p>You need to get each of these numbers, but calling &quot;search_file()&quot; for each of them would be wasteful, as each call to &quot;search_file()&quot; opens the file and parses it. With &quot;multi_search_file()&quot;, on the other hand, the file will be opened only once, and, once all of the regular expressions have returned matches, the file will be closed and the matches returned.</p>
<p>Thus the above values can be collected like this:</p>

<pre>  my @regexen = ( qr/XML_MAJOR_VERSION\s+(\d+)$/,
                  qr/XML_MINOR_VERSION\s+(\d+)$/,
                  qr/XML_MICRO_VERSION\s+(\d+)$/ );
  my @nums = $file-&gt;multi_search_file($file, @regexen);
</pre>
<p>The result will be that @nums contains &quot;(1, 95, 2)&quot;. Note that &quot;multi_file_search()&quot; tries to do the right thing by only parsing the file until all of the regular expressions have been matched. Thus, a large file with the values you need near the top can be parsed very quickly.</p>
<p>As with &quot;search_file()&quot;, &quot;multi_search_file()&quot; can take regular expressions that match multiple values. These will be returned as array references. For example, say the file you're parsing has files like this:</p>

<pre>  FooApp Version 4
  Subversion 2, Microversion 6
</pre>
<p>To get all of the version numbers, you can either use three regular expressions, as in the previous example:</p>

<pre>  my @regexen = ( qr/FooApp\s+Version\s+(\d+)$/,
                  qr/Subversion\s+(\d+),/,
                  qr/Microversion\s+(\d$)$/ );
  my @nums = $file-&gt;multi_search_file($file, @regexen);
</pre>
<p>In which case @nums will contain &quot;(4, 2, 6)&quot;. Or, you can use just two regular expressions:</p>

<pre>  my @regexen = ( qr/FooApp\s+Version\s+(\d+)$/,
                  qr/Subversion\s+(\d+),\s+Microversion\s+(\d$)$/ );
  my @nums = $file-&gt;multi_search_file($file, @regexen);
</pre>
<p>In which case @nums will contain &quot;(4, [2, 6])&quot;. Note that the two parentheses that return values in the second regular expression cause the matches to be returned as an array reference.</p> <h3>lib_dirs</h3>
<pre>  my @dirs = $util-&gt;lib_dirs;
</pre>
<p>Returns a list of possible library directories to be searched. These are gathered from the &quot;libsdirs&quot; and &quot;loclibpth&quot; Config settings. These are useful for passing to &quot;first_cat_dir()&quot; to search typical directories for library files.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>App::Info, File::Spec, App::Info::HTTPD::Apache App::Info::RDBMS::PostgreSQL</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
