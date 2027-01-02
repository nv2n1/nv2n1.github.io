---
title: "Badger::Filesystem::Virtual(3)"
name: "badger-filesystem-virtual"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-filesystem-virtual/"
description: "Badger::Filesystem::Virtual – virtual filesystem"
---

<p>Badger::Filesystem::Virtual – virtual filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Filesystem::Virtual;
    my $fs = Badger::Filesystem::Virtual-&gt;new(
        root =&gt; ['/path/to/dir/one', '/path/to/dir/two'],
    );
    my $file = $fs-&gt;file('/example/file');
    my $dir  = $fs-&gt;dir('/example/directory');
    if ($file-&gt;exists) {        # under either root directory
        print $file-&gt;text;      # loaded from correct location
    }
    else {                      # writes under first directory
        $file-&gt;write("hello world!\n");
    }</code></pre><h2>INTRODUCTION</h2>
<p>This module defines a subclass of Badger::Filesystem for creating virtual filesystems that are &quot;mounted&quot; onto one or more underlying source directories in a real file system (if you're familiar with the Template Toolkit then think of the INCLUDE_PATH). If that doesn't mean much to you then the chances are that you don't need to read this documentation. Either way you should read the documentation for Badger::Filesystem first, closely followed by Badger::Filesystem::Path, Badger::Filesystem::File and Badger::Filesystem::Directory.</p>
<p>Done that now? Good, welcome back. Let us begin.</p> <h2>DESCRIPTION</h2>
<p>&quot;Badger::Filesystem::Virtual&quot; module is a specialised subclass of the Badger::Filesystem module. In contrast to Badger::Filesystem module which gives you access to the files and directories in a <i>real</i> filesystem, &quot;Badger::Filesystem::Virtual&quot; allows you to create a <i>virtual</i> filesystem <i>mounted</i> under a <i>real</i> directory, or composed from a number of <i>real</i> directories.</p>

<pre>    use Badger::Filesystem::Virtual;
    # virtual file system with single root
    my $vfs1 = Badger::Filesystem::Virtual-&gt;new(
        root =&gt; '/path/to/virtual/root',
    );
    # virtual file system with multiple roots
    my $vfs2 = Badger::Filesystem::Virtual-&gt;new(
        root =&gt; [
            '/path/to/virtual/root/one',
            '/path/to/virtual/root/two',
        ],
    );
</pre>
<p>The module defines the exportable &quot;VFS&quot; symbol as an alias for &quot;Badger::Filesystem::Virtual&quot; to save on typing:</p>

<pre>    use Badger::Filesystem::Virtual 'VFS';
    my $vfs1 = VFS-&gt;new( root =&gt; '/path/to/virtual/root' );
</pre>
<p>You can also access this via the Badger::Filesystem module.</p>

<pre>    use Badger::Filesystem 'VFS';
</pre>
<p>TODO: and eventually the Badger module...</p> <h3>Single Root Virtual Filesystem</h3>
<p>A filesystem object with a single virtual root directory works in a similar way to the &quot;chroot&quot; command.</p>

<pre>    use Badger::Filesystem::Virtual 'VFS';
    my $vfs1 = VFS-&gt;new( root =&gt; '/my/web/site' );
</pre>
<p>Any absolute paths specified for this file system are then assumed to be relative to the virtual root. For example, we can create an object to represent a file in our virtual file system.</p>

<pre>    my $home = $vfs1-&gt;file('index.html');
</pre>
<p>This file as a relative path of &quot;index.html&quot;.</p>

<pre>    print $home-&gt;relative;                     # index.html
</pre>
<p>The absolute path is &quot;/index.html&quot;.</p>

<pre>    print $home-&gt;absolute;                     # /index.html
</pre>
<p>However, the real, physical path to the file is relative to the virtual root directory. The <b>definitive()</b> method returns this path.</p>

<pre>    print $home-&gt;definitive;                   # /my/web/site/index.html
</pre>
<p>You can open, read, write and generally perform any kind of operation on a file or directory in a virtual file system the same way as you would for a real file system (i.e. one without a virtual &quot;root&quot; directory defined). Behind the scenes, the filesystem object handles the mapping of paths in the virtual file system to their physical counterparts via the definitive method.</p>

<pre>    my $text = $home-&gt;read;                     # read file
    $home-&gt;write($text);                        # write file
    $home-&gt;append($more_text);                  # append file
    # ...etc...
</pre> <h3>Multiple Root Virtual File System</h3>
<p>Things get a little more interesting when you have a virtual filesystem with multiple root directories.</p>

<pre>    use Badger::Filesystem::Virtual 'VFS';
    my $vfs2 = VFS-&gt;new( root =&gt; [
        '/my/root/dir/one',
        '/my/root/dir/two'
    ] );
</pre>
<p>The handling of relative and absolute paths is exactly the same as for a single root virtual file system.</p>

<pre>    my $home = $vfs2-&gt;file('index.html');
    print $home-&gt;relative;                     # index.html
    print $home-&gt;absolute;                     # /index.html
</pre>
<p>You can call any of the regular methods on Badger::Filesystem::File and Badger::Filesystem::Directory objects as you would for a normal file system, and leave it up to the &quot;Badger::Filesystem::Virtual&quot; module to Do The Right Thing to handle the mapping.</p>

<pre>    print $home-&gt;text;          # locates file under either root dir
    print $home-&gt;size;
</pre>
<p>If you look at the contents of a directory, you'll see the combined contents of that directory under any and all virtual roots that contain it.</p>

<pre>    my $dir = $vfs2-&gt;dir('foo');
    print join &quot;\n&quot;, $dir-&gt;children;
</pre>
<p>The <b>children()</b> method in this example will returns all the files and sub-directories in both &quot;/my/root/dir/one/foo&quot; and &quot;/my/root/dir/two&quot;.</p>
<p>The <b>definitive_read()</b> and <b>definitive_write()</b> methods are used to map virtual paths onto their real counterparts whenever you read, write, or perform any other operation on an underlying file or directory. For read operations, the <b>definitive_read()</b> method will look for the file or directory under each of the virtual root directories until it is located or presumed not found. The <b>definitive_write()</b> method always maps paths to the first root directory (NOTE: we'll be providing some options to customise this at some point in the future - be aware for now that the <b>append()</b> method may not work correctly if you're trying to append to a file that isn't under the first root directory).</p> <h3>Dynamic Root Directories</h3>
<p>TODO: we now support code refs and objects as root directories which are evaluated dynamically to generate a list of root directories. An object should have a path(), paths() or roots() method which returns a single path or refererence to a list of path. Any of those can be further dynamic components which will be evaluated recursively until all have been resolved or the &quot;max_roots&quot; limit has been reached.</p> <h2>METHODS</h2>
<p>Badger::Filesystem::Virtual inherits all the methods of Badger::Filesystem. The following methods are added or amended.</p> <h3>init(\%config)</h3>
<p>This custom initialisation method allows one or more &quot;root&quot; (or &quot;rootdir&quot;) directories to be specified as the base of the virtual filesystem.</p> <h3><b>roots()</b></h3>
<p>This method returns a list (in list context) or reference to a list (in scalar context) of the root directories for the virtual filesystem. Any dynamic components in the roots will be evaluated and expanded. This include subroutine references and objects implementing a path(), paths() or roots() method. Dynamic components can return a single items or reference to a list of items, any of which can be a static directory or dynamic component.</p> <h3>definitive($path)</h3>
<p>This is aliased to the <b>definitive_write()</b> method.</p> <h3>definitive_write($path)</h3>
<p>Maps a virtual file path to a definitive one for write operations. The path will be mapped to the first virtual root directory.</p> <h3>definitive_read($path)</h3>
<p>Maps a virtual file path to a definitive one for read operations. The path will be mapped to the first virtual root directory in which the item exists. If it does not exists in any of the virtual root directories then an undefined value is returned.</p> <h3>definitive_paths($path)</h3>
<p>Returns a list (in list context) or reference to a list (in scalar context) of all the definitive paths that the file path could be mapped to. This is generating by adding the $path argument onto each of the root directories.</p> <h3>read_directory($path)</h3>
<p>Custom method to read a directory in a virtual filesystem. This returns a composite index of all entries in a particular directory across all roots of the virtual filesystem.</p> <h2>OPTIONS</h2> <h3>root</h3>
<p>The root directory or directories of the virtual filesystem.</p> <h3>max_roots</h3>
<p>A limit to the maximum number of root directories allowed. This is used to prevent potential runaways when evaluating dynamic root components. See &quot;Dynamic Root Directories&quot; for further information.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Filesystem</p>
