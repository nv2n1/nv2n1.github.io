---
title: "Path::Tiny(3)"
name: "path-tiny"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-tiny/"
description: "Path::Tiny – File path utility"
---

<p>Path::Tiny – File path utility</p> <h2>VERSION</h2>
<p>version 0.150</p> <h2>SYNOPSIS</h2>
<pre><code>  use Path::Tiny;
  # Creating Path::Tiny objects
  my $dir = path("/tmp");
  my $foo = path("foo.txt");
  my $subdir = $dir-&gt;child("foo");
  my $bar = $subdir-&gt;child("bar.txt");
  # Stringifies as cleaned up path
  my $file = path("./foo.txt");
  print $file; # "foo.txt"
  # Reading files
  my $guts = $file-&gt;slurp;
     $guts = $file-&gt;slurp_utf8;
  my @lines = $file-&gt;lines;
     @lines = $file-&gt;lines_utf8;
  my ($head) = $file-&gt;lines( {count =&gt; 1} );
  my ($tail) = $file-&gt;lines( {count =&gt; -1} );
  # Writing files
  $bar-&gt;spew( @data );
  $bar-&gt;spew_utf8( @data );
  # Reading directories
  for ( $dir-&gt;children ) { ... }
  my $iter = $dir-&gt;iterator;
  while ( my $next = $iter-&gt;() ) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a small, fast utility for working with file paths. It is friendlier to use than File::Spec and provides easy access to functions from several other core file handling modules. It aims to be smaller and faster than many alternatives on CPAN, while helping people do many common things in consistent and less error-prone ways.</p>
