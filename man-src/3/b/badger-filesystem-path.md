---
title: "Badger::Filesystem::Path(3)"
name: "badger-filesystem-path"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-filesystem-path/"
description: "Badger::Filesystem::Path – generic filesystem path object"
---

<p>Badger::Filesystem::Path – generic filesystem path object</p> <h2>SYNOPSIS</h2>
<pre><code>    # using Badger::Filesytem constructor subroutine
    use Badger::Filesystem 'Path';
    # use native OS-specific paths:
    $path = Path('/path/to/something');
    # or generic OS-independant paths
    $path = Path('path', 'to', 'something');
    # manual object construction
    use Badger::Filesystem::Path;
    # positional arguments
    $path = Badger::Filesystem::Path-&gt;new('/path/to/something');
    $path = Badger::Filesystem::Path-&gt;new(['path', 'to', 'something']);
    # named parameters
    $path = Badger::Filesystem::Path-&gt;new(
        path =&gt; '/path/to/something'
    );
    $path = Badger::Filesystem::Path-&gt;new(
        path =&gt; ['path', 'to', 'something']
    );
    # path inspection methods
    $path-&gt;path;                    # current path
    $path-&gt;base;                    # parent directory or path itself
    $path-&gt;parent;                  # directory object for base
    $path-&gt;extension                # filename .XXX extension
    $path-&gt;basename                 # filename without .XXX extension
    $path-&gt;is_absolute;             # path is absolute
    $path-&gt;is_relative;             # path is relative
    $path-&gt;exists;                  # returns true/false
    $path-&gt;must_exist;              # throws error if not
    @stats = $path-&gt;stat;           # returns list
    $stats = $path-&gt;stat;           # returns list ref
    # path translation methods
    $path-&gt;relative;                # relative to cwd
    $path-&gt;relative($base);         # relative to $base
    $path-&gt;absolute;                # relative to filesystem root
    $path-&gt;definitive;              # physical file location
    $path-&gt;collapse;                # resolve '.' and '..' in $path
    # path comparison methods
    $path-&gt;above($another_path);    # $path is ancestor of $another_path
    $path-&gt;below($another_path);    # $path is descendant of $another_path</code></pre><h2>INTRODUCTION</h2>
