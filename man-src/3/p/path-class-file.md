---
title: "Path::Class::File(3)"
name: "path-class-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-class-file/"
description: "Path::Class::File – Objects representing files"
---

<p>Path::Class::File – Objects representing files</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  use Path::Class;  # Exports file() by default
  my $file = file('foo', 'bar.txt');  # Path::Class::File object
  my $file = Path::Class::File-&gt;new('foo', 'bar.txt'); # Same thing
  # Stringifies to 'foo/bar.txt' on Unix, 'foo\bar.txt' on Windows, etc.
  print "file: $file\n";
  if ($file-&gt;is_absolute) { ... }
  if ($file-&gt;is_relative) { ... }
  my $v = $file-&gt;volume; # Could be 'C:' on Windows, empty string
                         # on Unix, 'Macintosh HD:' on Mac OS
  $file-&gt;cleanup; # Perform logical cleanup of pathname
  $file-&gt;resolve; # Perform physical cleanup of pathname
  my $dir = $file-&gt;dir;  # A Path::Class::Dir object
  my $abs = $file-&gt;absolute; # Transform to absolute path
  my $rel = $file-&gt;relative; # Transform to relative path</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Path::Class::File&quot; class contains functionality for manipulating file names in a cross-platform way.</p> <h2>METHODS</h2>
<dl> 
<dt>$file = Path::Class::File-&gt;new( &lt;dir1&gt;, &lt;dir2&gt;, ..., &lt;file&gt; )</dt> 
 
<dt>$file = file( &lt;dir1&gt;, &lt;dir2&gt;, ..., &lt;file&gt; )</dt> 
<dd>Creates a new &quot;Path::Class::File&quot; object and returns it. The arguments specify the path to the file. Any volume may also be specified as the first argument, or as part of the first argument. You can use platform-neutral syntax:  <pre>  my $file = file( 'foo', 'bar', 'baz.txt' );
    </pre> <p>or platform-native syntax:</p>  <pre>  my $file = file( 'foo/bar/baz.txt' );
    </pre> <p>or a mixture of the two:</p>  <pre>  my $file = file( 'foo/bar', 'baz.txt' );
    </pre> <p>All three of the above examples create relative paths. To create an absolute path, either use the platform native syntax for doing so:</p>  <pre>  my $file = file( '/var/tmp/foo.txt' );
    </pre> <p>or use an empty string as the first argument:</p>  <pre>  my $file = file( '', 'var', 'tmp', 'foo.txt' );
    </pre> <p>If the second form seems awkward, that's somewhat intentional - paths like &quot;/var/tmp&quot; or &quot;\Windows&quot; aren't cross-platform concepts in the first place, so they probably shouldn't appear in your code if you're trying to be cross-platform. The first form is perfectly fine, because paths like this may come from config files, user input, or whatever.</p> </dd> 
<dt>$file-&gt;stringify</dt> 
<dd>This method is called internally when a &quot;Path::Class::File&quot; object is used in a string context, so the following are equivalent:  <pre>  $string = $file-&gt;stringify;
  $string = &quot;$file&quot;;
    </pre> </dd> 
<dt>$file-&gt;volume</dt> 
<dd>Returns the volume (e.g. &quot;C:&quot; on Windows, &quot;Macintosh HD:&quot; on Mac OS, etc.) of the object, if any. Otherwise, returns the empty string.</dd> 
<dt>$file-&gt;basename</dt> 
<dd>Returns the name of the file as a string, without the directory portion (if any).</dd> 
<dt>$file-&gt;components</dt> 
<dd>Returns a list of the directory components of this file, followed by the basename. <p>Note: unlike &quot;$dir-&gt;components&quot;, this method currently does not accept any arguments to select which elements of the list will be returned. It may do so in the future. Currently it throws an exception if such arguments are present.</p> </dd> 
<dt>$file-&gt;is_dir</dt> 
<dd>Returns a boolean value indicating whether this object represents a directory. Not surprisingly, &quot;Path::Class::File&quot; objects always return false, and Path::Class::Dir objects always return true.</dd> 
<dt>$file-&gt;is_absolute</dt> 
<dd>Returns true or false depending on whether the file refers to an absolute path specifier (like &quot;/usr/local/foo.txt&quot; or &quot;\Windows\Foo.txt&quot;).</dd> 
<dt>$file-&gt;is_relative</dt> 
<dd>Returns true or false depending on whether the file refers to a relative path specifier (like &quot;lib/foo.txt&quot; or &quot;.\Foo.txt&quot;).</dd> 
<dt>$file-&gt;cleanup</dt> 
<dd>Performs a logical cleanup of the file path. For instance:  <pre>  my $file = file('/foo//baz/./foo.txt')-&gt;cleanup;
  # $file now represents '/foo/baz/foo.txt';
    </pre> </dd> 