<p>Path::Tiny does not try to work for anything except Unix-like and Win32 platforms. Even then, it might break if you try something particularly obscure or tortuous. (Quick! What does this mean: &quot;///../../..//./././a//b/.././c/././&quot;? And how does it differ on Win32?)</p>
<p>All paths are forced to have Unix-style forward slashes. Stringifying the object gives you back the path (after some clean up).</p>
<p>File input/output methods &quot;flock&quot; handles before reading or writing, as appropriate (if supported by the platform and/or filesystem).</p>
<p>The *_utf8 methods (&quot;slurp_utf8&quot;, &quot;lines_utf8&quot;, etc.) operate in raw mode. On Windows, that means they will not have CRLF translation from the &quot;:crlf&quot; IO layer. Installing Unicode::UTF8 0.58 or later will speed up *_utf8 situations in many cases and is highly recommended. Alternatively, installing PerlIO::utf8_strict 0.003 or later will be used in place of the default :encoding(UTF-8).</p>
<p>This module depends heavily on PerlIO layers for correct operation and thus requires Perl 5.008001 or later.</p> <h2>CONSTRUCTORS</h2> <h3>path</h3>
<pre>    $path = path(&quot;foo/bar&quot;);
    $path = path(&quot;/tmp&quot;, &quot;file.txt&quot;); # list
    $path = path(&quot;.&quot;);                # cwd
</pre>
<p>Constructs a &quot;Path::Tiny&quot; object. It doesn't matter if you give a file or directory path. It's still up to you to call directory-like methods only on directories and file-like methods only on files. This function is exported automatically by default.</p>
<p>The first argument must be defined and have non-zero length or an exception will be thrown. This prevents subtle, dangerous errors with code like &quot;path( maybe_undef() )-&gt;remove_tree&quot;.</p>
<p><b>DEPRECATED</b>: If and only if the <b>first</b> character of the <b>first</b> argument to &quot;path&quot; is a tilde ('~'), then tilde replacement will be applied to the first path segment. A single tilde will be replaced with glob('~') and a tilde followed by a username will be replaced with output of glob('~username'). <b>No other method does tilde expansion on its arguments</b>. See &quot;Tilde expansion (deprecated)&quot; for more.</p>
<p>On Windows, if the path consists of a drive identifier without a path component (&quot;C:&quot; or &quot;D:&quot;), it will be expanded to the absolute path of the current directory on that volume using Cwd::getdcwd().</p>
<p>If called with a single &quot;Path::Tiny&quot; argument, the original is returned unless the original is holding a temporary file or directory reference in which case a stringified copy is made.</p>

<pre>    $path = path(&quot;foo/bar&quot;);
    $temp = Path::Tiny-&gt;tempfile;
    $p2 = path($path); # like $p2 = $path
    $t2 = path($temp); # like $t2 = path( &quot;$temp&quot; )
</pre>
<p>This optimizes copies without proliferating references unexpectedly if a copy is made by code outside your control.</p>
<p>Current API available since 0.017.</p> <h3>new</h3>
<pre>    $path = Path::Tiny-&gt;new(&quot;foo/bar&quot;);
</pre>
<p>This is just like &quot;path&quot;, but with method call overhead. (Why would you do that?)</p>
<p>Current API available since 0.001.</p> <h3>cwd</h3>
<pre>    $path = Path::Tiny-&gt;cwd; # path( Cwd::getcwd )
    $path = cwd; # optional export
</pre>
<p>Gives you the absolute path to the current directory as a &quot;Path::Tiny&quot; object. This is slightly faster than &quot;path(&quot;.&quot;)-&gt;absolute&quot;.</p>
<p>&quot;cwd&quot; may be exported on request and used as a function instead of as a method.</p>
<p>Current API available since 0.018.</p> <h3>rootdir</h3>
<pre>    $path = Path::Tiny-&gt;rootdir; # /
    $path = rootdir;             # optional export
</pre>
<p>Gives you &quot;File::Spec-&gt;rootdir&quot; as a &quot;Path::Tiny&quot; object if you're too picky for path(&quot;/&quot;).</p>
<p>&quot;rootdir&quot; may be exported on request and used as a function instead of as a method.</p>
<p>Current API available since 0.018.</p> <h3>tempfile, tempdir</h3>
<pre>    $temp = Path::Tiny-&gt;tempfile( @options );
    $temp = Path::Tiny-&gt;tempdir( @options );
    $temp = $dirpath-&gt;tempfile( @options );
    $temp = $dirpath-&gt;tempdir( @options );
    $temp = tempfile( @options ); # optional export
    $temp = tempdir( @options );  # optional export
</pre>
<p>&quot;tempfile&quot; passes the options to &quot;File::Temp-&gt;new&quot; and returns a &quot;Path::Tiny&quot; object with the file name. The &quot;TMPDIR&quot; option will be enabled by default, but you can override that by passing &quot;TMPDIR =&gt; 0&quot; along with the options. (If you use an absolute &quot;TEMPLATE&quot; option, you will want to disable &quot;TMPDIR&quot;.)</p>
<p>The resulting &quot;File::Temp&quot; object is cached. When the &quot;Path::Tiny&quot; object is destroyed, the &quot;File::Temp&quot; object will be as well.</p>
<p>&quot;File::Temp&quot; annoyingly requires you to specify a custom template in slightly different ways depending on which function or method you call, but &quot;Path::Tiny&quot; lets you ignore that and can take either a leading template or a &quot;TEMPLATE&quot; option and does the right thing.</p>

<pre>    $temp = Path::Tiny-&gt;tempfile( &quot;customXXXXXXXX&quot; );             # ok
    $temp = Path::Tiny-&gt;tempfile( TEMPLATE =&gt; &quot;customXXXXXXXX&quot; ); # ok
</pre>
<p>The tempfile path object will be normalized to have an absolute path, even if created in a relative directory using &quot;DIR&quot;. If you want it to have the &quot;realpath&quot; instead, pass a leading options hash like this:</p>

<pre>    $real_temp = tempfile({realpath =&gt; 1}, @options);
</pre>
<p>&quot;tempdir&quot; is just like &quot;tempfile&quot;, except it calls &quot;File::Temp-&gt;newdir&quot; instead.</p>
<p>Both &quot;tempfile&quot; and &quot;tempdir&quot; may be exported on request and used as functions instead of as methods.</p>
<p>The methods can be called on an instances representing a directory. In this case, the directory is used as the base to create the temporary file/directory, setting the &quot;DIR&quot; option in File::Temp.</p>

<pre>    my $target_dir = path('/to/destination');
    my $tempfile = $target_dir-&gt;tempfile('foobarXXXXXX');
    $tempfile-&gt;spew('A lot of data...');  # not atomic
    $tempfile-&gt;move($target_dir-&gt;child('foobar')); # hopefully atomic
</pre>
<p>In this case, any value set for option &quot;DIR&quot; is ignored.</p>
<p><b>Note</b>: for tempfiles, the filehandles from File::Temp are closed and not reused. This is not as secure as using File::Temp handles directly, but is less prone to deadlocks or access problems on some platforms. Think of what &quot;Path::Tiny&quot; gives you to be just a temporary file <b>name</b> that gets cleaned up.</p>
<p><b>Note 2</b>: if you don't want these cleaned up automatically when the object is destroyed, File::Temp requires different options for directories and files. Use &quot;CLEANUP =&gt; 0&quot; for directories and &quot;UNLINK =&gt; 0&quot; for files.</p>
<p><b>Note 3</b>: Don't lose the temporary object by chaining a method call instead of storing it:</p>

<pre>    my $lost = tempdir()-&gt;child(&quot;foo&quot;); # tempdir cleaned up right away
</pre>
<p><b>Note 4</b>: The cached object may be accessed with the &quot;cached_temp&quot; method. Keeping a reference to, or modifying the cached object may break the behavior documented above and is not supported. Use at your own risk.</p>
<p>Current API available since 0.119.</p> <h2>METHODS</h2> <h3>absolute</h3>
<pre>    $abs = path(&quot;foo/bar&quot;)-&gt;absolute;
    $abs = path(&quot;foo/bar&quot;)-&gt;absolute(&quot;/tmp&quot;);
</pre>
<p>Returns a new &quot;Path::Tiny&quot; object with an absolute path (or itself if already absolute). If no argument is given, the current directory is used as the absolute base path. If an argument is given, it will be converted to an absolute path (if it is not already) and used as the absolute base path.</p>
<p>This will not resolve upward directories (&quot;foo/../bar&quot;) unless &quot;canonpath&quot; in File::Spec would normally do so on your platform. If you need them resolved, you must call the more expensive &quot;realpath&quot; method instead.</p>
<p>On Windows, an absolute path without a volume component will have it added based on the current drive.</p>
<p>Current API available since 0.101.</p> <h3>append, append_raw, append_utf8</h3>
<pre>    path(&quot;foo.txt&quot;)-&gt;append(@data);
    path(&quot;foo.txt&quot;)-&gt;append(\@data);
    path(&quot;foo.txt&quot;)-&gt;append({binmode =&gt; &quot;:raw&quot;}, @data);
    path(&quot;foo.txt&quot;)-&gt;append_raw(@data);
    path(&quot;foo.txt&quot;)-&gt;append_utf8(@data);
</pre>
<p>Appends data to a file. The file is locked with &quot;flock&quot; prior to writing and closed afterwards. An optional hash reference may be used to pass options. Valid options are:</p>
<ul> <li>&quot;binmode&quot;: passed to binmode() on the handle used for writing.</li> <li>&quot;truncate&quot;: truncates the file after locking and before appending</li>
</ul>
<p>The &quot;truncate&quot; option is a way to replace the contents of a file <b>in place</b>, unlike &quot;spew&quot; which writes to a temporary file and then replaces the original (if it exists).</p>
<p>&quot;append_raw&quot; is like &quot;append&quot; with a &quot;binmode&quot; of &quot;:unix&quot; for a fast, unbuffered, raw write.</p>
<p>&quot;append_utf8&quot; is like &quot;append&quot; with an unbuffered &quot;binmode&quot; :unix:encoding(UTF-8) (or &quot;:unix:utf8_strict&quot; with PerlIO::utf8_strict). If Unicode::UTF8 0.58+ is installed, an unbuffered, raw append will be done instead on the data encoded with &quot;Unicode::UTF8&quot;.</p>
<p>Current API available since 0.060.</p> <h3>assert</h3>
<pre>    $path = path(&quot;foo.txt&quot;)-&gt;assert( sub { $_-&gt;exists } );
</pre>
<p>Returns the invocant after asserting that a code reference argument returns true. When the assertion code reference runs, it will have the invocant object in the $_ variable. If it returns false, an exception will be thrown. The assertion code reference may also throw its own exception.</p>
<p>If no assertion is provided, the invocant is returned without error.</p>
<p>Current API available since 0.062.</p> <h3>basename</h3>
<pre>    $name = path(&quot;foo/bar.txt&quot;)-&gt;basename;        # bar.txt
    $name = path(&quot;foo.txt&quot;)-&gt;basename('.txt');    # foo
    $name = path(&quot;foo.txt&quot;)-&gt;basename(qr/.txt/);  # foo
    $name = path(&quot;foo.txt&quot;)-&gt;basename(@suffixes);
</pre>
<p>Returns the file portion or last directory portion of a path.</p>
<p>Given a list of suffixes as strings or regular expressions, any that match at the end of the file portion or last directory portion will be removed before the result is returned.</p>
<p>Current API available since 0.054.</p> <h3>canonpath</h3>
<pre>    $canonical = path(&quot;foo/bar&quot;)-&gt;canonpath; # foo\bar on Windows
</pre>
<p>Returns a string with the canonical format of the path name for the platform. In particular, this means directory separators will be &quot;\&quot; on Windows.</p>
<p>Current API available since 0.001.</p> <h3>cached_temp</h3>
<p>Returns the cached &quot;File::Temp&quot; or &quot;File::Temp::Dir&quot; object if the &quot;Path::Tiny&quot; object was created with &quot;/tempfile&quot; or &quot;/tempdir&quot;. If there is no such object, this method throws.</p>
<p><b>WARNING</b>: Keeping a reference to, or modifying the cached object may break the behavior documented for temporary files and directories created with &quot;Path::Tiny&quot; and is not supported. Use at your own risk.</p>
<p>Current API available since 0.101.</p> <h3>child</h3>
<pre>    $file = path(&quot;/tmp&quot;)-&gt;child(&quot;foo.txt&quot;); # &quot;/tmp/foo.txt&quot;
    $file = path(&quot;/tmp&quot;)-&gt;child(@parts);
</pre>
<p>Returns a new &quot;Path::Tiny&quot; object relative to the original. Works like &quot;catfile&quot; or &quot;catdir&quot; from File::Spec, but without caring about file or directories.</p>
<p><b>WARNING</b>: because the argument could contain &quot;..&quot; or refer to symlinks, there is no guarantee that the new path refers to an actual descendent of the original. If this is important to you, transform parent and child with &quot;realpath&quot; and check them with &quot;subsumes&quot;.</p>
<p>Current API available since 0.001.</p> <h3>children</h3>
<pre>    @paths = path(&quot;/tmp&quot;)-&gt;children;
    @paths = path(&quot;/tmp&quot;)-&gt;children( qr/\.txt\z/ );
</pre>
<p>Returns a list of &quot;Path::Tiny&quot; objects for all files and directories within a directory. Excludes &quot;.&quot; and &quot;..&quot; automatically.</p>
<p>If an optional &quot;qr//&quot; argument is provided, it only returns objects for child names that match the given regular expression. Only the base name is used for matching:</p>

<pre>    @paths = path(&quot;/tmp&quot;)-&gt;children( qr/^foo/ );
    # matches children like the glob foo*
</pre>
<p>Current API available since 0.028.</p> <h3>chmod</h3>
<pre>    path(&quot;foo.txt&quot;)-&gt;chmod(0777);
    path(&quot;foo.txt&quot;)-&gt;chmod(&quot;0755&quot;);
    path(&quot;foo.txt&quot;)-&gt;chmod(&quot;go-w&quot;);
    path(&quot;foo.txt&quot;)-&gt;chmod(&quot;a=r,u+wx&quot;);
</pre>
<p>Sets file or directory permissions. The argument can be a numeric mode, a octal string beginning with a &quot;0&quot; or a limited subset of the symbolic mode use by <i>/bin/chmod</i>.</p>
<p>The symbolic mode must be a comma-delimited list of mode clauses. Clauses must match &quot;qr/\A([augo]+)([=+-])([rwx]+)\z/&quot;, which defines &quot;who&quot;, &quot;op&quot; and &quot;perms&quot; parameters for each clause. Unlike <i>/bin/chmod</i>, all three parameters are required for each clause, multiple ops are not allowed and permissions &quot;stugoX&quot; are not supported. (See File::chmod for more complex needs.)</p>
<p>Current API available since 0.053.</p> <h3>copy</h3>
<pre>    path(&quot;/tmp/foo.txt&quot;)-&gt;copy(&quot;/tmp/bar.txt&quot;);
</pre>
<p>Copies the current path to the given destination using File::Copy's &quot;copy&quot; function. Upon success, returns the &quot;Path::Tiny&quot; object for the newly copied file.</p>
<p>Current API available since 0.070.</p> <h3>digest</h3>
<pre>    $obj = path(&quot;/tmp/foo.txt&quot;)-&gt;digest;        # SHA-256
    $obj = path(&quot;/tmp/foo.txt&quot;)-&gt;digest(&quot;MD5&quot;); # user-selected
    $obj = path(&quot;/tmp/foo.txt&quot;)-&gt;digest( { chunk_size =&gt; 1e6 }, &quot;MD5&quot; );
</pre>
<p>Returns a hexadecimal digest for a file. An optional hash reference of options may be given. The only option is &quot;chunk_size&quot;. If &quot;chunk_size&quot; is given, that many bytes will be read at a time. If not provided, the entire file will be slurped into memory to compute the digest.</p>
<p>Any subsequent arguments are passed to the constructor for Digest to select an algorithm. If no arguments are given, the default is SHA-256.</p>
<p>Current API available since 0.056.</p> <h3>dirname (deprecated)</h3>
<pre>    $name = path(&quot;/tmp/foo.txt&quot;)-&gt;dirname; # &quot;/tmp/&quot;
</pre>
<p>Returns the directory portion you would get from calling &quot;File::Spec-&gt;splitpath( $path-&gt;stringify )&quot; or &quot;.&quot; for a path without a parent directory portion. Because File::Spec is inconsistent, the result might or might not have a trailing slash. Because of this, this method is <b>deprecated</b>.</p>
<p>A better, more consistently approach is likely &quot;$path-&gt;parent-&gt;stringify&quot;, which will not have a trailing slash except for a root directory.</p>
<p>Deprecated in 0.056.</p> <h3>edit, edit_raw, edit_utf8</h3>
<pre>    path(&quot;foo.txt&quot;)-&gt;edit( \&amp;callback, $options );
    path(&quot;foo.txt&quot;)-&gt;edit_utf8( \&amp;callback );
    path(&quot;foo.txt&quot;)-&gt;edit_raw( \&amp;callback );
</pre>
<p>These are convenience methods that allow &quot;editing&quot; a file using a single callback argument. They slurp the file using &quot;slurp&quot;, place the contents inside a localized $_ variable, call the callback function (without arguments), and then write $_ (presumably mutated) back to the file with &quot;spew&quot;.</p>
<p>An optional hash reference may be used to pass options. The only option is &quot;binmode&quot;, which is passed to &quot;slurp&quot; and &quot;spew&quot;.</p>
<p>&quot;edit_utf8&quot; and &quot;edit_raw&quot; act like their respective &quot;slurp_*&quot; and &quot;spew_*&quot; methods.</p>
<p>Current API available since 0.077.</p> <h3>edit_lines, edit_lines_utf8, edit_lines_raw</h3>
<pre>    path(&quot;foo.txt&quot;)-&gt;edit_lines( \&amp;callback, $options );
    path(&quot;foo.txt&quot;)-&gt;edit_lines_utf8( \&amp;callback );
    path(&quot;foo.txt&quot;)-&gt;edit_lines_raw( \&amp;callback );
</pre>
<p>These are convenience methods that allow &quot;editing&quot; a file's lines using a single callback argument. They iterate over the file: for each line, the line is put into a localized $_ variable, the callback function is executed (without arguments) and then $_ is written to a temporary file. When iteration is finished, the temporary file is atomically renamed over the original.</p>
<p>An optional hash reference may be used to pass options. The only option is &quot;binmode&quot;, which is passed to the method that open handles for reading and writing.</p>
<p>&quot;edit_lines_raw&quot; is like &quot;edit_lines&quot; with a buffered &quot;binmode&quot; of &quot;:raw&quot;.</p>
<p>&quot;edit_lines_utf8&quot; is like &quot;edit_lines&quot; with a buffered &quot;binmode&quot; :raw:encoding(UTF-8) (or &quot;:raw:utf8_strict&quot; with PerlIO::utf8_strict).</p>
<p>Current API available since 0.077.</p> <h3>exists, is_file, is_dir</h3>
<pre>    if ( path(&quot;/tmp&quot;)-&gt;exists ) { ... }     # -e
    if ( path(&quot;/tmp&quot;)-&gt;is_dir ) { ... }     # -d
    if ( path(&quot;/tmp&quot;)-&gt;is_file ) { ... }    # -e &amp;&amp; ! -d
</pre>
<p>Implements file test operations, this means the file or directory actually has to exist on the filesystem. Until then, it's just a path.</p>
<p><b>Note</b>: &quot;is_file&quot; is not &quot;-f&quot; because &quot;-f&quot; is not the opposite of &quot;-d&quot;. &quot;-f&quot; means &quot;plain file&quot;, excluding symlinks, devices, etc. that often can be read just like files.</p>
<p>Use &quot;-f&quot; instead if you really mean to check for a plain file.</p>
<p>Current API available since 0.053.</p> <h3>filehandle</h3>
<pre>    $fh = path(&quot;/tmp/foo.txt&quot;)-&gt;filehandle($mode, $binmode);
    $fh = path(&quot;/tmp/foo.txt&quot;)-&gt;filehandle({ locked =&gt; 1 }, $mode, $binmode);
    $fh = path(&quot;/tmp/foo.txt&quot;)-&gt;filehandle({ exclusive =&gt; 1  }, $mode, $binmode);
</pre>
<p>Returns an open file handle. The $mode argument must be a Perl-style read/write mode string (&quot;&lt;&quot; ,&quot;&gt;&quot;, &quot;&gt;&gt;&quot;, etc.). If a $binmode is given, it is set during the &quot;open&quot; call.</p>
<p>An optional hash reference may be used to pass options.</p>
<p>The &quot;locked&quot; option governs file locking; if true, handles opened for writing, appending or read-write are locked with &quot;LOCK_EX&quot;; otherwise, they are locked with &quot;LOCK_SH&quot;. When using &quot;locked&quot;, &quot;&gt;&quot; or &quot;+&gt;&quot; modes will delay truncation until after the lock is acquired.</p>
<p>The &quot;exclusive&quot; option causes the <b>open()</b> call to fail if the file already exists. This corresponds to the O_EXCL flag to sysopen / <b><a href="/docs/linux/man/2-open/">open</a></b>(2). &quot;exclusive&quot; implies &quot;locked&quot; and will set it for you if you forget it.</p>
<p>See &quot;openr&quot;, &quot;openw&quot;, &quot;openrw&quot;, and &quot;opena&quot; for sugar.</p>
<p>Current API available since 0.066.</p> <h3>has_same_bytes</h3>
<pre>    if ( path(&quot;foo.txt&quot;)-&gt;has_same_bytes(&quot;bar.txt&quot;) ) {
       # ...
    }
</pre>
<p>This method returns true if both the invocant and the argument can be opened as file handles and the handles contain the same bytes. It returns false if their contents differ. If either can't be opened as a file (e.g. a directory or non-existent file), the method throws an exception. If both can be opened and both have the same &quot;realpath&quot;, the method returns true without scanning any data.</p>
<p>Current API available since 0.125.</p> <h3>is_absolute, is_relative</h3>
<pre>    if ( path(&quot;/tmp&quot;)-&gt;is_absolute ) { ... }
    if ( path(&quot;/tmp&quot;)-&gt;is_relative ) { ... }
</pre>
<p>Booleans for whether the path appears absolute or relative.</p>
<p>Current API available since 0.001.</p> <h3>is_rootdir</h3>
<pre>    while ( ! $path-&gt;is_rootdir ) {
        $path = $path-&gt;parent;
        ...
    }
</pre>
<p>Boolean for whether the path is the root directory of the volume. I.e. the &quot;dirname&quot; is &quot;q[/]&quot; and the &quot;basename&quot; is &quot;q[]&quot;.</p>
<p>This works even on &quot;MSWin32&quot; with drives and UNC volumes:</p>

<pre>    path(&quot;C:/&quot;)-&gt;is_rootdir;             # true
    path(&quot;//server/share/&quot;)-&gt;is_rootdir; #true
</pre>
<p>Current API available since 0.038.</p> <h3>iterator</h3>
<pre>    $iter = path(&quot;/tmp&quot;)-&gt;iterator( \%options );
</pre>
<p>Returns a code reference that walks a directory lazily. Each invocation returns a &quot;Path::Tiny&quot; object or undef when the iterator is exhausted.</p>

<pre>    $iter = path(&quot;/tmp&quot;)-&gt;iterator;
    while ( $path = $iter-&gt;() ) {
        ...
    }
</pre>
<p>The current and parent directory entries (&quot;.&quot; and &quot;..&quot;) will not be included.</p>
<p>If the &quot;recurse&quot; option is true, the iterator will walk the directory recursively, breadth-first. If the &quot;follow_symlinks&quot; option is also true, directory links will be followed recursively. There is no protection against loops when following links. If a directory is not readable, it will not be followed.</p>
<p>The default is the same as:</p>

<pre>    $iter = path(&quot;/tmp&quot;)-&gt;iterator( {
        recurse         =&gt; 0,
        follow_symlinks =&gt; 0,
    } );
</pre>
<p>For a more powerful, recursive iterator with built-in loop avoidance, see Path::Iterator::Rule.</p>
<p>See also &quot;visit&quot;.</p>
<p>Current API available since 0.016.</p> <h3>lines, lines_raw, lines_utf8</h3>
<pre>    @contents = path(&quot;/tmp/foo.txt&quot;)-&gt;lines;
    @contents = path(&quot;/tmp/foo.txt&quot;)-&gt;lines(\%options);
    @contents = path(&quot;/tmp/foo.txt&quot;)-&gt;lines_raw;
    @contents = path(&quot;/tmp/foo.txt&quot;)-&gt;lines_utf8;
    @contents = path(&quot;/tmp/foo.txt&quot;)-&gt;lines( { chomp =&gt; 1, count =&gt; 4 } );
</pre>
<p>Returns a list of lines from a file. Optionally takes a hash-reference of options. Valid options are &quot;binmode&quot;, &quot;count&quot; and &quot;chomp&quot;.</p>
<p>If &quot;binmode&quot; is provided, it will be set on the handle prior to reading.</p>
<p>If a positive &quot;count&quot; is provided, that many lines will be returned from the start of the file. If a negative &quot;count&quot; is provided, the entire file will be read, but only abs(count) will be kept and returned. If abs(count) exceeds the number of lines in the file, all lines will be returned.</p>
<p>If &quot;chomp&quot; is set, any end-of-line character sequences (&quot;CR&quot;, &quot;CRLF&quot;, or &quot;LF&quot;) will be removed from the lines returned.</p>
<p>Because the return is a list, &quot;lines&quot; in scalar context will return the number of lines (and throw away the data).</p>

<pre>    $number_of_lines = path(&quot;/tmp/foo.txt&quot;)-&gt;lines;
</pre>
<p>&quot;lines_raw&quot; is like &quot;lines&quot; with a &quot;binmode&quot; of &quot;:raw&quot;. We use &quot;:raw&quot; instead of &quot;:unix&quot; so PerlIO buffering can manage reading by line.</p>
<p>&quot;lines_utf8&quot; is like &quot;lines&quot; with a &quot;binmode&quot; of :raw:encoding(UTF-8) (or &quot;:raw:utf8_strict&quot; with PerlIO::utf8_strict). If Unicode::UTF8 0.58+ is installed, a raw, unbuffered UTF-8 slurp will be done and then the lines will be split. This is actually faster than relying on IO layers, though a bit memory intensive. If memory use is a concern, consider &quot;openr_utf8&quot; and iterating directly on the handle.</p>
<p>See also &quot;slurp&quot; if you want to load a file as a whole chunk.</p>
<p>Current API available since 0.065.</p> <h3>mkdir</h3>
<pre>    path(&quot;foo/bar/baz&quot;)-&gt;mkdir;
    path(&quot;foo/bar/baz&quot;)-&gt;mkdir( \%options );
</pre>
<p>Like calling &quot;make_path&quot; from File::Path. An optional hash reference is passed through to &quot;make_path&quot;. Errors will be trapped and an exception thrown. Returns the the path object to facilitate chaining.</p>
<p><b>NOTE</b>: unlike Perl's builtin &quot;mkdir&quot;, this will create intermediate paths similar to the Unix &quot;mkdir -p&quot; command. It will not error if applied to an existing directory.</p>
<p>Passing a defined argument <i>other</i> than a hash reference is an error, and an exception will be thrown.</p>
<p>Current API available since 0.125.</p> <h3>mkpath (deprecated)</h3>
<p>Like calling &quot;mkdir&quot;, but returns the list of directories created or an empty list if the directories already exist, just like &quot;make_path&quot;.</p>
<p>Passing a defined argument <i>other</i> than a hash reference is an error, and an exception will be thrown.</p>
<p>Deprecated in 0.125.</p> <h3>move</h3>
<pre>    path(&quot;foo.txt&quot;)-&gt;move(&quot;bar.txt&quot;);
</pre>
<p>Moves the current path to the given destination using File::Copy's &quot;move&quot; function. Upon success, returns the &quot;Path::Tiny&quot; object for the newly moved file.</p>
<p>If the destination already exists and is a directory, and the source is not a directory, then the source file will be renamed into the directory specified by the destination.</p>
<p>If possible, <b>move()</b> will simply rename the file. Otherwise, it copies the file to the new location and deletes the original. If an error occurs during this copy-and-delete process, you may be left with a (possibly partial) copy of the file under the destination name.</p>
<p>Current API available since 0.124. Prior versions used Perl's -built-in (and less robust) rename function and did not return an object.</p> <h3>openr, openw, openrw, opena</h3>
<pre>    $fh = path(&quot;foo.txt&quot;)-&gt;openr($binmode);  # read
    $fh = path(&quot;foo.txt&quot;)-&gt;openr_raw;
    $fh = path(&quot;foo.txt&quot;)-&gt;openr_utf8;
    $fh = path(&quot;foo.txt&quot;)-&gt;openw($binmode);  # write
    $fh = path(&quot;foo.txt&quot;)-&gt;openw_raw;
    $fh = path(&quot;foo.txt&quot;)-&gt;openw_utf8;
    $fh = path(&quot;foo.txt&quot;)-&gt;opena($binmode);  # append
    $fh = path(&quot;foo.txt&quot;)-&gt;opena_raw;
    $fh = path(&quot;foo.txt&quot;)-&gt;opena_utf8;
    $fh = path(&quot;foo.txt&quot;)-&gt;openrw($binmode); # read/write
    $fh = path(&quot;foo.txt&quot;)-&gt;openrw_raw;
    $fh = path(&quot;foo.txt&quot;)-&gt;openrw_utf8;
</pre>
<p>Returns a file handle opened in the specified mode. The &quot;openr&quot; style methods take a single &quot;binmode&quot; argument. All of the &quot;open*&quot; methods have &quot;open*_raw&quot; and &quot;open*_utf8&quot; equivalents that use buffered I/O layers &quot;:raw&quot; and :raw:encoding(UTF-8) (or &quot;:raw:utf8_strict&quot; with PerlIO::utf8_strict).</p>
<p>An optional hash reference may be used to pass options. The only option is &quot;locked&quot;. If true, handles opened for writing, appending or read-write are locked with &quot;LOCK_EX&quot;; otherwise, they are locked for &quot;LOCK_SH&quot;.</p>

<pre>    $fh = path(&quot;foo.txt&quot;)-&gt;openrw_utf8( { locked =&gt; 1 } );
</pre>
<p>See &quot;filehandle&quot; for more on locking.</p>
<p>Current API available since 0.011.</p> <h3>parent</h3>
<pre>    $parent = path(&quot;foo/bar/baz&quot;)-&gt;parent; # foo/bar
    $parent = path(&quot;foo/wibble.txt&quot;)-&gt;parent; # foo
    $parent = path(&quot;foo/bar/baz&quot;)-&gt;parent(2); # foo
</pre>
<p>Returns a &quot;Path::Tiny&quot; object corresponding to the parent directory of the original directory or file. An optional positive integer argument is the number of parent directories upwards to return. &quot;parent&quot; by itself is equivalent to parent(1).</p>
<p>Current API available since 0.014.</p> <h3>realpath</h3>
<pre>    $real = path(&quot;/baz/foo/../bar&quot;)-&gt;realpath;
    $real = path(&quot;foo/../bar&quot;)-&gt;realpath;
</pre>
<p>Returns a new &quot;Path::Tiny&quot; object with all symbolic links and upward directory parts resolved using Cwd's &quot;realpath&quot;. Compared to &quot;absolute&quot;, this is more expensive as it must actually consult the filesystem.</p>
<p>If the parent path can't be resolved (e.g. if it includes directories that don't exist), an exception will be thrown:</p>

<pre>    $real = path(&quot;doesnt_exist/foo&quot;)-&gt;realpath; # dies
</pre>
<p>However, if the parent path exists and only the last component (e.g. filename) doesn't exist, the realpath will be the realpath of the parent plus the non-existent last component:</p>

<pre>    $real = path(&quot;./aasdlfasdlf&quot;)-&gt;realpath; # works
</pre>
<p>The underlying Cwd module usually worked this way on Unix, but died on Windows (and some Unixes) if the full path didn't exist. As of version 0.064, it's safe to use anywhere.</p>
<p>Current API available since 0.001.</p> <h3>relative</h3>
<pre>    $rel = path(&quot;/tmp/foo/bar&quot;)-&gt;relative(&quot;/tmp&quot;); # foo/bar
</pre>
<p>Returns a &quot;Path::Tiny&quot; object with a path relative to a new base path given as an argument. If no argument is given, the current directory will be used as the new base path.</p>
<p>If either path is already relative, it will be made absolute based on the current directly before determining the new relative path.</p>
<p>The algorithm is roughly as follows:</p>
<ul> <li>If the original and new base path are on different volumes, an exception will be thrown.</li> <li>If the original and new base are identical, the relative path is &quot;.&quot;.</li> <li>If the new base subsumes the original, the relative path is the original path with the new base chopped off the front</li> <li>If the new base does not subsume the original, a common prefix path is determined (possibly the root directory) and the relative path will consist of updirs (&quot;..&quot;) to reach the common prefix, followed by the original path less the common prefix.</li>
</ul>
<p>Unlike &quot;File::Spec::abs2rel&quot;, in the last case above, the calculation based on a common prefix takes into account symlinks that could affect the updir process. Given an original path &quot;/A/B&quot; and a new base &quot;/A/C&quot;, (where &quot;A&quot;, &quot;B&quot; and &quot;C&quot; could each have multiple path components):</p>
<ul> <li>Symlinks in &quot;A&quot; don't change the result unless the last component of A is a symlink and the first component of &quot;C&quot; is an updir.</li> <li>Symlinks in &quot;B&quot; don't change the result and will exist in the result as given.</li> <li>Symlinks and updirs in &quot;C&quot; must be resolved to actual paths, taking into account the possibility that not all path components might exist on the filesystem.</li>
</ul>
<p>Current API available since 0.001. New algorithm (that accounts for symlinks) available since 0.079.</p> <h3>remove</h3>
<pre>    path(&quot;foo.txt&quot;)-&gt;remove;
</pre>
<p>This is just like &quot;unlink&quot;, except for its error handling: if the path does not exist, it returns false; if deleting the file fails, it throws an exception.</p>
<p>Current API available since 0.012.</p> <h3>remove_tree</h3>
<pre>    # directory
    path(&quot;foo/bar/baz&quot;)-&gt;remove_tree;
    path(&quot;foo/bar/baz&quot;)-&gt;remove_tree( \%options );
    path(&quot;foo/bar/baz&quot;)-&gt;remove_tree( { safe =&gt; 0 } ); # force remove
</pre>
<p>Like calling &quot;remove_tree&quot; from File::Path, but defaults to &quot;safe&quot; mode. An optional hash reference is passed through to &quot;remove_tree&quot;. Errors will be trapped and an exception thrown. Returns the number of directories deleted, just like &quot;remove_tree&quot;.</p>
<p>If you want to remove a directory only if it is empty, use the built-in &quot;rmdir&quot; function instead.</p>

<pre>    rmdir path(&quot;foo/bar/baz/&quot;);
</pre>
<p>Current API available since 0.013.</p>
<p>Passing a defined argument <i>other</i> than a hash reference is an error, and an exception will be thrown.</p> <h3>sibling</h3>
<pre>    $foo = path(&quot;/tmp/foo.txt&quot;);
    $sib = $foo-&gt;sibling(&quot;bar.txt&quot;);        # /tmp/bar.txt
    $sib = $foo-&gt;sibling(&quot;baz&quot;, &quot;bam.txt&quot;); # /tmp/baz/bam.txt
</pre>
<p>Returns a new &quot;Path::Tiny&quot; object relative to the parent of the original. This is slightly more efficient than &quot;$path-&gt;parent-&gt;child(...)&quot;.</p>
<p>Current API available since 0.058.</p> <h3>size, size_human</h3>
<pre>    my $p = path(&quot;foo&quot;); # with size 1025 bytes
    $p-&gt;size;                            # &quot;1025&quot;
    $p-&gt;size_human;                      # &quot;1.1 K&quot;
    $p-&gt;size_human( {format =&gt; &quot;iec&quot;} ); # &quot;1.1 KiB&quot;
</pre>
<p>Returns the size of a file. The &quot;size&quot; method is just a wrapper around &quot;-s&quot;.</p>
<p>The &quot;size_human&quot; method provides a human-readable string similar to &quot;ls -lh&quot;. Like &quot;ls&quot;, it rounds upwards and provides one decimal place for single-digit sizes and no decimal places for larger sizes. The only available option is &quot;format&quot;, which has three valid values:</p>
<ul> <li>'ls' (the default): base-2 sizes, with &quot;ls&quot; style single-letter suffixes (K, M, etc.)</li> <li>'iec': base-2 sizes, with IEC binary suffixes (KiB, MiB, etc.)</li> <li>'si': base-10 sizes, with SI decimal suffixes (kB, MB, etc.)</li>
</ul>
<p>If &quot;-s&quot; would return &quot;undef&quot;, &quot;size_human&quot; returns the empty string.</p>
<p>Current API available since 0.122.</p> <h3>slurp, slurp_raw, slurp_utf8</h3>
<pre>    $data = path(&quot;foo.txt&quot;)-&gt;slurp;
    $data = path(&quot;foo.txt&quot;)-&gt;slurp( {binmode =&gt; &quot;:raw&quot;} );
    $data = path(&quot;foo.txt&quot;)-&gt;slurp_raw;
    $data = path(&quot;foo.txt&quot;)-&gt;slurp_utf8;
</pre>
<p>Reads file contents into a scalar. Takes an optional hash reference which may be used to pass options. The only available option is &quot;binmode&quot;, which is passed to binmode() on the handle used for reading.</p>
<p>&quot;slurp_raw&quot; is like &quot;slurp&quot; with a &quot;binmode&quot; of &quot;:unix&quot; for a fast, unbuffered, raw read.</p>
<p>&quot;slurp_utf8&quot; is like &quot;slurp&quot; with a &quot;binmode&quot; of :unix:encoding(UTF-8) (or &quot;:unix:utf8_strict&quot; with PerlIO::utf8_strict). If Unicode::UTF8 0.58+ is installed, a unbuffered, raw slurp will be done instead and the result decoded with &quot;Unicode::UTF8&quot;. This is just as strict and is roughly an order of magnitude faster than using :encoding(UTF-8).</p>
<p><b>Note</b>: &quot;slurp&quot; and friends lock the filehandle before slurping. If you plan to slurp from a file created with File::Temp, be sure to close other handles or open without locking to avoid a deadlock:</p>

<pre>    my $tempfile = File::Temp-&gt;new(EXLOCK =&gt; 0);
    my $guts = path($tempfile)-&gt;slurp;
</pre>
<p>See also &quot;lines&quot; if you want to slurp a file into a line array.</p>
<p>Current API available since 0.004.</p> <h3>spew, spew_raw, spew_utf8</h3>
<pre>    path(&quot;foo.txt&quot;)-&gt;spew(@data);
    path(&quot;foo.txt&quot;)-&gt;spew(\@data);
    path(&quot;foo.txt&quot;)-&gt;spew({binmode =&gt; &quot;:raw&quot;}, @data);
    path(&quot;foo.txt&quot;)-&gt;spew_raw(@data);
    path(&quot;foo.txt&quot;)-&gt;spew_utf8(@data);
</pre>
<p>Writes data to a file atomically. The file is written to a temporary file in the same directory, then renamed over the original. An optional hash reference may be used to pass options. The only option is &quot;binmode&quot;, which is passed to binmode() on the handle used for writing.</p>
<p>&quot;spew_raw&quot; is like &quot;spew&quot; with a &quot;binmode&quot; of &quot;:unix&quot; for a fast, unbuffered, raw write.</p>
<p>&quot;spew_utf8&quot; is like &quot;spew&quot; with a &quot;binmode&quot; of :unix:encoding(UTF-8) (or &quot;:unix:utf8_strict&quot; with PerlIO::utf8_strict). If Unicode::UTF8 0.58+ is installed, a raw, unbuffered spew will be done instead on the data encoded with &quot;Unicode::UTF8&quot;.</p>
<p><b>NOTE</b>: because the file is written to a temporary file and then renamed, the new file will wind up with permissions based on your current umask. This is a feature to protect you from a race condition that would otherwise give different permissions than you might expect. If you really want to keep the original mode flags, use &quot;append&quot; with the &quot;truncate&quot; option.</p>
<p>Current API available since 0.011.</p> <h3>stat, lstat</h3>
<pre>    $stat = path(&quot;foo.txt&quot;)-&gt;stat;
    $stat = path(&quot;/some/symlink&quot;)-&gt;lstat;
</pre>
<p>Like calling &quot;stat&quot; or &quot;lstat&quot; from File::stat.</p>
<p>Current API available since 0.001.</p> <h3>stringify</h3>
<pre>    $path = path(&quot;foo.txt&quot;);
    say $path-&gt;stringify; # same as &quot;$path&quot;
</pre>
<p>Returns a string representation of the path. Unlike &quot;canonpath&quot;, this method returns the path standardized with Unix-style &quot;/&quot; directory separators.</p>
<p>Current API available since 0.001.</p> <h3>subsumes</h3>
<pre>    path(&quot;foo/bar&quot;)-&gt;subsumes(&quot;foo/bar/baz&quot;); # true
    path(&quot;/foo/bar&quot;)-&gt;subsumes(&quot;/foo/baz&quot;);   # false
</pre>
<p>Returns true if the first path is a prefix of the second path at a directory boundary.</p>
<p>This <b>does not</b> resolve parent directory entries (&quot;..&quot;) or symlinks:</p>

<pre>    path(&quot;foo/bar&quot;)-&gt;subsumes(&quot;foo/bar/../baz&quot;); # true
</pre>
<p>If such things are important to you, ensure that both paths are resolved to the filesystem with &quot;realpath&quot;:</p>

<pre>    my $p1 = path(&quot;foo/bar&quot;)-&gt;realpath;
    my $p2 = path(&quot;foo/bar/../baz&quot;)-&gt;realpath;
    if ( $p1-&gt;subsumes($p2) ) { ... }
</pre>
<p>Current API available since 0.048.</p> <h3>touch</h3>
<pre>    path(&quot;foo.txt&quot;)-&gt;touch;
    path(&quot;foo.txt&quot;)-&gt;touch($epoch_secs);
</pre>
<p>Like the Unix &quot;touch&quot; utility. Creates the file if it doesn't exist, or else changes the modification and access times to the current time. If the first argument is the epoch seconds then it will be used.</p>
<p>Returns the path object so it can be easily chained with other methods:</p>

<pre>    # won't die if foo.txt doesn't exist
    $content = path(&quot;foo.txt&quot;)-&gt;touch-&gt;slurp;
</pre>
<p>Current API available since 0.015.</p> <h3>touchpath</h3>
<pre>    path(&quot;bar/baz/foo.txt&quot;)-&gt;touchpath;
</pre>
<p>Combines &quot;mkdir&quot; and &quot;touch&quot;. Creates the parent directory if it doesn't exist, before touching the file. Returns the path object like &quot;touch&quot; does.</p>
<p>If you need to pass options, use &quot;mkdir&quot; and &quot;touch&quot; separately:</p>

<pre>    path(&quot;bar/baz&quot;)-&gt;mkdir( \%options )-&gt;child(&quot;foo.txt&quot;)-&gt;touch($epoch_secs);
</pre>
<p>Current API available since 0.022.</p> <h3>visit</h3>
<pre>    path(&quot;/tmp&quot;)-&gt;visit( \&amp;callback, \%options );
</pre>
<p>Executes a callback for each child of a directory. It returns a hash reference with any state accumulated during iteration.</p>
<p>The options are the same as for &quot;iterator&quot; (which it uses internally): &quot;recurse&quot; and &quot;follow_symlinks&quot;. Both default to false.</p>
<p>The callback function will receive a &quot;Path::Tiny&quot; object as the first argument and a hash reference to accumulate state as the second argument. For example:</p>

<pre>    # collect files sizes
    my $sizes = path(&quot;/tmp&quot;)-&gt;visit(
        sub {
            my ($path, $state) = @_;
            return if $path-&gt;is_dir;
            $state-&gt;{$path} = -s $path;
        },
        { recurse =&gt; 1 }
    );
</pre>
<p>For convenience, the &quot;Path::Tiny&quot; object will also be locally aliased as the $_ global variable:</p>

<pre>    # print paths matching /foo/
    path(&quot;/tmp&quot;)-&gt;visit( sub { say if /foo/ }, { recurse =&gt; 1} );
</pre>
<p>If the callback returns a <b>reference</b> to a false scalar value, iteration will terminate. This is not the same as &quot;pruning&quot; a directory search; this just stops all iteration and returns the state hash reference.</p>

<pre>    # find up to 10 files larger than 100K
    my $files = path(&quot;/tmp&quot;)-&gt;visit(
        sub {
            my ($path, $state) = @_;
            $state-&gt;{$path}++ if -s $path &gt; 102400
            return \0 if keys %$state == 10;
        },
        { recurse =&gt; 1 }
    );
</pre>
<p>If you want more flexible iteration, use a module like Path::Iterator::Rule.</p>
<p>Current API available since 0.062.</p> <h3>volume</h3>
<pre>    $vol = path(&quot;/tmp/foo.txt&quot;)-&gt;volume;   # &quot;&quot;
    $vol = path(&quot;C:/tmp/foo.txt&quot;)-&gt;volume; # &quot;C:&quot;
</pre>
<p>Returns the volume portion of the path. This is equivalent to what File::Spec would give from &quot;splitpath&quot; and thus usually is the empty string on Unix-like operating systems or the drive letter for an absolute path on &quot;MSWin32&quot;.</p>
<p>Current API available since 0.001.</p> <h2>EXCEPTION HANDLING</h2>
<p>Simple usage errors will generally croak. Failures of underlying Perl functions will be thrown as exceptions in the class &quot;Path::Tiny::Error&quot;.</p>
<p>A &quot;Path::Tiny::Error&quot; object will be a hash reference with the following fields:</p>
<ul> <li>&quot;op&quot; — a description of the operation, usually function call and any extra info</li> <li>&quot;file&quot; — the file or directory relating to the error</li> <li>&quot;err&quot; — hold $! at the time the error was thrown</li> <li>&quot;msg&quot; — a string combining the above data and a Carp-like short stack trace</li>
</ul>
<p>Exception objects will stringify as the &quot;msg&quot; field.</p> <h2>ENVIRONMENT</h2> <h3>PERL_PATH_TINY_NO_FLOCK</h3>
<p>If the environment variable &quot;PERL_PATH_TINY_NO_FLOCK&quot; is set to a true value then flock will NOT be used when accessing files (this is not recommended).</p> <h2>CAVEATS</h2> <h3>Subclassing not supported</h3>
<p>For speed, this class is implemented as an array based object and uses many direct function calls internally. You must not subclass it and expect things to work properly.</p> <h3>Tilde expansion (deprecated)</h3>
<p>Tilde expansion was a nice idea, but it can't easily be applied consistently across the entire API. This was a source of bugs and confusion for users. Therefore, it is <b>deprecated</b> and its use is discouraged. Limitations to the existing, legacy behavior follow.</p>
<p>Tilde expansion will only occur if the <b>first</b> argument to &quot;path&quot; begins with a tilde. <b>No other method does tilde expansion on its arguments</b>. If you want tilde expansion on arguments, you must explicitly wrap them in a call to &quot;path&quot;.</p>

<pre>    path( &quot;~/foo.txt&quot; )-&gt;copy( path( &quot;~/bar.txt&quot; ) );
</pre>
<p>If you need a literal leading tilde, use path(&quot;./~whatever&quot;) so that the argument to &quot;path&quot; doesn't start with a tilde, but the path still resolves to the current directory.</p>
<p>Behaviour of tilde expansion with a username for non-existent users depends on the output of &quot;glob&quot; on the system.</p> <h3>File locking</h3>
<p>If flock is not supported on a platform, it will not be used, even if locking is requested.</p>
<p>In situations where a platform normally would support locking, but the flock fails due to a filesystem limitation, Path::Tiny has some heuristics to detect this and will warn once and continue in an unsafe mode. If you want this failure to be fatal, you can fatalize the 'flock' warnings category:</p>

<pre>    use warnings FATAL =&gt; 'flock';
</pre>
<p>See additional caveats below.</p>
<p><i>NFS and BSD</i></p>
<p>On BSD, Perl's flock implementation may not work to lock files on an NFS filesystem. If detected, this situation will warn once, as described above.</p>
<p><i>Lustre</i></p>
<p>The Lustre filesystem does not support flock. If detected, this situation will warn once, as described above.</p>
<p><i>AIX and locking</i></p>
<p>AIX requires a write handle for locking. Therefore, calls that normally open a read handle and take a shared lock instead will open a read-write handle and take an exclusive lock. If the user does not have write permission, no lock will be used.</p> <h3>utf8 vs UTF-8</h3>
<p>All the *_utf8 methods by default use :encoding(UTF-8) -- either as :unix:encoding(UTF-8) (unbuffered, for whole file operations) or :raw:encoding(UTF-8) (buffered, for line-by-line operations). These are strict against the Unicode spec and disallows illegal Unicode codepoints or UTF-8 sequences.</p>
<p>Unfortunately, :encoding(UTF-8) is very, very slow. If you install Unicode::UTF8 0.58 or later, that module will be used by some *_utf8 methods to encode or decode data after a raw, binary input/output operation, which is much faster. Alternatively, if you install PerlIO::utf8_strict, that will be used instead of :encoding(UTF-8) and is also very fast.</p>
<p>If you need the performance and can accept the security risk, &quot;slurp({binmode =&gt; &quot;:unix:utf8&quot;})&quot; will be faster than :unix:encoding(UTF-8) (but not as fast as &quot;Unicode::UTF8&quot;).</p>
<p>Note that the *_utf8 methods read in <b>raw</b> mode. There is no CRLF translation on Windows. If you must have CRLF translation, use the regular input/output methods with an appropriate binmode:</p>

<pre>  $path-&gt;spew_utf8($data);                            # raw
  $path-&gt;spew({binmode =&gt; &quot;:encoding(UTF-8)&quot;}, $data; # LF -&gt; CRLF
</pre> <h3>Default IO layers and the open pragma</h3>
<p>If you have Perl 5.10 or later, file input/output methods (&quot;slurp&quot;, &quot;spew&quot;, etc.) and high-level handle opening methods ( &quot;filehandle&quot;, &quot;openr&quot;, &quot;openw&quot;, etc. ) respect default encodings set by the &quot;-C&quot; switch or lexical open settings of the caller. For UTF-8, this is almost certainly slower than using the dedicated &quot;_utf8&quot; methods if you have Unicode::UTF8 or PerlIP::utf8_strict.</p> <h2>TYPE CONSTRAINTS AND COERCION</h2>
<p>A standard MooseX::Types library is available at MooseX::Types::Path::Tiny. A Type::Tiny equivalent is available as Types::Path::Tiny.</p> <h2>SEE ALSO</h2>
<p>These are other file/path utilities, which may offer a different feature set than &quot;Path::Tiny&quot;.</p>
<ul> <li>File::chmod</li> <li>File::Fu</li> <li>IO::All</li> <li>Path::Class</li>
</ul>
<p>These iterators may be slightly faster than the recursive iterator in &quot;Path::Tiny&quot;:</p>
<ul> <li>Path::Iterator::Rule</li> <li>File::Next</li>
</ul>
<p>There are probably comparable, non-Tiny tools. Let me know if you want me to add a module to the list.</p>
<p>This module was featured in the 2013 Perl Advent Calendar &lt;http://www.perladvent.org/2013/2013-12-18.html&gt;.</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Path-Tiny/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Path-Tiny&gt;</p>

<pre>  git clone https://github.com/dagolden/Path-Tiny.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alex Efros &lt;powerman@powerman.name&gt;</li> <li>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</li> <li>Chris Williams &lt;bingos@cpan.org&gt;</li> <li>Dan Book &lt;grinnz@grinnz.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Doug Bell &lt;madcityzen@gmail.com&gt;</li> <li>Elvin Aslanov &lt;rwp.primary@gmail.com&gt;</li> <li>Flavio Poletti &lt;flavio@polettix.it&gt;</li> <li>Gabor Szabo &lt;szabgab@cpan.org&gt;</li> <li>Gabriel Andrade &lt;gabiruh@gmail.com&gt;</li> <li>George Hartzell &lt;hartzell@cpan.org&gt;</li> <li>Geraud Continsouzas &lt;geraud@scsi.nc&gt;</li> <li>Goro Fuji &lt;gfuji@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li> <li>Ian Sillitoe &lt;ian@sillit.com&gt;</li> <li>James Hunt &lt;james@niftylogic.com&gt;</li> <li>John Karr &lt;brainbuz@brainbuz.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Mark Ellis &lt;mark.ellis@cartridgesave.co.uk&gt;</li> <li>Martin H. Sluka &lt;fany@cpan.org&gt;</li> <li>Martin Kjeldsen &lt;mk@bluepipe.dk&gt;</li> <li>Martin Sluka &lt;martin@sluka.de&gt;</li> <li>Mary Ehlers &lt;regina.verb.ae@gmail.com&gt;</li> <li>Michael G. Schwern &lt;mschwern@cpan.org&gt;</li> <li>NATARAJ (Nikolay Shaplov) &lt;dhyan@nataraj.su&gt;</li> <li>Nicolas R &lt;nicolas@atoomic.org&gt;</li> <li>Nicolas Rochelemagne &lt;rochelemagne@cpanel.net&gt;</li> <li>Nigel Gregoire &lt;nigelgregoire@gmail.com&gt;</li> <li>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</li> <li>regina-verbae &lt;regina-verbae@users.noreply.github.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Roy Ivy III &lt;rivy@cpan.org&gt;</li> <li>Shlomi Fish &lt;shlomif@shlomifish.org&gt;</li> <li>Smylers &lt;Smylers@stripey.com&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>Toby Inkster &lt;tobyink@cpan.org&gt;</li> <li>Yanick Champoux &lt;yanick@babyl.dyndns.org&gt;</li> <li>yoshikazusawa &lt;883514+yoshikazusawa@users.noreply.github.com&gt;</li> <li>김도형 - Keedi Kim &lt;keedi@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