<p>This is the documentation for the &quot;Badger::Filesystem::Path&quot; module. It defines a base class object for the Badger::Filesystem::File and Badger::Filesystem::Directory objects which inherit (and in some cases redefine) the methods described below.</p>
<p>In other words, you should read this documentation first if you're working with Badger::Filesystem::File or Badger::Filesystem::Directory objects.</p> <h2>DESCRIPTION</h2>
<p>The &quot;Badger::Filesystem::Path&quot; module defines a base class object for representing paths in a real or virtual file system.</p>
<p>You can create a generic path object (e.g. to represent a path that doesn't relate to a specific file or directory in a file system), using the &quot;Path&quot; constructor method in Badger::Filesystem.</p>

<pre>    use Badger::Filesystem 'Path';
    my $path = Path('/path/to/something');
</pre>
<p>However in most cases you'll want to create a file or directory subclass object. The easiest way to do that is like this:</p>

<pre>    use Badger::Filesystem 'File Path';
    my $file = File('/path/to/file');
    my $dir  = Dir('/path/to/dir');
</pre>
<p>If you're concerned about portability to other operating systems and/or file systems, then you can specify paths as a list or reference to a list of component names.</p>

<pre>    my $file = File('path', 'to', 'file');
    my $dir  = Dir(['path', 'to', 'dir']);
</pre> <h2>METHODS</h2> <h3>new($path)</h3>
<p>Constructor method to create a new &quot;Badger::Filesystem::Path&quot; object. The path can be specified as a single positional argument, either as a text string or reference to list of path components.</p>

<pre>    # single text string
    $path = Badger::Filesystem::Path-&gt;new('/path/to/something');
    # reference to list
    $path = Badger::Filesystem::Path-&gt;new(['path', 'to', 'something']);
</pre>
<p>It can also be specified as a &quot;path&quot; named parameter.</p>

<pre>    # named parameter list
    $path = Badger::Filesystem::Path-&gt;new(
        path =&gt; '/path/to/something'
    );
    # reference to hash of named parameter(s)
    $path = Badger::Filesystem::Path-&gt;new({
        path =&gt; '/path/to/something'
    });
</pre>
<p>The constructor method also recognises the &quot;filesystem&quot; named parameter which can contain a reference to the Badger::Filesystem object or class that created it. In most cases you can rely on the Badger::Filesystem to create path objects for you, using either the <b>path()</b> method, or the <b>Path()</b> subroutine.</p>

<pre>    use Badger::Filesystem 'FS Path';
    # FS is alias for 'Badger::Filesystem'
    # Path() is constructor subrooutine
    my $path;
    # using the path() method
    $path = FS-&gt;path('/path/to/something');
    $path = FS-&gt;path('path', 'to', 'something');
    $path = FS-&gt;path(['path', 'to', 'something']);
    # using the Path() subroutine
    $path = Path('/path/to/something');
    $path = Path('path', 'to', 'something');
    $path = Path(['path', 'to', 'something']);
</pre>
<p>The examples that follow will use the Path() constructor subroutine.</p> <h3>init(\%config)</h3>
<p>Default initialisation method which subclasses (e.g. Badger::Filesystem::Directory and Badger::Filesystem::File) can redefine.</p> <h3><b>path()</b></h3>
<p>This method returns the path as a text string. It is called automatically whenever the path object is stringified.</p> <h3><b>is_absolute()</b></h3>
<p>Returns true if the path is absolute, false if not.</p> <h3><b>is_relative()</b></h3>
<p>Returns true if the path is relative, false if not.</p> <h3>absolute($base)</h3>
<p>Returns an absolute representation of the path, relative to the $base path passed as an argument, or the current working directory if $base is not specified.</p>

<pre>    # assume cwd is /foo/bar,
    my $path = Path('/baz/bam');
    print $path-&gt;absolute;                  # /foo/bar/baz/bam
    print $path-&gt;absolute('/wiz');          # /wiz/baz/bam
</pre> <h3>relative($base)</h3>
<p>Returns a relative representation of the path, relative to the $base path passed as an argument, or the current working directory if $base is not specified.</p>

<pre>    # assume cwd is /foo/bar,
    my $path = Path('/foo/bar/baz/bam');
    print $path-&gt;relative;                  # /baz/bam
    print $path-&gt;relative('/foo');          # /bar/baz/bam
</pre> <h3><b>definitive()</b></h3>
<p>Returns the definitive representation of the path which in most cases will be the same as the <b>absolute()</b> path.</p>
<p>However, if you're using a virtual filesystem, then the <i>definitive</i> path <i>will</i> include the virtual root directory, whereas a the <i>absolute</i> path will <i>not</i>.</p>

<pre>    my $vfs  = Badger::Filesystem::Virtual-&gt;new( root =&gt; '/my/vfs' );
    my $path = $vfs-&gt;file('/foo/bar');
    print $path-&gt;absolute;              # /foo/bar
    print $path-&gt;definitive;            # /my/vfs/foo/bar
</pre> <h3><b>canonical()</b></h3>
<p>This method returns the canonical representation of the path. In most cases this is the same as the absolute path (in fact the base class aliases the canonical() method directly to the <b>absolute()</b> method).</p>

<pre>    print Path('foo')-&gt;canonical;               # /your/current/path/foo
    print Path('/foo/bar')-&gt;canonical;          # /foo/bar
    print Path('/foo/bar/')-&gt;canonical;         # /foo/bar
    print Path('/foo/bar.txt')-&gt;canonical;      # /foo/bar.txt
</pre>
<p>Note that the &quot;Badger::Filesystem::Path&quot; base class will <i>remove</i> any trailing slashes (or whatever the appropriate directory separator is for your filesystem) from the end of an absolute path.</p>
<p>In the case of directories, implemented by the Badger::Filesystem::Directory subclass, a trailing slash (or relevant separator for your filesystem) will be added.</p>

<pre>    print Dir('/foo/bar')-&gt;canonical;          # /foo/bar/
</pre>
<p>This is done by delegation to the <b>slash_directory()</b> method in Badger::Filesystem.</p> <h3><b>collapse()</b></h3>
<p>Reduces the path to its simplest form by resolving and removing any &quot;.&quot; (current directory) and &quot;..&quot; (parent directory) components (or whatever the corresponding tokens are for the current and parent directories of your filesystem).</p>

<pre>    my $path = Path('/foo/bar/../baz')-&gt;collapse;
    print $path;   # /foo/baz
</pre>
<p>See the <b>collapse_dir()</b> method in Badger::Filesystem for further information.</p> <h3>above($child)</h3>
<p>Returns true if the path is &quot;above&quot; the $child path passed as an argument. Formally, we say that the path is an <i>ancestor</i> of $child meaning that it is the parent directory, or grand-parent, or great-grand-parent, and so on.</p>

<pre>    my $parent = Path('/foo/bar');
    my $child  = Path('/foo/bar/baz');
    $parent-&gt;above($child);                 # true
</pre>
<p>This is implemented as a simple prefix match. That is, the parent path must appear at the start of the child path. Consequently, this method will not account for symbolic links or other similar filesystem features, and it may not work properly on systems that don't follow this convention (although there are none that I'm aware of).</p> <h3>below($parent)</h3>
<p>Returns true if the path is &quot;below&quot; the $parent path passed as an argument. Formally, we say that the path is a <i>descendant</i> of $parent meaning that it is an immediate sub-directory, or sub-sub-directory, and so on.</p>