<dt>$dir-&gt;resolve</dt> 
<dd>Performs a physical cleanup of the file path. For instance:  <pre>  my $file = file('/foo/baz/../foo.txt')-&gt;resolve;
  # $file now represents '/foo/foo.txt', assuming no symlinks
    </pre> <p>This actually consults the filesystem to verify the validity of the path.</p> </dd> 
<dt>$dir = $file-&gt;dir</dt> 
<dd>Returns a &quot;Path::Class::Dir&quot; object representing the directory containing this file.</dd> 
<dt>$dir = $file-&gt;parent</dt> 
<dd>A synonym for the &quot;dir()&quot; method.</dd> 
<dt>$abs = $file-&gt;absolute</dt> 
<dd>Returns a &quot;Path::Class::File&quot; object representing $file as an absolute path. An optional argument, given as either a string or a Path::Class::Dir object, specifies the directory to use as the base of relativity - otherwise the current working directory will be used.</dd> 
<dt>$rel = $file-&gt;relative</dt> 
<dd>Returns a &quot;Path::Class::File&quot; object representing $file as a relative path. An optional argument, given as either a string or a &quot;Path::Class::Dir&quot; object, specifies the directory to use as the base of relativity - otherwise the current working directory will be used.</dd> 
<dt>$foreign = $file-&gt;as_foreign($type)</dt> 
<dd>Returns a &quot;Path::Class::File&quot; object representing $file as it would be specified on a system of type $type. Known types include &quot;Unix&quot;, &quot;Win32&quot;, &quot;Mac&quot;, &quot;VMS&quot;, and &quot;OS2&quot;, i.e. anything for which there is a subclass of &quot;File::Spec&quot;. <p>Any generated objects (subdirectories, files, parents, etc.) will also retain this type.</p> </dd> 
<dt>$foreign = Path::Class::File-&gt;new_foreign($type, @args)</dt> 
<dd>Returns a &quot;Path::Class::File&quot; object representing a file as it would be specified on a system of type $type. Known types include &quot;Unix&quot;, &quot;Win32&quot;, &quot;Mac&quot;, &quot;VMS&quot;, and &quot;OS2&quot;, i.e. anything for which there is a subclass of &quot;File::Spec&quot;. <p>The arguments in @args are the same as they would be specified in &quot;new()&quot;.</p> </dd> 
<dt>$fh = $file-&gt;open($mode, $permissions)</dt> 
<dd>Passes the given arguments, including $file, to &quot;IO::File-&gt;new&quot; (which in turn calls &quot;IO::File-&gt;open&quot; and returns the result as an IO::File object. If the opening fails, &quot;undef&quot; is returned and $! is set.</dd> 
<dt>$fh = $file-&gt;<b>openr()</b></dt> 
<dd>A shortcut for  <pre> $fh = $file-&gt;open('r') or croak &quot;Can't read $file: $!&quot;;
    </pre> </dd> 
<dt>$fh = $file-&gt;<b>openw()</b></dt> 
<dd>A shortcut for  <pre> $fh = $file-&gt;open('w') or croak &quot;Can't write to $file: $!&quot;;
    </pre> </dd> 
<dt>$fh = $file-&gt;<b>opena()</b></dt> 
<dd>A shortcut for  <pre> $fh = $file-&gt;open('a') or croak &quot;Can't append to $file: $!&quot;;
    </pre> </dd> 
<dt>$file-&gt;touch</dt> 
<dd>Sets the modification and access time of the given file to right now, if the file exists. If it doesn't exist, &quot;touch()&quot; will <i>make</i> it exist, and - YES! - set its modification and access time to now.</dd> 
<dt>$file-&gt;<b>slurp()</b></dt> 
<dd>In a scalar context, returns the contents of $file in a string. In a list context, returns the lines of $file (according to how $/ is set) as a list. If the file can't be read, this method will throw an exception. <p>If you want &quot;chomp()&quot; run on each line of the file, pass a true value for the &quot;chomp&quot; or &quot;chomped&quot; parameters:</p>  <pre>  my @lines = $file-&gt;slurp(chomp =&gt; 1);
    </pre> <p>You may also use the &quot;iomode&quot; parameter to pass in an IO mode to use when opening the file, usually IO layers (though anything accepted by the MODE argument of &quot;open()&quot; is accepted here). Just make sure it's a <i>reading</i> mode.</p>  <pre>  my @lines = $file-&gt;slurp(iomode =&gt; ':crlf');
  my $lines = $file-&gt;slurp(iomode =&gt; '&lt;:encoding(UTF-8)');
    </pre> <p>The default &quot;iomode&quot; is &quot;r&quot;.</p> <p>Lines can also be automatically split, mimicking the perl command-line option &quot;-a&quot; by using the &quot;split&quot; parameter. If this parameter is used, each line will be returned as an array ref.</p>  <pre>    my @lines = $file-&gt;slurp( chomp =&gt; 1, split =&gt; qr/\s*,\s*/ );
    </pre> <p>The &quot;split&quot; parameter can only be used in a list context.</p> </dd> 
<dt>$file-&gt;spew( $content );</dt> 
<dd>The opposite of &quot;slurp&quot;, this takes a list of strings and prints them to the file in write mode. If the file can't be written to, this method will throw an exception. <p>The content to be written can be either an array ref or a plain scalar. If the content is an array ref then each entry in the array will be written to the file.</p> <p>You may use the &quot;iomode&quot; parameter to pass in an IO mode to use when opening the file, just like &quot;slurp&quot; supports.</p>  <pre>  $file-&gt;spew(iomode =&gt; '&gt;:raw', $content);
    </pre> <p>The default &quot;iomode&quot; is &quot;w&quot;.</p> </dd> 
<dt>$file-&gt;spew_lines( $content );</dt> 
<dd>Just like &quot;spew&quot;, but, if $content is a plain scalar, appends $/ to it, or, if $content is an array ref, appends $/ to each element of the array. <p>Can also take an &quot;iomode&quot; parameter like &quot;spew&quot;. Again, the default &quot;iomode&quot; is &quot;w&quot;.</p> </dd> 
<dt>$file-&gt;traverse(sub { ... }, @args)</dt> 
<dd>Calls the given callback on $file. This doesn't do much on its own, but see the associated documentation in Path::Class::Dir.</dd> 
<dt>$file-&gt;<b>remove()</b></dt> 
<dd>This method will remove the file in a way that works well on all platforms, and returns a boolean value indicating whether or not the file was successfully removed. <p>&quot;remove()&quot; is better than simply calling Perl's &quot;unlink()&quot; function, because on some platforms (notably VMS) you actually may need to call &quot;unlink()&quot; several times before all versions of the file are gone - the &quot;remove()&quot; method handles this process for you.</p> </dd> 
<dt>$st = $file-&gt;<b>stat()</b></dt> 
<dd>Invokes &quot;File::stat::stat()&quot; on this file and returns a File::stat object representing the result.</dd> 
<dt>$st = $file-&gt;<b>lstat()</b></dt> 
<dd>Same as &quot;stat()&quot;, but if $file is a symbolic link, &quot;lstat()&quot; stats the link instead of the file the link points to.</dd> 
<dt>$class = $file-&gt;<b>dir_class()</b></dt> 
<dd>Returns the class which should be used to create directory objects. <p>Generally overridden whenever this class is subclassed.</p> </dd> 
<dt>$copy = $file-&gt;copy_to( $dest );</dt> 
<dd>Copies the $file to $dest. It returns a Path::Class::File object when successful, &quot;undef&quot; otherwise.</dd> 
<dt>$moved = $file-&gt;move_to( $dest );</dt> 
<dd>Moves the $file to $dest, and updates $file accordingly. <p>It returns $file is successful, &quot;undef&quot; otherwise.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ken Williams, kwilliams@cpan.org</p> <h2>SEE ALSO</h2>
<p>Path::Class, Path::Class::Dir, File::Spec</p>
