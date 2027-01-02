---
title: "File::Fu(3)"
name: "file-fu"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-fu/"
description: "File::Fu – file and directory objects"
---

<p>File::Fu – file and directory objects</p> <h2>SYNOPSIS</h2>
<p>The directory constructor:</p><pre><code>  use File::Fu;
  my $dir = File::Fu-&gt;dir("bar");
  print "$dir\n"; # 'bar/'
  my $file = $dir + 'bar.txt';
  print "$file\n"; # 'bar/bar.txt'
  my $d2 = $dir % 'baz'; # 'barbaz/'
  my $d3 = $dir / 'bat'; # 'bar/bat/'
  my $file2 = $dir / 'bat' + 'foo.txt'; # 'bar/bat/foo.txt'</code></pre><p>The file constructor:</p><pre><code>  my $file = File::Fu-&gt;file("foo");
  $file-&gt;e and warn "$file exists";
  $file-&gt;l and warn "$file is a link";
  warn "file is in ", $file-&gt;dir;</code></pre><h2>ABOUT</h2>
<p>This class provides the toplevel interface to File::Fu directory and file objects, with operator overloading which allows precise path composition and support for most builtin methods, as well as creation of temporary files/directories, finding files, and more.</p>
<p>The interface and style are quite different than the perl builtins or File::Spec. The syntax is concise. Errors are thrown with <b>croak()</b>, so you never need to check a return code.</p> <h2>Constructors</h2>
<p>The actual objects are in the 'Dir' and 'File' sub-namespaces.</p> <h3>dir</h3>
<pre>  my $dir = File::Fu-&gt;dir($path);
</pre>
<p>See &quot;new&quot; in File::Fu::Dir</p> <h3>file</h3>
<pre>  my $file = File::Fu-&gt;file($path);
</pre>
<p>See &quot;new&quot; in File::Fu::File</p> <h2>Class Constants</h2> <h3>tmp</h3>
<p>Your system's '/tmp/' directory (or equivalent of that.)</p>

<pre>  my $dir = File::Fu-&gt;tmp;
</pre> <h3>home</h3>
<p>User's $HOME directory.</p>

<pre>  my $dir = File::Fu-&gt;home;
</pre> <h3>program_name</h3>
<p>The absolute name of your program. This will be relative from the time File::Fu was loaded. It dies if the name is '-e'.</p>

<pre>  my $prog = File::Fu-&gt;program_name;
</pre>
<p>If File::Fu was loaded after a chdir and the $0 was relative, calling <b>program_name()</b> throws an error. (Unless you set $0 correctly before requiring File::Fu.)</p> <h3>program_dir</h3>
<p>Returns what typically corresponds to <b>program_name()</b>-&gt;dirname, but just the compile-time <b>cwd()</b> when $0 is -e/-E.</p>

<pre>  my $dir = File::Fu-&gt;program_dir;
</pre> <h2>Class Methods</h2> <h3>THIS_FILE</h3>
<p>A nicer way to say __FILE__.</p>

<pre>  my $file = File::Fu-&gt;THIS_FILE;
</pre> <h3>cwd</h3>
<p>The current working directory.</p>

<pre>  my $dir = File::Fu-&gt;cwd;
</pre> <h3>which</h3>
<p>Returns File::Fu::File objects of ordered candidates for $name found in the path.</p>

<pre>  my @prog = File::Fu-&gt;which($name) or die &quot;cannot find $name&quot;;
</pre>
<p>If called in scalar context, returns a single File::Fu::File object or throws an error if no candidates were found.</p>

<pre>  my $prog = File::Fu-&gt;which($name);
</pre> <h2>Temporary Directories and Files</h2>
<p>These class methods call the corresponding File::Fu::Dir methods on the value of <b>tmp()</b>. That is, you get a temporary file/dir in the '/tmp/' directory.</p> <h3>temp_dir</h3>
<pre>  my $dir = File::Fu-&gt;temp_dir;
</pre> <h3>temp_file</h3>
<pre>  my $handle = File::Fu-&gt;temp_file;
</pre> <h2>Operators</h2>
<p>If you choose not to use the overloaded operators, you can just say &quot;$obj-&gt;stringify()&quot; or &quot;$obj&quot; whenever you want to drop the object-y nature and treat the path as a string.</p>
<p>The operators can be convenient for building-up path names, but you probably don't want to think of them as &quot;math on filenames&quot;, because they are nothing like that.</p>
<p>The '+' and '/' operators only apply to directory objects.</p>

<pre>  op   method                     mnemonic
  --   ----------------           --------------------
  +    $d-&gt;file($b) ............. plus (not &quot;add&quot;)
  /    $d-&gt;subdir($b) ........... slash (not &quot;divide&quot;)
</pre>
<p>The other operators apply to both files and directories.</p>

<pre>  op   method                     mnemonic
  --   ----------------           --------------------
  %=   $p-&gt;append($b) ........... mod(ify)
  %    $p-&gt;clone-&gt;append($b)      
  &amp;=   $p-&gt;map(sub{...}) ........ invoke subref
  &amp;    $p-&gt;clone-&gt;map(sub {...})
</pre>
<p>Aside: It would be more natural to use &quot;.=&quot; as <b>append()</b>, but the way perl compiles &quot;$obj foo&quot; into &quot;$obj . &quot; foo&quot;&quot; makes it impossible to do the right thing because the lines between object and string are too ambiguous.</p> <h2>Subclassing</h2>
<p>You may wish to subclass File:Fu and override the <b>dir_class()</b> and/or <b>file_class()</b> class methods to point to your own Dir/File subclasses.</p>

<pre>  my $class = 'My::FileFu';
  my $dir = $class-&gt;dir(&quot;foo&quot;);
</pre>
<p>See File::Fu::File and File::Fu::Dir for more info.</p> <h3>dir_class</h3>
<pre>  File::Fu-&gt;dir_class # File::Fu::Dir
</pre> <h3>file_class</h3>
<pre>  File::Fu-&gt;file_class # File::Fu::File
</pre> <h2>See Also</h2>
<p>File::Fu::why if I need to explain my motivations.</p>
<p>Path::Class, from which many an idea was taken.</p>
<p>File::stat, IO::File, File::Spec, File::Find, File::Temp, File::Path, File::Basename, perlfunc, perlopentut.</p> <h2>AUTHOR</h2>
<p>Eric Wilhelm @ &lt;ewilhelm at cpan dot org&gt;</p>
<p>http://scratchcomputing.com/</p> <h2>BUGS</h2>
<p>If you found this module on CPAN, please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>If you pulled this development version from my /svn/, please contact me directly.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 Eric L. Wilhelm, All Rights Reserved.</p> <h2>NO WARRANTY</h2>
<p>Absolutely, positively NO WARRANTY, neither express or implied, is offered with this software. You use this software at your own risk. In case of loss, no person or entity owes you anything whatsoever. You have been warned.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
