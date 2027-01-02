---
title: "Badger::Filesystem::Directory(3)"
name: "badger-filesystem-directory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-filesystem-directory/"
description: "Badger::Filesystem::Directory – directory object"
---

<p>Badger::Filesystem::Directory – directory object</p> <h2>SYNOPSIS</h2>
<pre><code>    # using either of Badger::Filesytem constructor subroutines
    use Badger::Filesystem 'Dir Directory';
    
    # use native OS-specific paths:
    $dir = Dir('/path/to/dir');
    
    # or generic OS-independent paths
    $dir = Dir('path', 'to', 'dir');
    # Dir is short for Directory if you prefer longness
    $dir = Directory('/path/to/dir');
    $dir = Directory('path', 'to', 'dir');
    # manual object construction
    use Badger::Filesystem::Directory;
    
    # positional arguments
    $dir = Badger::Filesystem::Directory-&gt;new('/path/to/file');
    $dir = Badger::Filesystem::Directory-&gt;new(['path', 'to', 'file']);
    
    # named parameters
    $dir = Badger::Filesystem::Directory-&gt;new(
        path =&gt; '/path/to/dir'              # native
    );
    $dir = Badger::Filesystem::Directory-&gt;new(
        path =&gt; ['path', 'to', 'dir']       # portable
    );
    
    # path inspection methods
    $dir-&gt;path;                     # full path
    $dir-&gt;directory;                # same as path()
    $dir-&gt;dir;                      # alias to directory()
    $dir-&gt;base;                     # same as path()
    $dir-&gt;volume;                   # path volume (e.g. C:)
    $dir-&gt;is_absolute;              # path is absolute
    $dir-&gt;is_relative;              # path is relative
    $dir-&gt;exists;                   # returns true/false
    $dir-&gt;must_exist;               # throws error if not
    @stats = $dir-&gt;stat;            # returns list
    $stats = $dir-&gt;stat;            # returns list ref
    # path translation methods
    $dir-&gt;relative;                 # relative to cwd
    $dir-&gt;relative($base);          # relative to $base
    $dir-&gt;absolute;                 # relative to filesystem root
    $dir-&gt;definitive;               # physical file location
    $dir-&gt;collapse;                 # resolve '.' and '..' in $file path
    
    # path comparison methods
    $dir-&gt;above($another_path);     # $dir is ancestor of $another_path
    $dir-&gt;below($another_path);     # $dir is descendant of $another_path
    
    # directory manipulation methods
    $dir-&gt;create;                   # create directory
    $dir-&gt;delete;                   # delete directory
    $fh = $dir-&gt;open;               # open directory to read
    
    # all-in-one read/write methods
    @data  = $dir-&gt;read;             # return directory index
    @kids  = $dir-&gt;children;         # objects for each file/subdir
    @files = $dir-&gt;files;            # objects for each file in dir
    @dirs  = $dir-&gt;dirs;             # objects for each sub-dir in dir
    @dirs  = $dir-&gt;directories;      # same as dirs()</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Badger::Filesystem::Directory&quot; module is a subclass of Badger::Filesystem::Path for representing directories in a file system.</p>
<p>You can create a file object using the &quot;Dir&quot; constructor function in Badger::Filesystem. This is also available as &quot;Directory&quot; if you prefer longer names.</p>

<pre>    use Badger::Filesystem 'Dir';
</pre>
<p>Directory paths can be specified as a single string using your native filesystem format or as a list or reference to a list of items in the path for platform-independent paths.</p>

<pre>    my $dir = Dir('/path/to/dir');
</pre>
<p>If you're concerned about portability to other operating systems and/or file systems, then you can specify the directory path as a list or reference to a list of component names.</p>

<pre>    my $dir = Dir('path', 'to', 'dir');
    my $dir = Dir(['path', 'to', 'dir']);
</pre> <h2>METHODS</h2>
<p>In addition to the methods inherited from Badger::Filesystem::Path, the following methods are defined or re-defined.</p> <h3>init(\%config)</h3>
<p>Customised initialisation method specific to directories.</p> <h3>exists</h3>
<p>Returns true if the directory exists in the filesystem. Returns false if the directory does not exists or if it is not a directory (e.g. a file).</p> <h3><b>is_directory()</b> / <b>is_dir()</b></h3>
<p>This method returns true for all &quot;Badger::Filesystem::Directory&quot; instances.</p> <h3><b>volume()</b> / <b>vol()</b></h3>
<p>Returns any volume defined as part of the path. This is most commonly used on Win32 platforms to indicate drive letters, e.g. &quot;C:&quot;.</p>

<pre>    # on MS Windows
    print Dir('C:\\foo\\bar')-&gt;volume;   # C
</pre> <h3><b>base()</b></h3>
<p>This always returns $self for directories.</p> <h3><b>canonical()</b></h3>
<p>This returns the canonoical representation of the directory path. This is the absolute path with a trailing slash added (or whatever the relevant directory separator is for your filesystem).</p>

<pre>    print Dir('/foo/bar')-&gt;canonical;   # /foo/bar/
</pre> <h3><b>directory()</b> / <b>dir()</b></h3>
<p>Returns the complete directory path when called without arguments. This is effectively the same thing as path() or base() returns, given that this object <i>is</i> a directory.</p>
<p>This can also be used with an argument to locate another directory relative to this one.</p>

<pre>    my $dir = Dir('/path/to/dir');
    print $dir-&gt;dir;                    # /path/to/dir (auto-stringified)
    print $dir-&gt;dir('subdir');          # /path/to/dir/subdir (ditto)