<pre>    my $parent = Path('/foo/bar');
    my $child  = Path('/foo/bar/baz');
    $child-&gt;below($parent);                 # true
</pre>
<p>Like <b>above()</b>, this is implemented using a simple prefix match.</p> <h3><b>base()</b></h3>
<p>Returns the base directory of a path. For Badger::Filesystem::Path and Badger::Filesystem::Directory objects, this method will return the complete path.</p>

<pre>    print Path('/foo/bar')-&gt;base;           # /foo/bar
    print Directory('/foo/bar')-&gt;base;      # /foo/bar
</pre>
<p>However the Badger::Filesystem::File module returns the parent directory in which the file is located.</p>

<pre>    print File('/foo/bar')-&gt;base;           # /foo
</pre> <h3>parent($skip_generations) / up($skip_generations)</h3>
<p>Returns a Badger::Filesystem::Directory object representing the parent directory for a path.</p>

<pre>    Path-&gt;('/foo/bar')-&gt;parent;             # path object for /foo
</pre>
<p>A numerical argument can be provided to indicate the number of generation you want to skip. A value of 0 is the same as providing no argument - it returns the parent. A value of 1 skips the parent and returns the grand-parent, and so on.</p>

<pre>    Path-&gt;('/foo/bar/baz/bam')-&gt;parent(2);  # path object for /foo
</pre>
<p>The root directory will be returned if you try to skip too many generations.</p>

<pre>    Path-&gt;('/foo/bar/baz/bam')-&gt;parent(20); # path object for /
</pre> <h3><b>path_up()</b></h3>
<p>This returns a text string representing the parent of a path. If the path contains multiple items (e.g. '/foo/bar' or 'foo/bar') then the last item will be removed (e.g. resulting in '/foo' or 'foo' respectively). If an absolute path contains one item or none (e.g. '/foo' or '/') then the root directory ('/') will be returned. A relative path with only one item (e.g. 'foo') is assumed to be relative to the current working directory which will be returned (e.g. '/path/to/current/dir').</p> <h3><b>exists()</b></h3>
<p>Returns true if the path exists in the filesystem (e.g. as a file, directory, or some other entry), or false if not.</p>

<pre>    if ($path-&gt;exists) {
        print &quot;$path already exists\n&quot;;
    }
    else {
        print &quot;Creating $path\n&quot;;
        # ...etc...
    }
</pre> <h3>must_exist($create)</h3>
<p>Checks that the path exists (by calling <b>exists()</b>) and throws an error if it doesn't.</p>

<pre>    $path-&gt;must_exist;                      # no need to check return value
</pre>
<p>The $create flag can be set to have it attempt to <b>create()</b> itself if it doesn't already exist. However, this only makes sense for file and directory subclasses and not base class paths.</p>

<pre>    $dir-&gt;must_exist(1);                    # create if it doesn't
</pre> <h3><b>create()</b></h3>
<p>In the base class this will method will throw an error. You can't physically create an abstract path unless you know what kind of concrete entity (e.g. file or directory) it maps onto. In other words, the <b>create()</b> method will only work for the Badger::Filesystem::File and Badger::Filesystem::Directory subclasses.</p>

