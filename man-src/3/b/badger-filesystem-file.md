---
title: "Badger::Filesystem::File(3)"
name: "badger-filesystem-file"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-filesystem-file/"
description: "Badger::Filesystem::File – file object"
---

<p>Badger::Filesystem::File – file object</p> <h2>SYNOPSIS</h2>
<pre><code>    # using Badger::Filesytem constructor subroutine
    use Badger::Filesystem 'File';
    
    # use native OS-specific paths:
    $file = File('/path/to/file');
    
    # or generic OS-independent paths
    $file = File('path', 'to', 'file');
    # manual object construction
    use Badger::Filesystem::File;
    
    # positional arguments
    $file = Badger::Filesystem::File-&gt;new('/path/to/file');
    $file = Badger::Filesystem::File-&gt;new(['path', 'to', 'file']);
    
    # named parameters
    $file = Badger::Filesystem::File-&gt;new(
        path =&gt; '/path/to/file'             # native
    );
    $file = Badger::Filesystem::File-&gt;new(
        path =&gt; ['path', 'to', 'file']      # portable
    );
    
    # path inspection methods
    $file-&gt;path;                    # full path
    $file-&gt;name;                    # file name
    $file-&gt;directory;               # parent directory
    $file-&gt;dir;                     # alias to directory()
    $file-&gt;base;                    # same thing as directory()
    $file-&gt;volume;                  # path volume (e.g. C:)
    $file-&gt;is_absolute;             # path is absolute
    $file-&gt;is_relative;             # path is relative
    $file-&gt;exists;                  # returns true/false
    $file-&gt;must_exist;              # throws error if not
    @stats = $file-&gt;stat;           # returns list
    $stats = $file-&gt;stat;           # returns list ref
    # path translation methods
    $file-&gt;relative;                # relative to cwd
    $file-&gt;relative($base);         # relative to $base
    $file-&gt;absolute;                # relative to filesystem root
    $file-&gt;definitive;              # physical file location
    $file-&gt;collapse;                # resolve '.' and '..' in $file path
    
    # path comparison methods
    $file-&gt;above($another_path);    # $file is ancestor of $another_path
    $file-&gt;below($another_path);    # $file is descendant of $another_path
    
    # file manipulation methods
    $file-&gt;create;                  # create file
    $file-&gt;touch;                   # create file or update timestamp
    $file-&gt;delete;                  # delete file
    $fh = $file-&gt;open($mode);       # open file (for read by default)
    $fh = $file-&gt;write;             # open for write
    $fh = $file-&gt;append;            # open for append;
    
    # all-in-one read/write methods
    @data = $file-&gt;read;            # return list of lines
    $data = $file-&gt;read;            # slurp whole content
    $text = $file-&gt;text;            # same as read();
    $file-&gt;write(@content);         # write @content to file
    $file-&gt;append(@content);        # append @content to file</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Badger::Filesystem::File&quot; module is a subclass of Badger::Filesystem::Path for representing files in a file system.</p>
<p>You can create a file object &quot;File&quot; constructor function in Badger::Filesystem.</p>

<pre>    use Badger::Filesystem 'File';
</pre>
<p>File paths can be specified as a single string using your native filesystem format or as a list or reference to a list of items in the path for platform-independent paths.</p>

<pre>    my $file = File('/path/to/file');
</pre>
<p>If you're concerned about portability to other operating systems and/or file systems, then you can specify the file path as a list or reference to a list of component names.</p>

<pre>    my $file = File('path', 'to', 'file');
    my $file = File(['path', 'to', 'file']);
</pre>
<p>You can specify a reference to a hash array of additional configuration items as the final argument. At present, there is are two configuration options. The first, &quot;encoding&quot;, can be use to specify the encoding of the file. This is applied through Perl's IO layer encodings. See &quot;perldoc binmode&quot; for further information.</p>

<pre>    my $file = File('path' , 'to', 'file', { encoding =&gt; 'utf8' });
</pre>
<p>The other option is &quot;codec&quot;. This allows you to define the name of a Badger::Codec which will be used to serialise data to and from the file via the <b>data()</b> method.</p>

<pre>    my $file = File('path' , 'to', 'file', { codec =&gt; 'storable' });
    
    # save some data, automatically serialised via Storable (freeze)
    $file-&gt;data({
        message =&gt; 'Hello World',
        numbers =&gt; [1.618, 2.718, 3.142],
    });
    
    # later... load data again and automatically de-serialise (thaw)
    $data = $file-&gt;data;
    print $data-&gt;{ message }, &quot;\n&quot;;             # Hello World
    print join(', ', @{ $data-&gt;{ numbers } });  # 1.618, 2.718, 3.142
