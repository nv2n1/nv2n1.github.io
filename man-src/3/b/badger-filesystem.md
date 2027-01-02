---
title: "Badger::Filesystem(3)"
name: "badger-filesystem"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-filesystem/"
description: "Badger::Filesystem – filesystem functionality"
---

<p>Badger::Filesystem – filesystem functionality</p> <h2>SYNOPSIS</h2>
<p>The "Badger::Filesystem" module defines a number of importable constructor functions for creating objects that represents files, directories and generic paths in a filesystem.</p><pre><code>    use Badger::Filesystem 'cwd Cwd Path File Dir Directory';
    use Badger::Filesystem 'cwd :types';        # same thing
    
    # cwd returns current working directory as text string, 
    # Cwd return it as a Badger::Filesystem::Directory object
    print cwd;                                  # /path/to/cwd
    print Cwd-&gt;parent;                          # /path/to
    
    # create Badger::Filesystem::Path/File/Directory objects using
    # native OS-specific paths:
    $path = Path('/path/to/file/or/dir');
    $file = File('/path/to/file');
    $dir  = Dir('/path/to/directory');           # short name
    $dir  = Directory('/path/to/directory');     # long name
    
    # or generic OS-independant paths
    $path = File('path', 'to', 'file', 'or', 'dir');
    $file = File('path', 'to', 'file');
    $dir  = Dir('path', 'to', 'directory');
    $dir  = Directory('path', 'to', 'directory');</code></pre><p>These constructor functions are simply shortcuts to "Badger::Filesystem" class methods.</p><pre><code>    use Badger::Filesystem;
    
    # we'll just show native paths from now on for brevity
    $path = Badger::Filesystem-&gt;path('/path/to/file/or/dir');
    $file = Badger::Filesystem-&gt;file('/path/to/file');
    $dir  = Badger::Filesystem-&gt;dir('/path/to/directory');
    # 'FS' is an alias for 'Badger::Filesystem' 4 lzy ppl lk me
    use Badger::Filesystem 'FS'
    
    $path = FS-&gt;path('/path/to/file/or/dir');
    $file = FS-&gt;file('/path/to/file');
    $dir  = FS-&gt;dir('/path/to/directory');</code></pre><p>You can also create "Badger::Filesystem" objects.</p><pre><code>    my $fs = Badger::Filesystem-&gt;new;
    
    $path = $fs-&gt;path('/path/to/file/or/dir');
    $file = $fs-&gt;file('/path/to/file');
    $dir  = $fs-&gt;dir('/path/to/directory');</code></pre><h2>INTRODUCTION</h2>
<p>This is the documentation for the &quot;Badger::Filesystem&quot; module. You probably don't need to read it. If you're looking for an easy way to access and manipulate files and directories, then all you need to know to get started is this:</p>

<pre>    use Badger::Filesystem 'File Dir';
    
    my $file = File('/path/to/file');       # Badger::Filesystem::File
    my $dir  = Dir('/path/to/directory');   # Badger::Filesystem::Directory
</pre>
<p>The <b>File()</b> and <b>Dir()</b> subroutines are used to create Badger::Filesystem::File and Badger::Filesystem::Directory objects. You should read the documentation for those modules first as they cover pretty much everything you need to know about working with files and directories for simple day-to-day tasks. In fact, you should start with the documentation for Badger::Filesystem::Path because that's the base class for both of them.</p>
<p>If you want to do something a little more involved than inspecting, reading and writing files, or if you want to find out more about the filesystem functionality hidden behind the file and directory objects, then read on!</p> <h2>DESCRIPTION</h2>
<p>The &quot;Badger::Filesystem&quot; module defines an object class for accessing and manipulating files and directories in a file system. It provides a number of methods that encapsulate the behaviours of various other filesystem related modules, including File::Spec, File::Path, IO::File, IO::Dir and Cwd. For example:</p>

<pre>    # path manipulation
    my $dir  = Badger::Filesystem-&gt;join_dir('foo', 'bar', 'baz');
    my @dirs = Badger::Filesystem-&gt;split_dir('foo/bar/baz');
    
    # path inspection
    Badger::Filesystem-&gt;is_relative('foo/bar/baz');     # true
    Badger::Filesystem-&gt;is_absolute('foo/bar/baz');     # false
    
    # file manipulation
    Badger::Filesystem-&gt;write_file('/path/to/file', 'Hello World');
    Badger::Filesystem-&gt;delete_file('/path/to/file')
    
    # directory manipulation
    Badger::Filesystem-&gt;cwd;
    Badger::Filesystem-&gt;mkdir('/path/to/dir')
</pre>
<p>If you get tired of writing &quot;Badger::Filesystem&quot; over and over again, you can import the &quot;FS&quot; symbol which is an alias to it (or you can define your own alias of course).</p>