<pre>    $path-&gt;create;                          # FAIL
    $dir-&gt;create;                           # OK
    $file-&gt;create;                          # OK
</pre> <h3>chmod($perms)</h3>
<p>This method changes the file permissions on a file or directory.</p>

<pre>    $file-&gt;chmod(0775);
</pre> <h3><b>stat()</b></h3>
<p>Performs a filesystem &quot;stat&quot; on the path and returns a list (in list context), or a reference to a list (in scalar context) containing the 13 information elements.</p>

<pre>    @list = $path-&gt;stat;                    # list context
    $list = $path-&gt;stat;                    # scalar context
</pre>
<p>A summary of the fields is shown below. See &quot;perldoc -f stat&quot; for complete details. Each of the individual fields can also be accessed via their own methods, also listed in the table.</p>

<pre>    Field   Method          Description
    ------------------------------------------------------------------------
      0     device()        device number of filesystem
      1     inoode()        inode number
      2     mode()          file mode  (type and permissions)
      3     links()         number of (hard) links to the file
      4     user()          numeric user ID of file’s owner
      5     group()         numeric group ID of file’s owner
      6     device_type()   the device identifier (special files only)
      7     size()          total size of file, in bytes
      8     atime()         last access time in seconds since the epoch
      9     mtime()         last modify time in seconds since the epoch
     10     ctime()         inode change time in seconds since the epoch (*)
     11     block_size()    preferred block size for file system I/O
     12     blocks()        actual number of blocks allocated
</pre>
<p>In addition to those that are returned by Perl's inbuilt &quot;stat&quot; function, this method returns four additional flags.</p>

<pre>     13     readable()      file is readable by current process
     14     writeable()     file is writeable by current process
     15     executable()    file is executable by current process
     16     owner()         file is owned by current process
</pre> <h3><b>stats()</b></h3>
<p>A wrapper around the <b>stat()</b> method which caches the results to avoid making repeated filesystem calls.</p>

<pre>    @list = $path-&gt;stats;                   # list context
    $list = $path-&gt;stats;                   # scalar context
</pre>
<p>Note that the <b>accessed()</b>, <b>created()</b> and <b>modified()</b> methods also cache the Badger::Timestamp objects they create to represent the access, creation and modification times respectively.</p> <h3><b>restat()</b></h3>
<p>Clears any cached values stored by the <b>stats()</b>, <b>accessed()</b>, <b>created()</b> and <b>modified()</b> methods and calls <b>stats()</b> to reload (and re-cache) the data from a <b>stat()</b> call.</p> <h3><b>device()</b></h3>
<p>Returns the device number for the file. See <b>stat()</b>.</p> <h3><b>inode()</b></h3>
<p>Returns the inode number for the file. See <b>stat()</b>.</p> <h3><b>mode()</b></h3>
<p>Returns the file mode for the file. Note that this contains both the file type and permissions. See <b>stat()</b>.</p> <h3><b>permissions()</b> / <b>perms()</b></h3>
<p>Returns the file permissions. This is equivalent to &quot;$file-&gt;mode &amp; 0777&quot;.</p> <h3><b>links()</b></h3>
<p>Returns the number of hard links to the file. See <b>stat()</b>.</p> <h3><b>user()</b></h3>
<p>Returns the numeric user ID of the file's owner. See <b>stat()</b>.</p> <h3><b>group()</b></h3>
<p>Returns the numeric group ID of the file's group. See <b>stat()</b>.</p> <h3><b>device_type()</b></h3>
<p>Returns the device identifier (for special files only). See <b>stat()</b>.</p> <h3><b>size()</b></h3>
<p>Returns the total size of the file in bytes. See <b>stat()</b>.</p> <h3><b>atime()</b></h3>
<p>Returns the time (in seconds since the epoch) that the file was last accessed. See <b>stat()</b>.</p> <h3><b>accessed()</b></h3>
<p>Returns a Badger::Timestamp object for the <b>atime()</b> value. This object will auto-stringify to produce an ISO-8601 formatted date. You can also call various methods to access different parts of the time and/or date.</p>