</pre> <h2>METHODS</h2>
<p>In addition to the methods inherited from Badger::Filesystem::Path, the following methods are defined or re-defined.</p> <h3>init(\%config)</h3>
<p>Customised initialisation method specific to files.</p> <h3><b>volume()</b> / <b>vol()</b></h3>
<p>Returns any volume defined as part of the path. This is most commonly used on MS Windows platforms to indicate drive letters, e.g. &quot;C:&quot;.</p> <h3><b>directory()</b> / <b>dir()</b> / <b>base()</b></h3>
<p>Returns the directory portion of the file path. This can also be used with an argument to locate another directory relative to this file.</p>

<pre>    my $file = File('/path/to/file');
    print $file-&gt;dir;                   # /path/to
    print $file-&gt;dir('subdir');         # /path/to/subdir
</pre> <h3><b>name()</b></h3>
<p>Returns the file name portion of the path.</p> <h3><b>file()</b></h3>
<p>When called without arguments, this method simply returns the file object itself. It can also be called with an argument to locate another file relative to the directory in which the current file is located.</p>

<pre>    my $file = File('/path/to/file1');
    print $file-&gt;file;                   # /path/to/file1
    print $file-&gt;file('file2');          # /path/to/file2
</pre> <h3>exists</h3>
<p>Returns true if the file exists in the filesystem. Returns false if the file does not exists or if it is not a file (e.g. a directory).</p> <h3><b>is_file()</b></h3>
<p>This method returns true for all &quot;Badger::Filesystem::File&quot; instances.</p> <h3><b>create()</b></h3>
<p>This method can be used to create the file if it doesn't already exist.</p> <h3><b>touch()</b></h3>
<p>This method can be used to create the file if it doesn't already exist or update the timestamp if it does.</p> <h3>open($mode,$perms)</h3>
<p>This method opens the file and returns an IO::File handle to it. The default is to open the file for read-only access. The optional arguments can be used to specify a different mode and default permissions for the file (these arguments are forwarded to IO::File).</p>

<pre>    my $fh = $file-&gt;open;       # read
    my $fh = $file-&gt;open('w');  # write
</pre> <h3><b>read()</b></h3>
<p>This method read the content of the file. It is returned as a single string in scalar context and a list of each line in list context.</p>

<pre>    my $text  = $file-&gt;read;
    my @lines = $file-&gt;read;
</pre> <h3>write(@content)</h3>
<p>When called without arguments this method opens the file for writing and returns an IO::File handle.</p>

<pre>    my $fh = $file-&gt;write;
    $fh-&gt;print(&quot;Hello World!\n&quot;);
    $fh-&gt;close;
</pre>
<p>When called with arguments, the method opens the file, writes the argument to it, and then closes the file again.</p>

<pre>    $file-&gt;write(&quot;Hello World!\n&quot;);
</pre> <h3>copy($to, %params) / copy_to($to, %params)</h3>
<p>This method copies the file to the new location specified by the first argument. It delegates to the <b>copy_file()</b> method in Badger::Filesystem.</p>

<pre>    $file-&gt;copy('/some/where/else');
</pre>
<p>The destination can be specified as a file name, file object or file handle. An optional list of reference to a hash array of named parameters can follow.</p>

<pre>    $file-&gt;copy(
        '/some/where/else' =&gt; {
            mkdir     =&gt; 1,         # create intermediate directories
            dir_mode  =&gt; 0775,      # permissions for created directories
            file_mode =&gt; 0664,      # permissions for created file
        }
    );
</pre> <h3>copy_from($from, %params)</h3>
<p>Like <b>copy_to()</b> but working in reverse.</p>

<pre>    $target_file-&gt;copy_from( $source_file );
</pre> <h3>move($to, %params) / move_to($to, %params)</h3>
<p>This method moves the file to the new location specified by the first argument. It delegates to the <b>copy_file()</b> method in Badger::Filesystem.</p>

<pre>    $file-&gt;move('/some/where/else');
</pre>
<p>Arguments are as per <b>copy()</b>.</p> <h3>move_from($from, %params)</h3>
<p>Like <b>move_to()</b> but working in reverse.</p>

<pre>    $target_file-&gt;move_from( $source_file );
</pre> <h3>print(@content)</h3>
<p>This method concatenates all arguments into a single string which it then forwards to the <b>write()</b> method. This effectively forces the <b>write()</b> method to always write something to the file, even if it's an empty string.</p>

<pre>    $file-&gt;print(&quot;hello&quot;);      
    $file-&gt;print(@stuff);       # works OK if @stuff is empty