</pre>
<p>Directories are returned as new &quot;Badger::Filesystem::Directory&quot; objects. The above examples are relying on the auto-stringification to display the path when printed.</p> <h3>file($name)</h3>
<p>This method can be used to locate a file relative to the directory. The file is returned as a Badger::Filesystem::File object.</p>

<pre>    my $dir  = Dir('/path/to/dir');
    my $file = $dir-&gt;file('example.txt');
    print $file-&gt;path;                  # /path/to/dir/example.txt
    print $file;                        # same (auto-stringified)
</pre> <h3><b>create()</b></h3>
<p>This method can be used to create the directory if it doesn't already exist.</p>

<pre>    Dir('/path/to/dir')-&gt;create;
</pre> <h3><b>delete()</b></h3>
<p>This method deletes the directory permanently. Use it wisely.</p>

<pre>    Dir('/tmp/junk')-&gt;delete;
</pre> <h3>mkdir($subdir)</h3>
<p>This method can be used to create a sub-directory.</p>

<pre>    my $dir = Dir('/tmp');
    $dir-&gt;mkdir('junk');                # /tmp/junk
</pre>
<p>When called without an argument it has the same effect as <b>create()</b> in creating itself.</p>

<pre>    my $dir = Dir('/tmp/junk');
    $dir-&gt;mkdir;                        # same as $dir-&gt;create
</pre> <h3>rmdir($subdir);</h3>
<p>This does the opposite of <b>mkdir()</b> but works in the same way. It can be used to delete a sub-directory:</p>

<pre>    my $dir = Dir('/tmp');
    $dir-&gt;rmdir('junk');                # /tmp/junk
</pre>
<p>Or the directory itself when called without an argument:</p>

<pre>    my $dir = Dir('/tmp/junk');
    $dir-&gt;rmdir;                        # same as $dir-&gt;delete
</pre> <h3><b>open()</b></h3>
<p>This method opens the directory and returns an IO::Dir handle to it.</p>

<pre>    $fh = $dir-&gt;open;
    while (defined($item = $fh-&gt;read)) {
        print $item, &quot;\n&quot;;
    }
</pre> <h3>read($all)</h3>
<p>This method read the contents of the directory. It returns a list (in list context) or a reference to a list (in scalar context) containing the names of the entries in the directory.</p>

<pre>    my @entries = $dir-&gt;read;           # list in list context
    my $entries = $dir-&gt;read;           # list ref in scalar context
</pre>
<p>By default, the &quot;.&quot; and &quot;..&quot; directories (or the equivalents for your file system) are ignored. Pass a true value for the $all flag if you want them included.</p> <h3>children($all)</h3>
<p>Returns the entries of a directory as Badger::Filesystem::File or Badger::Filesystem::Directory objects. Returns a list (in list context) or a reference to a list (in scalar context).</p>

<pre>    my @kids = $dir-&gt;children;          # list in list context
    my $kids = $dir-&gt;children;          # list ref in scalar context
</pre> <h3><b>files()</b></h3>
<p>Returns a list (in list context) or a reference to a list (in scalar context) of all the files in a directory as Badger::Filesystem::File objects.</p>

<pre>    my @files = $dir-&gt;files;            # list in list context
    my $files = $dir-&gt;files;            # list ref in scalar context
</pre> <h3><b>directories()</b> / <b>dirs()</b></h3>
<p>Returns a list (in list context) or a reference to a list (in scalar context) of all the sub-directories in a directory as Badger::Filesystem::Directory objects.</p>

<pre>    my @dirs = $dir-&gt;dirs;              # list in list context
    my $dirs = $dir-&gt;dirs;              # list ref in scalar context
</pre> <h3>visit($visitor)</h3>
<p>Entry point for a filesystem visitor for visit a directory. A reference to a Badger::Filesystem::Visitor object (or subclass) should be passed as the first argument.</p>

<pre>    use Badger::Filesystem::Visitor;
    
    my $visitor = Badger::Filesystem::Visitor-&gt;new( in_dirs =&gt; 1 );
    $dir-&gt;visit($visitor);
</pre>
<p>Alternately, a list or reference to a hash array of named parameters may be provided. These will be used to instantiate a new Badger::Filesystem::Visitor object (via the Badger::Filesystem <b>visitor()</b> method) which will then be applied to the directory. If no arguments are passed then a visitor is created with a default configuration.</p>

<pre>    # either list of named params
    $dir-&gt;visit( in_dirs =&gt; 1 );
    
    # or reference to hash array
    $dir-&gt;visit({ in_dirs =&gt; 1});
</pre>
<p>The method then calls the visitor <b>visit()</b> passing $self as an argument to begin visiting the directory.</p> <h3>accept($visitor)</h3>
<p>This method is called to dispatch a visitor to the correct method for a filesystem object. In the Badger::Filesystem::Directory class, it calls the visitor <b>visit_directory()</b> method, passing the $self object reference as an argument.</p> <h3>enter($visitor)</h3>
<p>This is a custom variant of the <b>accept()</b> method which is called by a visitor when it first enters a filesystem. Instead of calling the visitor <b>visit_directory()</b> method, it calls <b>visit_directory_children()</b> passing $self as an argument to begin visiting the files and sub-directories contained in this directory.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The &quot;Badger::Filesystem&quot; modules are built around a number of existing Perl modules, including File::Spec, File::Path, Cwd, IO::File, IO::Dir and draw heavily on ideas in Path::Class.</p>
<p>Please see the ACKNOWLEDGEMENTS in Badger::Filesystem for further information.</p> <h2>SEE ALSO</h2>
<p>Badger::Filesystem, Badger::Filesystem::Path, Badger::Filesystem::File, Badger::Filesystem::Visitor.</p>