<pre>    use Badger::Filesystem 'FS';
    
    FS-&gt;is_relative('foo/bar/baz');     # true
    FS-&gt;is_absolute('foo/bar/baz');     # false
</pre>
<p>The &quot;Badger::Filesystem&quot; module also defines methods that create objects to represent files (Badger::Filesystem::File), directories (Badger::Filesystem::Directory), and generic paths (Badger::Filesystem::Path) that may refer to a file, directory, or a resource that doesn't physically exist (e.g. a URI).</p>
<p>These are very similar (although not identical) to the corresponding Path::Class modules which you may already be familiar with. The main difference between them is that &quot;Badger&quot; files, directories and paths are <i>flyweight</i> objects that call back to the &quot;Badger::Filesystem&quot; to perform any filesystem operations. This gives us a more control over restricting certain filesystem operations (e.g. writing files) and more flexibility in what we define a filesystem to be (e.g. allowing virtually mounted and/or composite file systems - see Badger::Filesystem::Virtual for further details).</p>

<pre>    use Badger::Filesystem 'FS';
    
    # file manipulation - via Badger::Filesystem::File object
    my $file = FS-&gt;file('/path/to/file');
    print $file-&gt;size;                  # metadata
    print $file-&gt;modified;              # more metadata
    my $text = $file-&gt;read;             # read file content
    $file-&gt;write(&quot;New content&quot;);        # write file content
    # directory manipulation - via Badger::Filesystem::Directory object
    my $dir = FS-&gt;directory('/path/to/dir');
    print $dir-&gt;mode;                   # metadata
    print $dir-&gt;modified;               # more metadata
    my @entries = $dir-&gt;read;           # read directory entries
    my $file = $dir-&gt;file('foo');       # fetch a file
    my $sub  = $dir-&gt;dir('bar');        # fetch a sub-directory
</pre>
<p>The module also defines the <b>Path()</b>, <b>File()</b> and <b>Directory()</b> subroutines to easily create Badger::Filesystem::Path, Badger::Filesystem::File and Badger::Filesystem::Directory objects, respectively. The Dir subroutine is provided as an alias for Directory.</p>

<pre>    use Badger::Filesystem 'Path File Dir';
    
    my $path = Path('/any/generic/path');
    my $file = File('/path/to/file');
    my $dir  = Dir('/path/to/dir');
</pre>
<p>These subroutines are provided as a convenient way to call the <b>path()</b>, <b>file()</b> and <b>dir()</b> class methods. The above examples are functionally equivalent to those shown below.</p>

<pre>    use Badger::Filesystem;
    
    my $path = Badger::Filesystem-&gt;path('/any/generic/path');
    my $file = Badger::Filesystem-&gt;file('/path/to/file');
    my $dir  = Badger::Filesystem-&gt;dir('/path/to/dir');
</pre>
<p>The constructor subroutines and the corresponding methods behind them accept a list (or reference to a list) of path components as well as a single path string. This allows you to specify paths in an operating system agnostic manner.</p>

<pre>    # these all do the same thing (assuming you're on a Unix-like system)
    File('/path/to/file');          
    File('path', 'to', 'file');
    File(['path', 'to', 'file']);
    
    # these too
    Badger::Filesystem-&gt;file('/path/to/file');
    Badger::Filesystem-&gt;file('path', 'to', 'file');
    Badger::Filesystem-&gt;file(['path', 'to', 'file']);
</pre>
<p>The above examples assume a Unix-like filesystem using &quot;/&quot; as the path separator. On a windows machine, for example, you would need to specify paths using backslashes to satisfy their brain-dead file system. However, specifying a list of separate path components remains portable.</p>

<pre>    # if you're stuck on windows :-(
    File('\path\to\file');                  # OS specific
    File('path', 'to', 'file');             # OS agnostic
</pre>
<p>If you're using Perl on a windows machine then you should probably consider getting a new machine. Try a nice shiny Mac, or an Ubuntu box. Go on, you know you deserve better.</p>
<p>You can also create a &quot;Badger::Filesystem&quot; object and call object methods against it.</p>

<pre>    use Badger::Filesystem;
    
    my $fs   = Badger::Filesystem-&gt;new;
    my $file = $fs-&gt;file('/path/to/file');
    my $dir  = $fs-&gt;dir('/path/to/dir');
</pre>
<p>Creating an object allows you to define additional configuration parameters for the filesystem. There aren't any interesting parameters worth mentioning in the base class Badger::Filesystem module at the moment, but subclasses (like Badger::Filesystem::Virtual) do use them.</p> <h2>EXPORTABLE SUBROUTINES</h2>
<p>The &quot;Badger::Filesystem&quot; module defines the Path, File and Directory subroutines which can be used to create Badger::Filesystem::Path, Badger::Filesystem::File and Badger::Filesystem::Directory objects, respectively. The Dir subroutine is provided as an alias for Directory.</p>
<p>To use these subroutines you must import them explicitly when you &quot;use Badger::Filesystem&quot;.</p>

