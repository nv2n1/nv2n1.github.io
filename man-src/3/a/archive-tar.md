---
title: "Archive::Tar(3)"
name: "archive-tar"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-tar/"
description: "Archive::Tar – module for manipulations of tar archives"
---

<p>Archive::Tar – module for manipulations of tar archives</p> <h2>SYNOPSIS</h2>
<pre><code>    use Archive::Tar;
    my $tar = Archive::Tar-&gt;new;
    $tar-&gt;read('origin.tgz');
    $tar-&gt;extract();
    $tar-&gt;add_files('file/foo.pl', 'docs/README');
    $tar-&gt;add_data('file/baz.txt', 'This is the contents now');
    $tar-&gt;rename('oldname', 'new/file/name');
    $tar-&gt;chown('/', 'root');
    $tar-&gt;chown('/', 'root:root');
    $tar-&gt;chmod('/tmp', '1777');
    $tar-&gt;write('files.tar');                   # plain tar
    $tar-&gt;write('files.tgz', COMPRESS_GZIP);    # gzip compressed
    $tar-&gt;write('files.tbz', COMPRESS_BZIP);    # bzip2 compressed
    $tar-&gt;write('files.txz', COMPRESS_XZ);      # xz compressed</code></pre><h2>DESCRIPTION</h2>