<pre>    print $file-&gt;accessed;              # 2009/04/20 16:25:00
    print $file-&gt;accessed-&gt;date;        # 2009/04/20
    print $file-&gt;accessed-&gt;year;        # 2009
</pre> <h3><b>mtime()</b></h3>
<p>Returns the time (in seconds since the epoch) that the file was last modified. See <b>stat()</b>.</p> <h3><b>modified()</b></h3>
<p>Returns a Badger::Timestamp object for the <b>mtime()</b> value.</p>

<pre>    print $file-&gt;modified;              # 2009/04/20 16:25:00
    print $file-&gt;modified-&gt;time;        # 16:25:0
    print $file-&gt;modified-&gt;hour;        # 16
</pre> <h3><b>ctime()</b></h3>
<p>Returns the time (in seconds since the epoch) that the file was created. See <b>stat()</b>.</p> <h3><b>created()</b></h3>
<p>Returns a Badger::Timestamp object for the <b>ctime()</b> value.</p>

<pre>    print $file-&gt;created;               # 2009/04/20 16:25:00
    print $file-&gt;created-&gt;date;         # 2009/04/20
    print $file-&gt;created-&gt;time;         # 16:25:00
</pre> <h3><b>block_size()</b></h3>
<p>Returns the preferred block size for file system I/O on the file. See <b>stat()</b>.</p> <h3><b>blocks()</b></h3>
<p>Returns the actual number of blocks allocated to the file. See <b>stat()</b>.</p> <h3><b>readable()</b></h3>
<p>Returns a true value if the file is readable by the current user (i.e. the owner of the current process), false if not. See <b>stat()</b>.</p> <h3><b>writeable()</b></h3>
<p>Returns a true value if the file is writeable by the current user (i.e. the owner of the current process), false if not. See <b>stat()</b>.</p> <h3><b>executable()</b></h3>
<p>Returns a true value if the file is executable by the current user (i.e. the owner of the current process), false if not. See <b>stat()</b>.</p> <h3><b>owner()</b></h3>
<p>Returns a true value if the file is owned by the current user (i.e. the owner of the current process), false if not. See <b>stat()</b>.</p> <h3><b>filesystem()</b></h3>
<p>Returns a reference to a Badger::Filesystem object, or the name of the filesystem class (e.g. Badger::Filesystem or a subclass) that created the path object. If this is undefined then the default value defined in the $FILESYSTEM class variable is returned. Unless you've changed it, or re-defined it in a subclass, this value will be &quot;Badger::Filesystem&quot;.</p>
<p>The end result is that you can use the &quot;filesystem&quot; method to access a Badger::Filesystem object or class through which you can perform other filesystem related operations. This is used internally by a number of method.</p>

<pre>    # access filesystem via existing path
    $path-&gt;filesystem-&gt;dir('/a/new/directory/object');
    # same as
    Badger::Filesystem-&gt;dir('/a/new/directory/object');
</pre> <h3>visit($visitor)</h3>
<p>Entry point for a filesystem visitor to visit a filesystem path. A reference to a Badger::Filesystem::Visitor object (or subclass) should be passed as the first argument.</p>

<pre>    use Badger::Filesystem::Visitor;
    my $visitor = Badger::Filesystem::Visitor-&gt;new( recurse =&gt; 1 );
    $path-&gt;visit($visitor);
</pre>
<p>Alternately, a list or reference to a hash array of named parameters may be provided. These will be used to instantiate a new Badger::Filesystem::Visitor object (via the Badger::Filesystem <b>visitor()</b> method) which will then be applied to the path. If no arguments are passed then a visitor is created with a default configuration.</p>

<pre>    # either list of named params
    $path-&gt;visit( recurse =&gt; 1 );
    # or reference to hash array
    $path-&gt;visit({ recurse =&gt; 1});
</pre>
<p>The method then calls the visitor <b>visit()</b> passing $self as an argument to begin the visit.</p> <h3>accept($visitor)</h3>
<p>This method is called to dispatch a visitor to the correct method for a filesystem object. In the Badger::Filesystem::Path base class, it calls the visitor <b>visit_path()</b> method, passing the $self object reference as an argument. Subclasses redefine this method to call other visitor methods.</p> <h3>enter($visitor)</h3>
<p>This is a special case of the <b>accept()</b> method which subclasses (e.g. directory) use to differentiate between the initial entry point of a visitor and subsequent visits to directories contained therein. In the base class it simply delegates to the <b>accept()</b> method.</p> <h3>collect(\%params)</h3>
<p>This is a short-cut to call the <b>visit()</b> method and then the <b>collect()</b> method on the Badger::Filesystem::Visitor object returned.</p>