<pre>    use Badger::Filesystem 'File Dir';
    my $file = File('/path/to/file');
    my $dir  = Dir('/path/to/dir');
</pre>
<p>You can specify multiple items in a single string as shown in the example above, or as multiple items in more traditional Perl style, as shown below.</p>

<pre>    use Badger::Filesystem qw(File Dir);
</pre>
<p>You can pass multiple arguments to these subroutines if you want to specify your path in a platform-agnostic way.</p>

<pre>    my $file = File('path', 'to, 'file');
    my $dir  = Dir('path', 'to', 'dir');
</pre>
<p>A reference to a list works equally well.</p>

<pre>    my $file = File(['path', 'to, 'file']);
    my $dir  = Dir(\@paths);
</pre>
<p>If you don't provide any arguments then the subroutines return the class name associated with the object. For example, the <b>File()</b> subroutine returns Badger::Filesystem::File. This allows you to use them as virtual classes, (i.e. short-cuts) for the longer class names, if doing things the Object Oriented way is your thing.</p>

<pre>    my $file = File-&gt;new('path/to/file');
    my $dir  = Dir-&gt;new('path/to/dir');
</pre>
<p>The above examples are functionally identical to:</p>

<pre>    my $file = Badger::Filesystem::File-&gt;new('path/to/file');
    my $dir  = Badger::Filesystem::Directory-&gt;new('path/to/dir');
</pre>
<p>A summary of the constructor subroutines follows.</p> <h3>Path(@path)</h3>
<p>Creates a new Badger::Filesystem::Path object. You can specify the path as a single string or list of path components.</p>

<pre>    $path = Path('/path/to/something');
    $path = Path('path', 'to', 'something');
</pre> <h3>File(@path)</h3>
<p>Creates a new Badger::Filesystem::File object. You can specify the path as a single string or list of path components.</p>

<pre>    $file = File('/path/to/file');
    $file = File('path', 'to', 'file');
</pre> <h3>Dir(@path) / Directory(@path)</h3>
<p>Creates a new Badger::Filesystem::Directory object. You can specify the path as a single string or list of path components.</p>

<pre>    $dir = Dir('/path/to/dir');
    $dir = Dir('path', 'to', 'dir');
</pre> <h3><b>Cwd()</b></h3>
<p>This returns a Badger::Filesystem::Directory object for the current working directory.</p>

<pre>    use Badger::Filesystem 'Cwd';
    
    print Cwd;              # /foraging/for/nuts/and/berries
    print Cwd-&gt;parent;      # /foraging/for/nuts/and
</pre> <h3><b>Bin()</b></h3>
<p>This returns a Badger::Filesystem::Directory object for the directory in which the currently executing script is located. It is a simple wrapper around the value defined in $Bin.</p>

<pre>    use Badger::Filesystem 'Bin';
    
    print Bin;              # /path/to/current/script
    print Bin-&gt;parent;      # /path/to/current
</pre> <h3><b>cwd()</b></h3>
<p>This returns a simple text string representing the current working directory. It is a a wrapper around the &quot;getcwd&quot; function in Cwd. It also sanitises the path (via the <b>canonpath()</b> function in File::Spec) to ensure that the path is returned in the local filesystem convention (e.g. &quot;/&quot; is converted to &quot;\&quot; on Win32).</p> <h3>$Bin</h3>
<p>This load the FindBin module and exports the $Bin variable into the caller's namespace.</p>

<pre>    use Badger::Filesystem '$Bin';
    use lib &quot;$Bin/../lib&quot;;
</pre>
<p>This is exactly the same as:</p>

<pre>    use FindBin '$Bin';
    use lib &quot;$Bin/../lib&quot;;
</pre>
<p>One benefit is that you can use it in conjunction with other import options to save on a little typing. For example:</p>

<pre>    use Badger::Filesystem 'Cwd File $Bin';
</pre>
<p>Compared to something like:</p>

<pre>    use Cwd;
    use Path::Class;
    use FindBin '$Bin';
    use lib &quot;$Bin/../lib&quot;;
</pre> <h3><b>getcwd()</b></h3>
<p>This is a direct alias to the &quot;getcwd&quot; function in Cwd.</p> <h3>&quot;:types&quot; Import Option</h3>
<p>Specifying this an an import option will export all of the <b>Path()</b>, File, Dir, Directory and Cwd subroutines to the caller.</p>

<pre>    use Badger::Filesystem ':types';
    
    my $path   = Path('/some/where');
    my $dir    = Dir('/over/there');
    my $file   = File('example.html');
    my $parent = Cwd-&gt;parent;
</pre> <h2>CONSTRUCTOR METHODS</h2> <h3>new(%config)</h3>
<p>This is a constructor method to create a new &quot;Badger::Filesystem&quot; object.</p>

<pre>    my $fs = Badger::Filesystem-&gt;new;
</pre>
<p>In most cases there's no need to create a &quot;Badger::Filesystem&quot; object at all. You can either call class methods, like this:</p>

<pre>    my $file = Badger::Filesystem-&gt;file('/path/to/file');
</pre>
<p>Or use the constructor subroutines like this:</p>

<pre>    use Badger::Filesystem 'File';
    my $file = File('/path/to/file');
</pre>
<p>However, you might want to create a filesystem object to pass to some other method or object to work with. In that case, the &quot;Badger::Filesystem&quot; methods work equally well being called as object or class methods.</p>
<p>You may also want to use a subclass of &quot;Badger::Filesystem&quot; such as Badger::Filesystem::Virtual which requires configuration parameters to be properly initialised.</p> <h3>path(@path)</h3>
<p>Creates a new Badger::Filesystem::Path object. This is typically used for manipulating paths that don't relate to a specific file or directory in a real filesystem.</p>

<pre>    # single path (platform specific)
    my $path = $fs-&gt;path('/path/to/something');
    
    # list or list ref of path components (platform agnostic)
    my $path = $fs-&gt;path('path', 'to', 'something');
    my $path = $fs-&gt;path(['path', 'to', 'something']);
</pre> <h3>file(@path)</h3>
<p>Creates a new Badger::Filesystem::File object to represent a file in a filesystem.</p>

<pre>    # single file path (platform specific)
    my $file = $fs-&gt;file('/path/to/file');
    
    # list or list ref of file path components (platform agnostic)
    my $file = $fs-&gt;file('path', 'to', 'file');
    my $file = $fs-&gt;file(['path', 'to', 'file']);
</pre> <h3>dir(@path) / directory(@path)</h3>
<p>Creates a new Badger::Filesystem::Directory object to represent a file in a filesystem. <b>dir()</b> is an alias for <b>directory()</b> to save on typing.</p>

<pre>    # single directory path (platform specific)
    my $dir = $fs-&gt;dir('/path/to/directory');
    # list or list ref of directory path components (platform agnostic)
    my $dir = $fs-&gt;dir('path', 'to', 'directory');
    my $dir = $fs-&gt;dir(['path', 'to', 'directory']);
</pre>
<p>If you don't specify a directory path explicitly then it will default to the current working directory, as returned by <b>cwd()</b>.</p>

<pre>    my $cwd = $fs-&gt;dir;
</pre> <h2>PATH MANIPULATION METHODS</h2> <h3>merge_paths($path1,$path2)</h3>
<p>Joins two paths into one.</p>

<pre>    $fs-&gt;merge_paths('/path/one', 'path/two');      # /path/one/path/two
</pre>
<p>No attempt will be made to verify that the second argument is an absolute path. In fact, it is considered a feature that this method will do its best to merge two paths even if they look like they shouldn't go together (this is particularly relevant when using virtual filesystems - see Badger::Filesystem::Virtual)</p>

<pre>    $fs-&gt;merge_paths('/path/one', '/path/two');     # /path/one/path/two
</pre>
<p>If either defines a volume then it will be used as the volume for the combined path. If both paths define a volume then it must be the same or an error will be thrown.</p>

<pre>    $fs-&gt;merge_paths('C:\path\one', 'path\two');    # C:\path\one\path\two
    $fs-&gt;merge_paths('\path\one', 'C:\path\two');   # C:\path\one\path\two
    $fs-&gt;merge_paths('C:\path\one', 'C:\path\two'); # C:\path\one\path\two
</pre> <h3>split_path($path)</h3>
<p>Splits a composite path into volume, directory name and file name components. This is a wrapper around the <b>splitpath()</b> function in File::Spec.</p>

<pre>    ($vol, $dir, $file) = $fs-&gt;split_path($path);
</pre> <h3>join_path($volume, $dir, $file)</h3>
<p>Combines a filesystem volume (where applicable), directory name and file name into a single path. This is a wrapper around the <b>catpath()</b> and <b>canonpath()</b> functions in File::Spec.</p>

<pre>    my $path = $fs-&gt;join_path($volume, $directory, $file);
</pre> <h3>split_dir($dir) / split_directory($dir)</h3>
<p>Splits a directory path into individual directory names. This is a wrapper around the <b>splitdir()</b> function in File::Spec.</p>

<pre>    @dirs = $fs-&gt;split_dir($dir);
</pre> <h3>join_dir(@dirs) / join_directory(@dirs)</h3>
<p>Combines multiple directory names into a single path. This is a wrapper around the <b>catdir()</b> function in File::Spec.</p>

<pre>    my $dir = $fs-&gt;join_dir('path', 'to', 'my', 'dir');
</pre>
<p>The final element can also be a file name. TODO: is that portable?</p>

<pre>    my $dir = $fs-&gt;join_dir('path', 'to', 'my', 'file');
</pre> <h3>collapse_dir($dir) / collapse_directory($dir)</h3>
<p>Reduces a directory to its simplest form by resolving and removing any &quot;.&quot; (current directory) and &quot;..&quot; (parent directory) components (or whatever the corresponding tokens are for the current and parent directories of your filesystem).</p>

<pre>    print $fs-&gt;collapse_dir('/foo/bar/../baz');   # /foo/baz
</pre>
<p>The reduction is purely syntactic. No attempt is made to verify that the directories exist, or to intelligently resolve parent directory where symbolic links are involved.</p>
<p>Note that this may not work portably across all operating systems. If you're using a Unix-based filesystem (including Mac OSX) or MS Windows then you should be OK. If you're using an old MacOS machine (pre-OSX), VMS, or something made out of clockwork, then be warned that this method is untested on those platforms.</p>
<p>collapse_dir() is a direct alias of collapse_directory() to save on typing.</p> <h3>slash_directory($path)</h3>
<p>Returns the directory $path with a trailing &quot;/&quot; appended (or whatever the directory separator is for your filesystem) if it doesn't already have one.</p>

<pre>    print $fs-&gt;slash_directory('foo');      # foo/
</pre> <h2>PATH INSPECTION METHODS</h2> <h3>is_absolute($path)</h3>
<p>Returns true if the path specified is absolute. That is, if it starts with a &quot;/&quot;, or whatever the corresponding token for the root directory is for your file system.</p>

<pre>    $fs-&gt;is_absolute('/foo');               # true
    $fs-&gt;is_absolute('foo');                # false
</pre> <h3>is_relative($path)</h3>
<p>Returns true if the path specified is relative. That is, if it does not start with a &quot;/&quot;, or whatever the corresponding token for the root directory is for your file system.</p>

<pre>    $fs-&gt;is_relative('/foo');               # false
    $fs-&gt;is_relative('foo');                # true
</pre> <h2>PATH CONVERSION METHODS</h2> <h3>absolute($path, $base)</h3>
<p>Converts a relative path to an absolute one. The path passed as an argument is assumed to be relative to the current working directory unless you explicitly provide a $base parameter.</p>

<pre>    $fs-&gt;cwd;                               # /foo/bar  (for example)
    $fs-&gt;absolute('baz');                   # /foo/bar/baz
    $fs-&gt;absolute('baz', '/wam/bam');       # /wam/bam/baz
</pre>
<p>Note how potentially confusing that last example is. The base path is the <i>second</i> argument which ends up in front of the <i>first</i> argument. It's an unfortunately consequence of the way the parameters are ordered (the optional parameter must come after the mandatory one) and can't be avoided.</p> <h3>relative($path, $base)</h3>
<p>Converts an absolute path to a relative one. It is assumed to be relative to the current working direct unless you explicitly provide a $base parameter.</p>

<pre>    $fs-&gt;cwd;                               # /foo/bar  (for example)
    $fs-&gt;relative('/foo/bar/wam/bam');      # wam/bam
    $fs-&gt;relative('/baz/wam/bam', '/baz');  # wam/bam
</pre>
<p>Again note that last example where</p> <h3>definitive($path)</h3>
<p>Converts an absolute or relative path to a definitive one. In most cases, a definitive path is identical to an absolute one.</p>

<pre>    $fs-&gt;definitive('/foo/bar');            # /foo/bar
</pre>
<p>However, if you're using a virtual filesystem with a virtual root directory, then a <i>definitive</i> path <i>will</i> include the virtual root directory, whereas a an <i>absolute</i> path will <i>not</i>.</p>

<pre>    my $vfs = Badger::Filesystem::Virtual-&gt;new( root =&gt; '/my/vfs' );
    $vfs-&gt;absolute('/foo/bar');              # /foo/bar
    $vfs-&gt;definitive('/foo/bar');            # /my/vfs/foo/bar
</pre>
<p>The &quot;Badger::Filesystem&quot; module uses definitive paths when performing any operations on the file system (e.g. opening and reading files and directories). You can think of absolute paths as being like conceptual URIs (identifiers) and definitive paths as being like concrete URLs (locators). In practice, they'll both have the same value unless unless you're using a virtual file system.</p>
<p>In the &quot;Badger::Filesystem&quot; base class, the definitive() method is mapped directly to the <b>definitive_write()</b> method. This has no real effect in this module, but provides the relevant hooks that allow the Badger::Filesystem::Virtual subclass to work properly.</p> <h3>definitive_read($path)</h3>
<p>Converts an absolute or relative path to a definitive one for a read operation. See <b>definitive()</b>.</p> <h3>definitive_write($path)</h3>
<p>Converts an absolute or relative path to a definitive one for a write operation. See <b>definitive()</b>.</p> <h2>PATH TEST METHODS</h2> <h3>path_exists($path)</h3>
<p>Returns true if the path exists, false if not.</p> <h3>file_exists($path)</h3>
<p>Returns true if the path exists and is a file, false if not.</p> <h3>dir_exists($path) / directory_exists($path)</h3>
<p>Returns true if the path exists and is a directory, false if not.</p> <h3>stat_path($path)</h3>
<p>Performs a stat() on the filesystem path. It returns a list (in list context) or a reference to a list (in scalar context) containing 17 items. The first 13 are those returned by Perl's inbuilt stat() function. The next 3 items are flags indicating if the file is readable, writeable and/or executable. The final item is a flag indicating if the file is owned by the current user (i.e. owner of the current process.</p>
<p>A summary of the fields is shown below. See &quot;perldoc -f stat&quot; and the <b>stat()</b> method in Badger::Filesystem::Path for further details.</p>

<pre>    Field   Description
    --------------------------------------------------------
      0     device number of filesystem
      1     inode number
      2     file mode  (type and permissions)
      3     number of (hard) links to the file
      4     numeric user ID of file’s owner
      5     numeric group ID of file’s owner
      6     the device identifier (special files only)
      7     total size of file, in bytes
      8     last access time in seconds since the epoch
      9     last modify time in seconds since the epoch
     10     inode change time in seconds since the epoch (*)
     11     preferred block size for file system I/O
     12     actual number of blocks allocated
     13     file is readable by current process
     14     file is writeable by current process
     15     file is executable by current process
     16     file is owned by current process
</pre> <h3>chmod_path($path)</h3>
<p>Changes the file permissions on a path.</p>

<pre>    $fs-&gt;chmod_path('/path/to/file', 0755);
</pre> <h2>FILE MANIPULATION METHODS</h2> <h3>create_file($path)</h3>
<p>Creates an empty file if it doesn't already exist. Returns a true value if the file is created and a false value if it already exists. Errors are thrown as exceptions.</p>

<pre>    $fs-&gt;create_file('/path/to/file');
</pre> <h3>touch_file($path) / touch($path)</h3>
<p>Creates a file if it doesn't exists, or updates the timestamp if it does.</p>

<pre>    $fs-&gt;touch_file('/path/to/file');
</pre> <h3>delete_file($path)</h3>
<p>Deletes a file.</p>

<pre>    $fs-&gt;delete_file('/path/to/file');      # Careful with that axe, Eugene!
</pre> <h3>open_file($path, $mode, $perms)</h3>
<p>Opens a file for reading (by default) or writing/appending (by passing $mode and optionally $perms). Accepts the same parameters as for the <b>IO::File::open()</b> method and returns an IO::File object.</p>

<pre>    my $fh = $fs-&gt;open_file('/path/to/file');
    my $fh = $fs-&gt;open_file('/path/to/file', 'w');      
    my $fh = $fs-&gt;open_file('/path/to/file', 'w', 0644);
</pre> <h3>read_file($path)</h3>
<p>Reads the content of a file, returning it as a list of lines (in list context) or a single text string (in scalar context).</p>

<pre>    my $text  = $fs-&gt;read_file('/path/to/file');
    my @lines = $fs-&gt;read_file('/path/to/file');
</pre> <h3>write_file($path, @content)</h3>
<p>When called with a single $path argument, this method opens the specified file for writing and returns an IO::File object.</p>

<pre>    my $fh = $fs-&gt;write_file('/path/to/file');
    $fh-&gt;print(&quot;Hello World!\n&quot;);
    $fh-&gt;close;
</pre>
<p>If any additional @content argument(s) are passed then they will be written to the file. The file is then closed and a true value returned to indicate success. Errors are thrown as exceptions.</p>

<pre>    $fs-&gt;write_file('/path/to/file', &quot;Hello World\n&quot;, &quot;Regards, Badger\n&quot;);
</pre> <h3>append_file($path, @content)</h3>
<p>This method is similar to <b>write_file()</b>, but opens the file for appending instead of overwriting. When called with a single $path argument, it opens the file for appending and returns an IO::File object.</p>

<pre>    my $fh = $fs-&gt;append_file('/path/to/file');
    $fh-&gt;print(&quot;Hello World!\n&quot;);
    $fh-&gt;close;
</pre>
<p>If any additional @content argument(s) are passed then they will be appended to the file. The file is then closed and a true value returned to indicate success. Errors are thrown as exceptions.</p>

<pre>    $fs-&gt;append_file('/path/to/file', &quot;Hello World\n&quot;, &quot;Regards, Badger\n&quot;);
</pre> <h3>copy_file($from, $to, %params)</h3>
<p>Copies a file from the $from path to the $to path, using File::Copy</p>

<pre>    $fs-&gt;copy_file($from, $to);
</pre>
<p>The $from and $to arguments can be file names, file objects, or file handles.</p>
<p>An optional list or reference to a hash array of named parameters can follow the file names. The &quot;mkdir&quot; option can be set to indicate that the destination direction should be created if it doesn't already exist, along with any intermediate directories.</p>

<pre>    $fs-&gt;copy_file($from, $to, mkdir =&gt; 1);
</pre>
<p>The &quot;dir_mode&quot; parameter can be used to specify the octal file permissions for any directories created.</p>

<pre>    $fs-&gt;copy_file($from, $to, 1, mkdir =&gt; 1, dir_mode =&gt; 0770);
</pre>
<p>The &quot;file_mode&quot; parameter (or &quot;mode&quot; for short) can be used to specify the octal file permissions for the created file.</p>

<pre>    $fs-&gt;copy_file($from, $to, file_mode =&gt; 0644);
</pre> <h3>move_file($from, $to, %params)</h3>
<p>Moves a file from the $from path to the $to path, using File::Copy. The arguments are as per <b>copy_file()</b>.</p> <h2>DIRECTORY MANIPULATION METHODS</h2> <h3>create_dir($path) / create_directory($path) / mkdir($path)</h3>
<p>Creates the directory specified by $path. Errors are thrown as exceptions.</p>

<pre>    $fs-&gt;create_dir('/path/to/directory');
</pre>
<p>Additional arguments can be specified as per the File::Path mkpath() method. NOTE: this is subject to change. Better to use &quot;File::Path&quot; directly for now if you're relying on this.</p> <h3>delete_dir($path) / delete_directory($path) / rmdir($path)</h3>
<p>Deletes the directory specified by $path. Errors are thrown as exceptions.</p>

<pre>    $fs-&gt;delete_dir('/path/to/directory');
</pre> <h3>open_dir($path) / open_directory($path)</h3>
<p>Returns an IO::Dir handle opened for reading a directory or throws an error if the open failed.</p>

<pre>    my $dh = $fs-&gt;open_dir('/path/to/directory');
    while (defined ($path = $dh-&gt;read)) {
        print &quot; - $path\n&quot;;
    }
</pre> <h3>read_dir($dir, $all) / read_directory($dir, $all)</h3>
<p>Returns a list (in list context) or a reference to a list (in scalar context) containing the entries in the directory. These are simple text strings containing the names of the files and/or sub-directories in the directory.</p>

<pre>    my @paths = $fs-&gt;read_dir('/path/to/directory');
</pre>
<p>By default, this excludes the current and parent entries (&quot;.&quot; and &quot;..&quot; or whatever the equivalents are for your filesystem. Pass a true value for the optional second argument to include these items.</p>

<pre>    my @paths = $fs-&gt;read_dir('/path/to/directory', 1);
</pre> <h3>dir_children($dir, $all) / directory_children($dir, $all)</h3>
<p>Returns a list (in list context) or a reference to a list (in scalar context) of objects to represent the contents of a directory. As per <b>read_dir()</b>, the current (&quot;.&quot;) and parent (&quot;..&quot;) directories are excluded unless you set the $all flag to a true value. Files are returned as Badger::Filesystem::File objects, directories as Badger::Filesystem::File objects. Anything else is returned as a generic Badger::Filesystem::Path object.</p> <h3>dir_child($path) / directory_child($path)</h3>
<p>Returns an object to represent a single item in a directory. Files are returned as Badger::Filesystem::File objects, directories as Badger::Filesystem::File objects. Anything else is returned as a generic Badger::Filesystem::Path object.</p> <h2>TEMPORARY DIRECTORY AND FILE METHODS</h2> <h3>temp_dir($dir) / temp_directory($dir)</h3>
<p>This returns a reference to a Badger::Filesystem::Directory object for the temporary directory on your system (as reported by &quot;tmpdir&quot; in File::Spec).</p>

<pre>    my $tmp = $fs-&gt;temp_dir;
</pre>
<p>If any arguments are specified then they are appended as sub-directories to the temporary directory path.</p>

<pre>    my $tmp = $fs-&gt;temp_dir('foo', 'bar');  # e.g. /tmp/foo/bar
</pre> <h3>temp_file($name)</h3>
<p>This returns a reference to a Badger::Filesystem::File object for a named file created in the temporary directory returned by the <b>temp_directory()</b> method.</p>

<pre>    my $file = $fs-&gt;temp_file('foo.tmp');   # e.g. /tmp/foo.tmp
</pre> <h2>VISITOR METHODS</h2> <h3>visitor(\%params)</h3>
<p>This method creates a Badger::Filesystem::Visitor object from the arguments passed as a list or reference to a hash array of named parameters.</p>

<pre>    # list of named parameters.
    $fs-&gt;visitor( files =&gt; 1, dirs =&gt; 0 );
    
    # reference to hash array of named parameters
    $fs-&gt;visitor( files =&gt; 1, dirs =&gt; 0 );
</pre>
<p>If the first argument is already a reference to a Badger::Filesystem::Visitor object or subclass then it will be returned unmodified.</p> <h3>visit(\%params)</h3>
<p>This methods forwards all arguments onto the <b>visit()</b> method of the <b>root()</b> directory.</p> <h3>accept($visitor)</h3>
<p>This lower-level method is called to dispatch a visitor to the correct method for a filesystem object. It forward the visitor onto the <b>accept()</b> method for the <b>root()</b> directory.</p> <h3>collect(\%params)</h3>
<p>This is a short-cut to call the <b>visit()</b> method and then the <b>collect()</b> method on the Badger::Filesystem::Visitor object returned.</p>

<pre>    # short form
    my @items = $fs-&gt;collect( files =&gt; 1, dirs =&gt; 0 );
    # long form
    my @items = $fs-&gt;visit( files =&gt; 1, dirs =&gt; 0 )-&gt;collect;
</pre> <h2>MISCELLANEOUS METHODS</h2> <h3><b>cwd()</b></h3>
<p>Returns the current working directory. This is a text string rather than a Badger::Filesystem::Directory object. Call the <b>Cwd()</b> method if you want a Badger::Filesystem::Directory object instead.</p>

<pre>    my $cwd = $fs-&gt;cwd;
</pre> <h3><b>root()</b></h3>
<p>Returns a Badger::Filesystem::Directory object representing the root directory for the filesystem.</p> <h3>rootdir</h3>
<p>Returns a text string containing the representation of the root directory for your filesystem.</p>

<pre>    print $fs-&gt;rootdir;             # e.g. '/' on Unix-based file systems
</pre> <h3>updir</h3>
<p>Returns a text string containing the representation of the parent directory for your filesystem.</p>

<pre>    print $fs-&gt;updir;               # e.g. '..' on Unix-based file systems
</pre> <h3>curdir</h3>
<p>Returns a text string containing the representation of the current directory for your filesystem.</p>

<pre>    print $fs-&gt;curdir;              # e.g. '.' on Unix-based file systems
</pre> <h3>separator</h3>
<p>Returns a text string containing the representation of the path separator for your filesystem.</p>

<pre>    print $fs-&gt;separator;           # e.g. '/' on Unix-based file systems
</pre> <h3>spec</h3>
<p>Returns a text string containing the class name of &quot;File::Spec&quot; or some other user-definable module that implements the same functionality. This is used internally for splitting and joining file paths.</p> <h2>EXPORTABLE CONSTANTS</h2> <h3>FS</h3>
<p>An alias for &quot;Badger::Filesystem&quot;</p> <h3>VFS</h3>
<p>An alias for Badger::Filesystem::Virtual. This also ensures that the Badger::Filesystem::Virtual module is loaded.</p> <h3>PATH</h3>
<p>An alias for &quot;Badger::Filesystem::Path&quot;</p> <h3>FILE</h3>
<p>An alias for &quot;Badger::Filesystem::File&quot;</p> <h3>DIR / DIRECTORY</h3>
<p>An alias for &quot;Badger::Filesystem::Directory&quot;</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The &quot;Badger::Filesystem&quot; modules are built around a number of Perl modules written by some most excellent people. May the collective gratitude of the Perl community shine forth upon them.</p>
<p>File::Spec by Ken Williams, Kenneth Albanowski, Andy Dougherty, Andreas Koenig, Tim Bunce, Charles Bailey, Ilya Zakharevich, Paul Schinder, Thomas Wegner, Shigio Yamaguchi, Barrie Slaymaker.</p>
<p>File::Path by Tim Bunce and Charles Bailey.</p>
<p>Cwd by Ken Williams and the Perl 5 Porters.</p>
<p>IO::File and IO::Dir by Graham Barr.</p>
<p>It was also inspired by, and draws heavily on the ideas and code in Path::Class by Ken Williams. There's also more than a passing influence from the &quot;Template::Plugin::File&quot; and &quot;Template::Plugin::Directory&quot; modules which were based on code originally by Michael Stevens.</p> <h2>SEE ALSO</h2>
<p>Badger::Filesystem::Path, Badger::Filesystem::Directory, Badger::Filesystem::File, Badger::Filesystem::Visitor Badger::Filesystem::Virtual.</p>
