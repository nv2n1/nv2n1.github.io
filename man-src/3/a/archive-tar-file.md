---
title: "Archive::Tar::File(3)"
name: "archive-tar-file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-tar-file/"
description: "Archive::Tar::File – a subclass for in-memory extracted file from Archive::Tar"
---

<p>Archive::Tar::File – a subclass for in-memory extracted file from Archive::Tar</p> <h2>SYNOPSIS</h2>
<pre><code>    my @items = $tar-&gt;get_files;
    print $_-&gt;name, ' ', $_-&gt;size, "\n" for @items;
    print $object-&gt;get_content;
    $object-&gt;replace_content('new content');
    $object-&gt;rename( 'new/full/path/to/file.c' );</code></pre><h2>DESCRIPTION</h2>
<p>Archive::Tar::File provides a neat little object layer for in-memory extracted files. It's mostly used internally in Archive::Tar to tidy up the code, but there's no reason users shouldn't use this API as well.</p> <h3>Accessors</h3>
<p>A lot of the methods in this package are accessors to the various fields in the tar header:</p>
<dl> 
<dt>name</dt> 
<dd>The file's name</dd> 
<dt>mode</dt> 
<dd>The file's mode</dd> 
<dt>uid</dt> 
<dd>The user id owning the file</dd> 
<dt>gid</dt> 
<dd>The group id owning the file</dd> 
<dt>size</dt> 
<dd>File size in bytes</dd> 
<dt>mtime</dt> 
<dd>Modification time. Adjusted to mac-time on MacOS if required</dd> 
<dt>chksum</dt> 
<dd>Checksum field for the tar header</dd> 
<dt>type</dt> 
<dd>File type -- numeric, but comparable to exported constants -- see Archive::Tar's documentation</dd> 
<dt>linkname</dt> 
<dd>If the file is a symlink, the file it's pointing to</dd> 
<dt>magic</dt> 
<dd>Tar magic string -- not useful for most users</dd> 
<dt>version</dt> 
<dd>Tar version string -- not useful for most users</dd> 
<dt>uname</dt> 
<dd>The user name that owns the file</dd> 
<dt>gname</dt> 
<dd>The group name that owns the file</dd> 
<dt>devmajor</dt> 
<dd>Device major number in case of a special file</dd> 
<dt>devminor</dt> 
<dd>Device minor number in case of a special file</dd> 
<dt>prefix</dt> 
<dd>Any directory to prefix to the extraction path, if any</dd> 
<dt>raw</dt> 
<dd>Raw tar header -- not useful for most users</dd>
</dl> <h2>Methods</h2> <h3>Archive::Tar::File-&gt;new( file =&gt; $path )</h3>
<p>Returns a new Archive::Tar::File object from an existing file.</p>
<p>Returns undef on failure.</p> <h3>Archive::Tar::File-&gt;new( data =&gt; $path, $data, $opt )</h3>
<p>Returns a new Archive::Tar::File object from data.</p>
<p>$path defines the file name (which need not exist), $data the file contents, and $opt is a reference to a hash of attributes which may be used to override the default attributes (fields in the tar header), which are described above in the Accessors section.</p>
<p>Returns undef on failure.</p> <h3>Archive::Tar::File-&gt;new( chunk =&gt; $chunk )</h3>
<p>Returns a new Archive::Tar::File object from a raw 512-byte tar archive chunk.</p>
<p>Returns undef on failure.</p> <h3>$bool = $file-&gt;extract( [ $alternative_name ] )</h3>
<p>Extract this object, optionally to an alternative name.</p>
<p>See &quot;Archive::Tar-&gt;extract_file&quot; for details.</p>
<p>Returns true on success and false on failure.</p> <h3>$path = $file-&gt;full_path</h3>
<p>Returns the full path from the tar header; this is basically a concatenation of the &quot;prefix&quot; and &quot;name&quot; fields.</p> <h3>$bool = $file-&gt;validate</h3>
<p>Done by Archive::Tar internally when reading the tar file: validate the header against the checksum to ensure integer tar file.</p>
<p>Returns true on success, false on failure</p> <h3>$bool = $file-&gt;has_content</h3>
<p>Returns a boolean to indicate whether the current object has content. Some special files like directories and so on never will have any content. This method is mainly to make sure you don't get warnings for using uninitialized values when looking at an object's content.</p> <h3>$content = $file-&gt;get_content</h3>
<p>Returns the current content for the in-memory file</p> <h3>$cref = $file-&gt;get_content_by_ref</h3>
<p>Returns the current content for the in-memory file as a scalar reference. Normal users won't need this, but it will save memory if you are dealing with very large data files in your tar archive, since it will pass the contents by reference, rather than make a copy of it first.</p> <h3>$bool = $file-&gt;replace_content( $content )</h3>
<p>Replace the current content of the file with the new content. This only affects the in-memory archive, not the on-disk version until you write it.</p>
<p>Returns true on success, false on failure.</p> <h3>$bool = $file-&gt;rename( $new_name )</h3>
<p>Rename the current file to $new_name.</p>
<p>Note that you must specify a Unix path for $new_name, since per tar standard, all files in the archive must be Unix paths.</p>
<p>Returns true on success and false on failure.</p> <h3>$bool = $file-&gt;chmod( $mode )</h3>
<p>Change mode of $file to $mode. The mode can be a string or a number which is interpreted as octal whether or not a leading 0 is given.</p>
<p>Returns true on success and false on failure.</p> <h3>$bool = $file-&gt;chown( $user [, $group])</h3>
<p>Change owner of $file to $user. If a $group is given that is changed as well. You can also pass a single parameter with a colon separating the use and group as in 'root:wheel'.</p>
<p>Returns true on success and false on failure.</p> <h2>Convenience methods</h2>
<p>To quickly check the type of a &quot;Archive::Tar::File&quot; object, you can use the following methods:</p>
<dl> 
<dt>$file-&gt;is_file</dt> 
<dd>Returns true if the file is of type &quot;file&quot;</dd> 
<dt>$file-&gt;is_dir</dt> 
<dd>Returns true if the file is of type &quot;dir&quot;</dd> 
<dt>$file-&gt;is_hardlink</dt> 
<dd>Returns true if the file is of type &quot;hardlink&quot;</dd> 
<dt>$file-&gt;is_symlink</dt> 
<dd>Returns true if the file is of type &quot;symlink&quot;</dd> 
<dt>$file-&gt;is_chardev</dt> 
<dd>Returns true if the file is of type &quot;chardev&quot;</dd> 
<dt>$file-&gt;is_blockdev</dt> 
<dd>Returns true if the file is of type &quot;blockdev&quot;</dd> 
<dt>$file-&gt;is_fifo</dt> 
<dd>Returns true if the file is of type &quot;fifo&quot;</dd> 
<dt>$file-&gt;is_socket</dt> 
<dd>Returns true if the file is of type &quot;socket&quot;</dd> 
<dt>$file-&gt;is_longlink</dt> 
<dd>Returns true if the file is of type &quot;LongLink&quot;. Should not happen after a successful &quot;read&quot;.</dd> 
<dt>$file-&gt;is_label</dt> 
<dd>Returns true if the file is of type &quot;Label&quot;. Should not happen after a successful &quot;read&quot;.</dd> 
<dt>$file-&gt;is_unknown</dt> 
<dd>Returns true if the file type is &quot;unknown&quot;</dd>
</dl>