<pre>    # short form
    my @items = $path-&gt;collect( files =&gt; 1, dirs =&gt; 0 );
    # long form
    my @items = $path-&gt;visit( files =&gt; 1, dirs =&gt; 0 )-&gt;collect;
</pre> <h3><b>metadata()</b> / <b>meta()</b></h3>
<p>This method allows you to associate metadata with a path. The method accepts multiple arguments to set metadata:</p>

<pre>    $path-&gt;metadata( title =&gt; 'An Example', author =&gt; 'Arthur Dent' );
</pre>
<p>It also accepts a single argument to fetch a metadata item:</p>

<pre>    print $path-&gt;metadata('author');        # Arthur Dent
</pre>
<p>You can also call it without arguments. The method returns a reference to a hash array of metadata items.</p>

<pre>    my $meta = $path-&gt;metadata;
    print $meta-&gt;{ author };                # Arthur Dent
</pre> <h2>STUB METHODS</h2>
<p>The following methods serve little or no purpose in the &quot;Badger::Filesystem::Path&quot; base class. They are redefined by the &quot;Badger::Filesystem::Directory&quot; and &quot;Badger::Filesystem::File&quot; modules to do the right thing.</p> <h3><b>is_file()</b></h3>
<p>This method always returns false in the &quot;Badger::Filesystem::Path&quot; base class. The &quot;Badger::Filesystem::File&quot; subclass redefines this to return true. NOTE: this may be changed to examine the filesystem and return true if the path references a file.</p> <h3><b>is_directory()</b> / <b>is_dir()</b></h3>
<p>This method always returns false in the &quot;Badger::Filesystem::Path&quot; base class. The &quot;Badger::Filesystem::Directory&quot; subclass redefines this to return true. NOTE: this may be changed to examine the filesystem and return true if the path references a file.</p> <h3><b>volume()</b> / <b>vol()</b></h3>
<p>Returns any volume defined as part of the path. This method does nothing in the &quot;Badger::Filesystem::Path&quot; base class.</p> <h3><b>directory()</b> / <b>dir()</b></h3>
<p>Returns the directory portion of a path. This method does nothing in the &quot;Badger::Filesystem::Path&quot; base class.</p> <h3><b>name()</b></h3>
<p>Returns the file name portion of a path. This method does nothing in the &quot;Badger::Filesystem::Path&quot; base class.</p> <h3><b>extension()</b> / <b>ext()</b></h3>
<p>Returns any file extension portion following the final &quot;.&quot; in the path. This works in the &quot;Badger::Filesystem::Path&quot; base class by looking at the full path.</p>

<pre>    print Path('/foo/bar.txt')-&gt;extension;      # txt
</pre> <h3><b>basename()</b> / <b>base_name()</b></h3>
<p>Returns the filename <i>without</i> the file extension following the final &quot;.&quot; in the path. This works (for some definition of &quot;works&quot;) in the &quot;Badger::Filesystem::Path&quot; base class by looking at the path <b>name()</b>, if defined, or the full &quot;path&quot; if not. Note that this will produce unexpected results in some cases due to the fact that the base class does not define a value for <b>name()</b>. e.g.</p>

<pre>    print Path('/foo/bar.txt')-&gt;basename;       # /foo/bar
</pre>
<p>However, in most cases you would be using this through a Badger::Filesystem::File subclass which will product the correct results.</p>

<pre>    print File('/foo/bar.txt')-&gt;basename;       # bar
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The &quot;Badger::Filesystem&quot; modules are built around a number of existing Perl modules, including File::Spec, File::Path, Cwd, IO::File, IO::Dir and draw heavily on ideas in Path::Class.</p>
<p>Please see the ACKNOWLEDGEMENTS in Badger::Filesystem for further information.</p> <h2>SEE ALSO</h2>
<p>Badger::Filesystem, Badger::Filesystem::File, Badger::Filesystem::Directory, Badger::Filesystem::Visitor.</p>