</pre> <h3>append(@content)</h3>
<p>This method is similar to <b>write()</b>, but opens the file for appending (when called with no arguments), or appends any arguments to the end of the file.</p>

<pre>    # manual open, append, close
    my $fh = $file-&gt;append;
    $fh-&gt;print(&quot;Hello World!\n&quot;);
    $fh-&gt;close;
    
    # all-in-one
    $file-&gt;append(&quot;Hello World\n&quot;);
</pre> <h3><b>delete()</b></h3>
<p>This method deletes the file permanently. Use it wisely.</p> <h3><b>text()</b></h3>
<p>This method is a wrapper around the <b>read()</b> method which forces scalar context. The content of the file is always returned as a single string. NOTE: future versions will probably return this as a text object.</p> <h3>accept($visitor)</h3>
<p>This method is called to dispatch a visitor to the correct method for a filesystem object. In the Badger::Filesystem::File class, it calls the visitor <b>visit_file()</b> method, passing the $self object reference as an argument.</p> <h3>encoding($enc)</h3>
<p>This method can be used to get or set the encoding for the file.</p>

<pre>    $file-&gt;encoding(':utf8');
</pre>
<p>The encoding will affect all operations that read data from, or write data to the file.</p>
<p>TODO: note that you can call <b>encoding()</b> on a directory or filesystem to make that the default for all files contained therein</p> <h3><b>utf()</b></h3>
<p>A method of convenience to set the file's encoding to UTF-8.</p>

<pre>    $file-&gt;utf8;
</pre>
<p>It has the same affect as calling the <b>encoding()</b> method with an argument of &quot;:utf8&quot;. See &quot;perldoc -f binmode&quot; for further information.</p>

<pre>    # same
    $file-&gt;encoding(':utf8');
</pre>
<p>The method returns the file object itself, so can be used in a chain.</p>

<pre>    $file-&gt;utf8-&gt;must_exist.
</pre> <h3><b>bytes()</b></h3>
<p>Like utf8(), this is a method of convenience to set the file encoding to &quot;:bytes&quot;.</p> <h3><b>crlf()</b></h3>
<p>Like utf8(), this is a method of convenience to set the file encoding to &quot;:crlf&quot;.</p> <h3><b>raw()</b></h3>
<p>Like utf8(), this is a method of convenience to set the file encoding to &quot;:raw&quot;.</p> <h3><b>codec()</b></h3>
<p>This method can be used to get or set the codec used to serialise data to and from the file via the <b>data()</b> method. The codec should be specified by name, using any of the names that Badger::Codecs recognises or can load.</p>

<pre>    $file-&gt;codec('storable');
    
    # first save the data to file
    $file-&gt;data($some_data_to_save);
    
    # later... load the data back out
    my $data = $file-&gt;data;
</pre>
<p>You can use chained codec specifications if you want to pass the data through more than one codec.</p>

<pre>    $file-&gt;code('storable+base64');
</pre>
<p>See Badger::Codecs for further information on codecs.</p>
<p>TODO: note that you can call <b>codec()</b> on a directory or filesystem to make that the default for all files contained therein</p> <h3>data(@data)</h3>
<p>This method is used to read or write serialised data to and from the file. When called with arguments, the method serialises the data through any <b>codec()</b> defined and writes it to the file. A single argument should be a reference to an array or hash array.</p>

<pre>    $file-&gt;data({               # either: HASH reference
        e   =&gt; 2.718,
        pi  =&gt; 3.142,
        phi =&gt; 1.618,
    });
    
    $file-&gt;data([               # or: ARRAY reference
        2.718,
        3.142,
        1.618
    ]);
</pre>
<p>If multiple arguments are specified then they are implicitly converted to a list reference.</p>

<pre>    $file-&gt;data(                # same as ARRAY reference above
        2.718,
        3.142,
        1.618
    );
</pre>
<p>When called without any arguments the method will read the data from the file and de-serialise it using any <b>codec()</b> that is defined.</p>

<pre>    my $data = $file-&gt;data;     # HASH or ARRAY reference
</pre>
<p>If no <b>codec()</b> is defined then the method behaves the same as a direct call to either <b>read()</b> (called without arguments) or <b>write()</b> (called with arguments).</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The &quot;Badger::Filesystem&quot; modules are built around a number of existing Perl modules, including File::Spec, File::Path, Cwd, IO::File, IO::Dir and draw heavily on ideas in Path::Class.</p>
<p>Please see the ACKNOWLEDGEMENTS in Badger::Filesystem for further information.</p> <h2>SEE ALSO</h2>
<p>Badger::Filesystem, Badger::Filesystem::Path, Badger::Filesystem::Directory, Badger::Filesystem::Visitor.</p>