<p>Archive::Tar provides an object oriented mechanism for handling tar files. It provides class methods for quick and easy files handling while also allowing for the creation of tar file objects for custom manipulation. If you have the IO::Zlib module installed, Archive::Tar will also support compressed or gzipped tar files.</p>
<p>An object of class Archive::Tar represents a .tar(.gz) archive full of files and things.</p> <h2>Object Methods</h2> <h3>Archive::Tar-&gt;new( [$file, $compressed] )</h3>
<p>Returns a new Tar object. If given any arguments, new() calls the read() method automatically, passing on the arguments provided to the read() method.</p>
<p>If new() is invoked with arguments and the read() method fails for any reason, new() returns undef.</p> <h3>$tar-&gt;read ( $filename|$handle, [$compressed, {opt =&gt; 'val'}] )</h3>
<p>Read the given tar file into memory. The first argument can either be the name of a file or a reference to an already open filehandle (or an IO::Zlib object if it's compressed)</p>
<p>The &quot;read&quot; will <i>replace</i> any previous content in $tar!</p>
<p>The second argument may be considered optional, but remains for backwards compatibility. Archive::Tar now looks at the file magic to determine what class should be used to open the file and will transparently Do The Right Thing.</p>
<p>Archive::Tar will warn if you try to pass a bzip2 / xz compressed file and the IO::Uncompress::Bunzip2 / IO::Uncompress::UnXz are not available and simply return.</p>
<p>Note that you can currently <b>not</b> pass a &quot;gzip&quot; compressed filehandle, which is not opened with &quot;IO::Zlib&quot;, a &quot;bzip2&quot; compressed filehandle, which is not opened with &quot;IO::Uncompress::Bunzip2&quot;, a &quot;xz&quot; compressed filehandle, which is not opened with &quot;IO::Uncompress::UnXz&quot;, nor a string containing the full archive information (either compressed or uncompressed). These are worth while features, but not currently implemented. See the &quot;TODO&quot; section.</p>
<p>The third argument can be a hash reference with options. Note that all options are case-sensitive.</p>
<dl> 
<dt>limit</dt> 
<dd>Do not read more than &quot;limit&quot; files. This is useful if you have very big archives, and are only interested in the first few files.</dd> 
<dt>filter</dt> 
<dd>Can be set to a regular expression. Only files with names that match the expression will be read.</dd> 
<dt>md5</dt> 
<dd>Set to 1 and the md5sum of files will be returned (instead of file data) <br/> my $iter = Archive::Tar-&gt;iter( $file, 1, {md5 =&gt; 1} ); <br/> while( my $f = $iter-&gt;() ) { <br/> print $f-&gt;data . &quot;\t&quot; . $f-&gt;full_path . $/; <br/> }</dd> 
<dt>extract</dt> 
<dd>If set to true, immediately extract entries when reading them. This gives you the same memory break as the &quot;extract_archive&quot; function. Note however that entries will not be read into memory, but written straight to disk. This means no &quot;Archive::Tar::File&quot; objects are created for you to inspect.</dd>
</dl>
<p>All files are stored internally as &quot;Archive::Tar::File&quot; objects. Please consult the Archive::Tar::File documentation for details.</p>
<p>Returns the number of files read in scalar context, and a list of &quot;Archive::Tar::File&quot; objects in list context.</p> <h3>$tar-&gt;contains_file( $filename )</h3>
<p>Check if the archive contains a certain file. It will return true if the file is in the archive, false otherwise.</p>
<p>Note however, that this function does an exact match using &quot;eq&quot; on the full path. So it cannot compensate for case-insensitive file- systems or compare 2 paths to see if they would point to the same underlying file.</p> <h3>$tar-&gt;extract( [@filenames] )</h3>
<p>Write files whose names are equivalent to any of the names in @filenames to disk, creating subdirectories as necessary. This might not work too well under VMS. Under MacPerl, the file's modification time will be converted to the MacOS zero of time, and appropriate conversions will be done to the path. However, the length of each element of the path is not inspected to see whether it's longer than MacOS currently allows (32 characters).</p>
<p>If &quot;extract&quot; is called without a list of file names, the entire contents of the archive are extracted.</p>
<p>Returns a list of filenames extracted.</p> <h3>$tar-&gt;extract_file( $file, [$extract_path] )</h3>
<p>Write an entry, whose name is equivalent to the file name provided to disk. Optionally takes a second parameter, which is the full native path (including filename) the entry will be written to.</p>
<p>For example:</p>

<pre>    $tar-&gt;extract_file( 'name/in/archive', 'name/i/want/to/give/it' );
    $tar-&gt;extract_file( $at_file_object,   'name/i/want/to/give/it' );
</pre>
<p>Returns true on success, false on failure.</p> <h3>$tar-&gt;list_files( [\@properties] )</h3>
<p>Returns a list of the names of all the files in the archive.</p>
<p>If list_files() is passed an array reference as its first argument it returns a list of hash references containing the requested properties of each file. The following list of properties is supported: name, size, mtime (last modified date), mode, uid, gid, linkname, uname, gname, devmajor, devminor, prefix.</p>
<p>Passing an array reference containing only one element, 'name', is special cased to return a list of names rather than a list of hash references, making it equivalent to calling &quot;list_files&quot; without arguments.</p> <h3>$tar-&gt;get_files( [@filenames] )</h3>
<p>Returns the &quot;Archive::Tar::File&quot; objects matching the filenames provided. If no filename list was passed, all &quot;Archive::Tar::File&quot; objects in the current Tar object are returned.</p>
<p>Please refer to the &quot;Archive::Tar::File&quot; documentation on how to handle these objects.</p> <h3>$tar-&gt;get_content( $file )</h3>
<p>Return the content of the named file.</p> <h3>$tar-&gt;replace_content( $file, $content )</h3>
<p>Make the string $content be the content for the file named $file.</p> <h3>$tar-&gt;rename( $file, $new_name )</h3>
<p>Rename the file of the in-memory archive to $new_name.</p>
<p>Note that you must specify a Unix path for $new_name, since per tar standard, all files in the archive must be Unix paths.</p>
<p>Returns true on success and false on failure.</p> <h3>$tar-&gt;chmod( $file, $mode )</h3>
<p>Change mode of $file to $mode.</p>
<p>Returns true on success and false on failure.</p> <h3>$tar-&gt;chown( $file, $uname [, $gname] )</h3>
<p>Change owner $file to $uname and $gname.</p>
<p>Returns true on success and false on failure.</p> <h3>$tar-&gt;remove (@filenamelist)</h3>
<p>Removes any entries with names matching any of the given filenames from the in-memory archive. Returns a list of &quot;Archive::Tar::File&quot; objects that remain.</p> <h3>$tar-&gt;clear</h3>
<p>&quot;clear&quot; clears the current in-memory archive. This effectively gives you a 'blank' object, ready to be filled again. Note that &quot;clear&quot; only has effect on the object, not the underlying tarfile.</p> <h3>$tar-&gt;write ( [$file, $compressed, $prefix] )</h3>
<p>Write the in-memory archive to disk. The first argument can either be the name of a file or a reference to an already open filehandle (a GLOB reference).</p>
<p>The second argument is used to indicate compression. You can compress using &quot;gzip&quot;, &quot;bzip2&quot; or &quot;xz&quot;. If you pass a digit, it's assumed to be the &quot;gzip&quot; compression level (between 1 and 9), but the use of constants is preferred:</p>

<pre>  # write a gzip compressed file
  $tar-&gt;write( 'out.tgz', COMPRESS_GZIP );
  # write a bzip compressed file
  $tar-&gt;write( 'out.tbz', COMPRESS_BZIP );
  # write a xz compressed file
  $tar-&gt;write( 'out.txz', COMPRESS_XZ );
</pre>
<p>Note that when you pass in a filehandle, the compression argument is ignored, as all files are printed verbatim to your filehandle. If you wish to enable compression with filehandles, use an &quot;IO::Zlib&quot;, &quot;IO::Compress::Bzip2&quot; or &quot;IO::Compress::Xz&quot; filehandle instead.</p>
<p>The third argument is an optional prefix. All files will be tucked away in the directory you specify as prefix. So if you have files 'a' and 'b' in your archive, and you specify 'foo' as prefix, they will be written to the archive as 'foo/a' and 'foo/b'.</p>
<p>If no arguments are given, &quot;write&quot; returns the entire formatted archive as a string, which could be useful if you'd like to stuff the archive into a socket or a pipe to gzip or something.</p> <h3>$tar-&gt;add_files( @filenamelist )</h3>
<p>Takes a list of filenames and adds them to the in-memory archive.</p>
<p>The path to the file is automatically converted to a Unix like equivalent for use in the archive, and, if on MacOS, the file's modification time is converted from the MacOS epoch to the Unix epoch. So tar archives created on MacOS with <b>Archive::Tar</b> can be read both with <i>tar</i> on Unix and applications like <i>suntar</i> or <i>Stuffit Expander</i> on MacOS.</p>
<p>Be aware that the file's type/creator and resource fork will be lost, which is usually what you want in cross-platform archives.</p>
<p>Instead of a filename, you can also pass it an existing &quot;Archive::Tar::File&quot; object from, for example, another archive. The object will be clone, and effectively be a copy of the original, not an alias.</p>
<p>Returns a list of &quot;Archive::Tar::File&quot; objects that were just added.</p> <h3>$tar-&gt;add_data ( $filename, $data, [$opthashref] )</h3>
<p>Takes a filename, a scalar full of data and optionally a reference to a hash with specific options.</p>
<p>Will add a file to the in-memory archive, with name $filename and content $data. Specific properties can be set using $opthashref. The following list of properties is supported: name, size, mtime (last modified date), mode, uid, gid, linkname, uname, gname, devmajor, devminor, prefix, type. (On MacOS, the file's path and modification times are converted to Unix equivalents.)</p>
<p>Valid values for the file type are the following constants defined by Archive::Tar::Constant:</p>
<dl> 
<dt>FILE</dt> 
<dd>Regular file.</dd> 
<dt>HARDLINK</dt> 
 
<dt>SYMLINK</dt> 
<dd>Hard and symbolic (&quot;soft&quot;) links; linkname should specify target.</dd> 
<dt>CHARDEV</dt> 
 
<dt>BLOCKDEV</dt> 
<dd>Character and block devices. devmajor and devminor should specify the major and minor device numbers.</dd> 
<dt>DIR</dt> 
<dd>Directory.</dd> 
<dt>FIFO</dt> 
<dd>FIFO (named pipe).</dd> 
<dt>SOCKET</dt> 
<dd>Socket.</dd>
</dl>
<p>Returns the &quot;Archive::Tar::File&quot; object that was just added, or &quot;undef&quot; on failure.</p> <h3>$tar-&gt;error( [$BOOL] )</h3>
<p>Returns the current error string (usually, the last error reported). If a true value was specified, it will give the &quot;Carp::longmess&quot; equivalent of the error, in effect giving you a stacktrace.</p>
<p>For backwards compatibility, this error is also available as $Archive::Tar::error although it is much recommended you use the method call instead.</p> <h3>$tar-&gt;setcwd( $cwd );</h3>
<p>&quot;Archive::Tar&quot; needs to know the current directory, and it will run Cwd::cwd() <i>every</i> time it extracts a <i>relative</i> entry from the tarfile and saves it in the file system. (As of version 1.30, however, &quot;Archive::Tar&quot; will use the speed optimization described below automatically, so it's only relevant if you're using extract_file()).</p>
<p>Since &quot;Archive::Tar&quot; doesn't change the current directory internally while it is extracting the items in a tarball, all calls to Cwd::cwd() can be avoided if we can guarantee that the current directory doesn't get changed externally.</p>
<p>To use this performance boost, set the current directory via</p>

<pre>    use Cwd;
    $tar-&gt;setcwd( cwd() );
</pre>
<p>once before calling a function like &quot;extract_file&quot; and &quot;Archive::Tar&quot; will use the current directory setting from then on and won't call Cwd::cwd() internally.</p>
<p>To switch back to the default behaviour, use</p>

<pre>    $tar-&gt;setcwd( undef );
</pre>
<p>and &quot;Archive::Tar&quot; will call Cwd::cwd() internally again.</p>
<p>If you're using &quot;Archive::Tar&quot;'s extract() method, setcwd() will be called for you.</p> <h2>Class Methods</h2> <h3>Archive::Tar-&gt;create_archive($file, $compressed, @filelist)</h3>
<p>Creates a tar file from the list of files provided. The first argument can either be the name of the tar file to create or a reference to an open file handle (e.g. a GLOB reference).</p>
<p>The second argument is used to indicate compression. You can compress using &quot;gzip&quot;, &quot;bzip2&quot; or &quot;xz&quot;. If you pass a digit, it's assumed to be the &quot;gzip&quot; compression level (between 1 and 9), but the use of constants is preferred:</p>

<pre>  # write a gzip compressed file
  Archive::Tar-&gt;create_archive( 'out.tgz', COMPRESS_GZIP, @filelist );
  # write a bzip compressed file
  Archive::Tar-&gt;create_archive( 'out.tbz', COMPRESS_BZIP, @filelist );
  # write a xz compressed file
  Archive::Tar-&gt;create_archive( 'out.txz', COMPRESS_XZ, @filelist );
</pre>
<p>Note that when you pass in a filehandle, the compression argument is ignored, as all files are printed verbatim to your filehandle. If you wish to enable compression with filehandles, use an &quot;IO::Zlib&quot;, &quot;IO::Compress::Bzip2&quot; or &quot;IO::Compress::Xz&quot; filehandle instead.</p>
<p>The remaining arguments list the files to be included in the tar file. These files must all exist. Any files which don't exist or can't be read are silently ignored.</p>
<p>If the archive creation fails for any reason, &quot;create_archive&quot; will return false. Please use the &quot;error&quot; method to find the cause of the failure.</p>
<p>Note that this method does not write &quot;on the fly&quot; as it were; it still reads all the files into memory before writing out the archive. Consult the FAQ below if this is a problem.</p> <h3>Archive::Tar-&gt;iter( $filename, [ $compressed, {opt =&gt; $val} ] )</h3>
<p>Returns an iterator function that reads the tar file without loading it all in memory. Each time the function is called it will return the next file in the tarball. The files are returned as &quot;Archive::Tar::File&quot; objects. The iterator function returns the empty list once it has exhausted the files contained.</p>
<p>The second argument can be a hash reference with options, which are identical to the arguments passed to read().</p>
<p>Example usage:</p>

<pre>    my $next = Archive::Tar-&gt;iter( &quot;example.tar.gz&quot;, 1, {filter =&gt; qr/\.pm$/} );
    while( my $f = $next-&gt;() ) {
        print $f-&gt;name, &quot;\n&quot;;
        $f-&gt;extract or warn &quot;Extraction failed&quot;;
        # ....
    }
</pre> <h3>Archive::Tar-&gt;list_archive($file, $compressed, [\@properties])</h3>
<p>Returns a list of the names of all the files in the archive. The first argument can either be the name of the tar file to list or a reference to an open file handle (e.g. a GLOB reference).</p>
<p>If list_archive() is passed an array reference as its third argument it returns a list of hash references containing the requested properties of each file. The following list of properties is supported: full_path, name, size, mtime (last modified date), mode, uid, gid, linkname, uname, gname, devmajor, devminor, prefix, type.</p>
<p>See &quot;Archive::Tar::File&quot; for details about supported properties.</p>
<p>Passing an array reference containing only one element, 'name', is special cased to return a list of names rather than a list of hash references.</p> <h3>Archive::Tar-&gt;extract_archive($file, $compressed)</h3>
<p>Extracts the contents of the tar file. The first argument can either be the name of the tar file to create or a reference to an open file handle (e.g. a GLOB reference). All relative paths in the tar file will be created underneath the current working directory.</p>
<p>&quot;extract_archive&quot; will return a list of files it extracted. If the archive extraction fails for any reason, &quot;extract_archive&quot; will return false. Please use the &quot;error&quot; method to find the cause of the failure.</p> <h3>$bool = Archive::Tar-&gt;has_io_string</h3>
<p>Returns true if we currently have &quot;IO::String&quot; support loaded.</p>
<p>Either &quot;IO::String&quot; or &quot;perlio&quot; support is needed to support writing stringified archives. Currently, &quot;perlio&quot; is the preferred method, if available.</p>
<p>See the &quot;GLOBAL VARIABLES&quot; section to see how to change this preference.</p> <h3>$bool = Archive::Tar-&gt;has_perlio</h3>
<p>Returns true if we currently have &quot;perlio&quot; support loaded.</p>
<p>This requires &quot;perl-5.8&quot; or higher, compiled with &quot;perlio&quot;</p>
<p>Either &quot;IO::String&quot; or &quot;perlio&quot; support is needed to support writing stringified archives. Currently, &quot;perlio&quot; is the preferred method, if available.</p>
<p>See the &quot;GLOBAL VARIABLES&quot; section to see how to change this preference.</p> <h3>$bool = Archive::Tar-&gt;has_zlib_support</h3>
<p>Returns true if &quot;Archive::Tar&quot; can extract &quot;zlib&quot; compressed archives</p> <h3>$bool = Archive::Tar-&gt;has_bzip2_support</h3>
<p>Returns true if &quot;Archive::Tar&quot; can extract &quot;bzip2&quot; compressed archives</p> <h3>$bool = Archive::Tar-&gt;has_xz_support</h3>
<p>Returns true if &quot;Archive::Tar&quot; can extract &quot;xz&quot; compressed archives</p> <h3>Archive::Tar-&gt;can_handle_compressed_files</h3>
<p>A simple checking routine, which will return true if &quot;Archive::Tar&quot; is able to uncompress compressed archives on the fly with &quot;IO::Zlib&quot;, &quot;IO::Compress::Bzip2&quot; and &quot;IO::Compress::Xz&quot; or false if not both are installed.</p>
<p>You can use this as a shortcut to determine whether &quot;Archive::Tar&quot; will do what you think before passing compressed archives to its &quot;read&quot; method.</p> <h2>GLOBAL VARIABLES</h2> <h3>$Archive::Tar::FOLLOW_SYMLINK</h3>
<p>Set this variable to 1 to make &quot;Archive::Tar&quot; effectively make a copy of the file when extracting. Default is 0, which means the symlink stays intact. Of course, you will have to pack the file linked to as well.</p>
<p>This option is checked when you write out the tarfile using &quot;write&quot; or &quot;create_archive&quot;.</p>
<p>This works just like &quot;/bin/tar&quot;'s &quot;-h&quot; option.</p> <h3>$Archive::Tar::CHOWN</h3>
<p>By default, &quot;Archive::Tar&quot; will try to &quot;chown&quot; your files if it is able to. In some cases, this may not be desired. In that case, set this variable to 0 to disable &quot;chown&quot;-ing, even if it were possible.</p>
<p>The default is 1.</p> <h3>$Archive::Tar::CHMOD</h3>
<p>By default, &quot;Archive::Tar&quot; will try to &quot;chmod&quot; your files to whatever mode was specified for the particular file in the archive. In some cases, this may not be desired. In that case, set this variable to 0 to disable &quot;chmod&quot;-ing.</p>
<p>The default is 1.</p> <h3>$Archive::Tar::SAME_PERMISSIONS</h3>
<p>When, $Archive::Tar::CHMOD is enabled, this setting controls whether the permissions on files from the archive are used without modification of if they are filtered by removing any setid bits and applying the current umask.</p>
<p>The default is 1 for the root user and 0 for normal users.</p> <h3>$Archive::Tar::DO_NOT_USE_PREFIX</h3>
<p>By default, &quot;Archive::Tar&quot; will try to put paths that are over 100 characters in the &quot;prefix&quot; field of your tar header, as defined per POSIX-standard. However, some (older) tar programs do not implement this spec. To retain compatibility with these older or non-POSIX compliant versions, you can set the $DO_NOT_USE_PREFIX variable to a true value, and &quot;Archive::Tar&quot; will use an alternate way of dealing with paths over 100 characters by using the &quot;GNU Extended Header&quot; feature.</p>
<p>Note that clients who do not support the &quot;GNU Extended Header&quot; feature will not be able to read these archives. Such clients include tars on &quot;Solaris&quot;, &quot;Irix&quot; and &quot;AIX&quot;.</p>
<p>The default is 0.</p> <h3>$Archive::Tar::DEBUG</h3>
<p>Set this variable to 1 to always get the &quot;Carp::longmess&quot; output of the warnings, instead of the regular &quot;carp&quot;. This is the same message you would get by doing:</p>

<pre>    $tar-&gt;error(1);
</pre>
<p>Defaults to 0.</p> <h3>$Archive::Tar::WARN</h3>
<p>Set this variable to 0 if you do not want any warnings printed. Personally I recommend against doing this, but people asked for the option. Also, be advised that this is of course not threadsafe.</p>
<p>Defaults to 1.</p> <h3>$Archive::Tar::error</h3>
<p>Holds the last reported error. Kept for historical reasons, but its use is very much discouraged. Use the error() method instead:</p>

<pre>    warn $tar-&gt;error unless $tar-&gt;extract;
</pre>
<p>Note that in older versions of this module, the error() method would return an effectively global value even when called an instance method as above. This has since been fixed, and multiple instances of &quot;Archive::Tar&quot; now have separate error strings.</p> <h3>$Archive::Tar::INSECURE_EXTRACT_MODE</h3>
<p>This variable indicates whether &quot;Archive::Tar&quot; should allow files to be extracted outside their current working directory.</p>
<p>Allowing this could have security implications, as a malicious tar archive could alter or replace any file the extracting user has permissions to. Therefor, the default is to not allow insecure extractions.</p>
<p>If you trust the archive, or have other reasons to allow the archive to write files outside your current working directory, set this variable to &quot;true&quot;.</p>
<p>Note that this is a backwards incompatible change from version 1.36 and before.</p> <h3>$Archive::Tar::EXTRACT_HARDLINK</h3>
<p>Prior to version 3.06 Archive::Tar would honour hardlinks in archives. Version 3.06 and onwards will skip hardlinks unless this flag is set. Exercise caution when enabling this.</p> <h3>$Archive::Tar::HAS_PERLIO</h3>
<p>This variable holds a boolean indicating if we currently have &quot;perlio&quot; support loaded. This will be enabled for any perl greater than 5.8 compiled with &quot;perlio&quot;.</p>
<p>If you feel strongly about disabling it, set this variable to &quot;false&quot;. Note that you will then need &quot;IO::String&quot; installed to support writing stringified archives.</p>
<p>Don't change this variable unless you <b>really</b> know what you're doing.</p> <h3>$Archive::Tar::HAS_IO_STRING</h3>
<p>This variable holds a boolean indicating if we currently have &quot;IO::String&quot; support loaded. This will be enabled for any perl that has a loadable &quot;IO::String&quot; module.</p>
<p>If you feel strongly about disabling it, set this variable to &quot;false&quot;. Note that you will then need &quot;perlio&quot; support from your perl to be able to write stringified archives.</p>
<p>Don't change this variable unless you <b>really</b> know what you're doing.</p> <h3>$Archive::Tar::ZERO_PAD_NUMBERS</h3>
<p>This variable holds a boolean indicating if we will create zero padded numbers for &quot;size&quot;, &quot;mtime&quot; and &quot;checksum&quot;. The default is 0, indicating that we will create space padded numbers. Added for compatibility with &quot;busybox&quot; implementations.</p> <h3>Tuning the way RESOLVE_SYMLINK will works</h3>
<p>You can tune the behaviour by setting the $Archive::Tar::RESOLVE_SYMLINK variable, or $ENV{PERL5_AT_RESOLVE_SYMLINK} before loading the module Archive::Tar.</p>
<p>Values can be one of the following:</p>
<dl> 
<dt>none</dt> 
<dd>Disable this mechanism and failed as it was in previous version (&lt;1.88)</dd> 
<dt>speed (default)</dt> 
<dd>If you prefer speed this will read again the whole archive using <b>read()</b> so all entries will be available</dd> 
<dt>memory</dt> 
<dd>If you prefer memory</dd>
</dl>
<p>Limitation: It won't work for terminal, pipe or sockets or every non seekable source.</p> <h3>$Archive::Tar::EXTRACT_BLOCK_SIZE</h3>
<p>This variable holds an integer with the block size that should be used when writing files during extraction. It defaults to 1 GiB. Please note that this cannot be arbitrarily large since some operating systems limit the number of bytes that can be written in one call to <a href="/docs/linux/man/2-write/">write</a>(2), so if this is too large, extraction may fail with an error.</p> <h3>$Archive::Tar::MAX_FILE_SIZE</h3>
<p>This variable holds an upper bound on the per-entry declared size that &quot;Archive::Tar&quot; will accept when reading an archive. Entries whose header claims a larger size are refused with an error before any read allocation. Defaults to 1 GiB. Set to 0 to disable the cap.</p> <h2>FAQ</h2>
<dl> 
<dt>What's the minimum perl version required to run Archive::Tar?</dt> 
<dd>You will need perl version 5.005_03 or newer.</dd> 
<dt>Isn't Archive::Tar slow?</dt> 
<dd>Yes it is. It's pure perl, so it's a lot slower then your &quot;/bin/tar&quot; However, it's very portable. If speed is an issue, consider using &quot;/bin/tar&quot; instead.</dd> 
<dt>Isn't Archive::Tar heavier on memory than /bin/tar?</dt> 
<dd>Yes it is, see previous answer. Since &quot;Compress::Zlib&quot; and therefore &quot;IO::Zlib&quot; doesn't support &quot;seek&quot; on their filehandles, there is little choice but to read the archive into memory. This is ok if you want to do in-memory manipulation of the archive. <p>If you just want to extract, use the &quot;extract_archive&quot; class method instead. It will optimize and write to disk immediately.</p> <p>Another option is to use the &quot;iter&quot; class method to iterate over the files in the tarball without reading them all in memory at once.</p> </dd> 
<dt>Can you lazy-load data instead?</dt> 
<dd>In some cases, yes. You can use the &quot;iter&quot; class method to iterate over the files in the tarball without reading them all in memory at once.</dd> 
<dt>How much memory will an X kb tar file need?</dt> 
<dd>Probably more than X kb, since it will all be read into memory. If this is a problem, and you don't need to do in memory manipulation of the archive, consider using the &quot;iter&quot; class method, or &quot;/bin/tar&quot; instead.</dd> 
<dt>What do you do with unsupported filetypes in an archive?</dt> 
<dd>&quot;Unix&quot; has a few filetypes that aren't supported on other platforms, like &quot;Win32&quot;. If we encounter a &quot;hardlink&quot; or &quot;symlink&quot; we'll just try to make a copy of the original file, rather than throwing an error. <p>This does require you to read the entire archive in to memory first, since otherwise we wouldn't know what data to fill the copy with. (This means that you cannot use the class methods, including &quot;iter&quot; on archives that have incompatible filetypes and still expect things to work).</p> <p>For other filetypes, like &quot;chardevs&quot; and &quot;blockdevs&quot; we'll warn that the extraction of this particular item didn't work.</p> </dd> 
<dt>I'm using WinZip, or some other non-POSIX client, and files are not being extracted properly!</dt> 
<dd>By default, &quot;Archive::Tar&quot; is in a completely POSIX-compatible mode, which uses the POSIX-specification of &quot;tar&quot; to store files. For paths greater than 100 characters, this is done using the &quot;POSIX header prefix&quot;. Non-POSIX-compatible clients may not support this part of the specification, and may only support the &quot;GNU Extended Header&quot; functionality. To facilitate those clients, you can set the $Archive::Tar::DO_NOT_USE_PREFIX variable to &quot;true&quot;. See the &quot;GLOBAL VARIABLES&quot; section for details on this variable. <p>Note that GNU tar earlier than version 1.14 does not cope well with the &quot;POSIX header prefix&quot;. If you use such a version, consider setting the $Archive::Tar::DO_NOT_USE_PREFIX variable to &quot;true&quot;.</p> </dd> 
<dt>How do I extract only files that have property X from an archive?</dt> 
<dd>Sometimes, you might not wish to extract a complete archive, just the files that are relevant to you, based on some criteria. <p>You can do this by filtering a list of &quot;Archive::Tar::File&quot; objects based on your criteria. For example, to extract only files that have the string &quot;foo&quot; in their title, you would use:</p>  <pre>    $tar-&gt;extract(
        grep { $_-&gt;full_path =~ /foo/ } $tar-&gt;get_files
    );
    </pre> <p>This way, you can filter on any attribute of the files in the archive. Consult the &quot;Archive::Tar::File&quot; documentation on how to use these objects.</p> </dd> 
<dt>How do I access .tar.Z files?</dt> 
<dd>The &quot;Archive::Tar&quot; module can optionally use &quot;Compress::Zlib&quot; (via the &quot;IO::Zlib&quot; module) to access tar files that have been compressed with &quot;gzip&quot;. Unfortunately tar files compressed with the Unix &quot;compress&quot; utility cannot be read by &quot;Compress::Zlib&quot; and so cannot be directly accesses by &quot;Archive::Tar&quot;. <p>If the &quot;uncompress&quot; or &quot;gunzip&quot; programs are available, you can use one of these workarounds to read &quot;.tar.Z&quot; files from &quot;Archive::Tar&quot;</p> <p>Firstly with &quot;uncompress&quot;</p>  <pre>    use Archive::Tar;
    open F, &quot;uncompress -c $filename |&quot;;
    my $tar = Archive::Tar-&gt;new(*F);
    ...
    </pre> <p>and this with &quot;gunzip&quot;</p>  <pre>    use Archive::Tar;
    open F, &quot;gunzip -c $filename |&quot;;
    my $tar = Archive::Tar-&gt;new(*F);
    ...
    </pre> <p>Similarly, if the &quot;compress&quot; program is available, you can use this to write a &quot;.tar.Z&quot; file</p>  <pre>    use Archive::Tar;
    use IO::File;
    my $fh = IO::File-&gt;new( &quot;| compress -c &gt;$filename&quot; );
    my $tar = Archive::Tar-&gt;new();
    ...
    $tar-&gt;write($fh);
    $fh-&gt;close ;
    </pre> </dd> 
<dt>How do I handle Unicode strings?</dt> 
<dd>&quot;Archive::Tar&quot; uses byte semantics for any files it reads from or writes to disk. This is not a problem if you only deal with files and never look at their content or work solely with byte strings. But if you use Unicode strings with character semantics, some additional steps need to be taken. <p>For example, if you add a Unicode string like</p>  <pre>    # Problem
    $tar-&gt;add_data('file.txt', &quot;Euro: \x{20AC}&quot;);
    </pre> <p>then there will be a problem later when the tarfile gets written out to disk via &quot;$tar-&gt;write()&quot;:</p>  <pre>    Wide character in print at .../Archive/Tar.pm line 1014.
    </pre> <p>The data was added as a Unicode string and when writing it out to disk, the &quot;:utf8&quot; line discipline wasn't set by &quot;Archive::Tar&quot;, so Perl tried to convert the string to ISO-8859 and failed. The written file now contains garbage.</p> <p>For this reason, Unicode strings need to be converted to UTF-8-encoded bytestrings before they are handed off to add_data():</p>  <pre>    use Encode;
    my $data = &quot;Accented character: \x{20AC}&quot;;
    $data = encode('utf8', $data);
    $tar-&gt;add_data('file.txt', $data);
    </pre> <p>A opposite problem occurs if you extract a UTF8-encoded file from a tarball. Using get_content() on the &quot;Archive::Tar::File&quot; object will return its content as a bytestring, not as a Unicode string.</p> <p>If you want it to be a Unicode string (because you want character semantics with operations like regular expression matching), you need to decode the UTF8-encoded content and have Perl convert it into a Unicode string:</p>  <pre>    use Encode;
    my $data = $tar-&gt;get_content();
    # Make it a Unicode string
    $data = decode('utf8', $data);
    </pre> <p>There is no easy way to provide this functionality in &quot;Archive::Tar&quot;, because a tarball can contain many files, and each of which could be encoded in a different way.</p> </dd>
</dl> <h2>CAVEATS</h2>
<p>The AIX tar does not fill all unused space in the tar archive with 0x00. This sometimes leads to warning messages from &quot;Archive::Tar&quot;.</p>

<pre>  Invalid header block at offset nnn
</pre>
<p>A fix for that problem is scheduled to be released in the following levels of AIX, all of which should be coming out in the 4th quarter of 2009:</p>

<pre> AIX 5.3 TL7 SP10
 AIX 5.3 TL8 SP8
 AIX 5.3 TL9 SP5
 AIX 5.3 TL10 SP2
 AIX 6.1 TL0 SP11
 AIX 6.1 TL1 SP7
 AIX 6.1 TL2 SP6
 AIX 6.1 TL3 SP3
</pre>
<p>The IBM APAR number for this problem is IZ50240 (Reported component ID: 5765G0300 / AIX 5.3). It is possible to get an ifix for that problem. If you need an ifix please contact your local IBM AIX support.</p> <h2>TODO</h2>
<dl> 
<dt>Check if passed in handles are open for read/write</dt> 
<dd>Currently I don't know of any portable pure perl way to do this. Suggestions welcome.</dd> 
<dt>Allow archives to be passed in as string</dt> 
<dd>Currently, we only allow opened filehandles or filenames, but not strings. The internals would need some reworking to facilitate stringified archives.</dd> 
<dt>Facilitate processing an opened filehandle of a compressed archive</dt> 
<dd>Currently, we only support this if the filehandle is an IO::Zlib object. Environments, like apache, will present you with an opened filehandle to an uploaded file, which might be a compressed archive.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>The GNU tar specification</dt> 
<dd>&lt;https://www.gnu.org/software/tar/manual/tar.html&gt;</dd> 
<dt>The PAX format specification</dt> 
<dd>The specification which tar derives from; &lt;https://pubs.opengroup.org/onlinepubs/007904975/utilities/pax.html&gt;</dd>
</dl> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p>
<p>Please reports bugs to &lt;bug-archive-tar@rt.cpan.org&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Sean Burke, Chris Nandor, Chip Salzenberg, Tim Heaney, Gisle Aas, Rainer Tammer and especially Andrew Savige for their help and suggestions.</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2002 - 2009 Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
