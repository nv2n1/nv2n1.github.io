---
title: "Archive::Zip(3)"
name: "archive-zip"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-zip/"
description: "Archive::Zip – Provide an interface to ZIP archive files."
---

<p>Archive::Zip – Provide an interface to ZIP archive files.</p> <h2>SYNOPSIS</h2>
<pre><code>   # Create a Zip file
   use Archive::Zip qw( :ERROR_CODES :CONSTANTS );
   my $zip = Archive::Zip-&gt;new();
   # Add a directory
   my $dir_member = $zip-&gt;addDirectory( 'dirname/' );
   # Add a file from a string with compression
   my $string_member = $zip-&gt;addString( 'This is a test', 'stringMember.txt' );
   $string_member-&gt;desiredCompressionMethod( COMPRESSION_DEFLATED );
   # Add a file from disk
   my $file_member = $zip-&gt;addFile( 'xyz.pl', 'AnotherName.pl' );
   # Save the Zip file
   unless ( $zip-&gt;writeToFileNamed('someZip.zip') == AZ_OK ) {
       die 'write error';
   }
   # Read a Zip file
   my $somezip = Archive::Zip-&gt;new();
   unless ( $somezip-&gt;read( 'someZip.zip' ) == AZ_OK ) {
       die 'read error';
   }
   # Change the compression type for a file in the Zip
   my $member = $somezip-&gt;memberNamed( 'stringMember.txt' );
   $member-&gt;desiredCompressionMethod( COMPRESSION_STORED );
   unless ( $zip-&gt;writeToFileNamed( 'someOtherZip.zip' ) == AZ_OK ) {
       die 'write error';
   }</code></pre><h2>DESCRIPTION</h2>
<p>The Archive::Zip module allows a Perl program to create, manipulate, read, and write Zip archive files.</p>
<p>Zip archives can be created, or you can read from existing zip files.</p>
<p>Once created, they can be written to files, streams, or strings. Members can be added, removed, extracted, replaced, rearranged, and enumerated. They can also be renamed or have their dates, comments, or other attributes queried or modified. Their data can be compressed or uncompressed as needed.</p>
<p>Members can be created from members in existing Zip files, or from existing directories, files, or strings.</p>
<p>This module uses the Compress::Raw::Zlib library to read and write the compressed streams inside the files.</p>
<p>One can use Archive::Zip::MemberRead to read the zip file archive members as if they were files.</p> <h3>File Naming</h3>
<p>Regardless of what your local file system uses for file naming, names in a Zip file are in Unix format (<i>forward</i> slashes (/) separating directory names, etc.).</p>
<p>&quot;Archive::Zip&quot; tries to be consistent with file naming conventions, and will translate back and forth between native and Zip file names.</p>
<p>However, it can't guess which format names are in. So two rules control what kind of file name you must pass various routines:</p>
<dl> 
<dt>Names of files are in local format.</dt> 
<dd>&quot;File::Spec&quot; and &quot;File::Basename&quot; are used for various file operations. When you're referring to a file on your system, use its file naming conventions.</dd> 
<dt>Names of archive members are in Unix format.</dt> 
<dd>This applies to every method that refers to an archive member, or provides a name for new archive members. The &quot;extract()&quot; methods that can take one or two names will convert from local to zip names if you call them with a single name.</dd>
</dl> <h3>Archive::Zip Object Model</h3>
<p><i>Overview</i></p>
<p>Archive::Zip::Archive objects are what you ordinarily deal with. These maintain the structure of a zip file, without necessarily holding data. When a zip is read from a disk file, the (possibly compressed) data still lives in the file, not in memory. Archive members hold information about the individual members, but not (usually) the actual member data. When the zip is written to a (different) file, the member data is compressed or copied as needed. It is possible to make archive members whose data is held in a string in memory, but this is not done when a zip file is read. Directory members don't have any data.</p> <h3>Inheritance</h3>
<pre>  Exporter
   Archive::Zip                            Common base class, has defs.
       Archive::Zip::Archive               A Zip archive.
       Archive::Zip::Member                Abstract superclass for all members.
           Archive::Zip::StringMember      Member made from a string
           Archive::Zip::FileMember        Member made from an external file
               Archive::Zip::ZipFileMember Member that lives in a zip file
               Archive::Zip::NewFileMember Member whose data is in a file
           Archive::Zip::DirectoryMember   Member that is a directory
</pre> <h2>EXPORTS</h2>
<dl> 
<dt>:CONSTANTS</dt> 
<dd>Exports the following constants: <p>FA_MSDOS FA_UNIX GPBF_ENCRYPTED_MASK GPBF_DEFLATING_COMPRESSION_MASK GPBF_HAS_DATA_DESCRIPTOR_MASK COMPRESSION_STORED COMPRESSION_DEFLATED IFA_TEXT_FILE_MASK IFA_TEXT_FILE IFA_BINARY_FILE COMPRESSION_LEVEL_NONE COMPRESSION_LEVEL_DEFAULT COMPRESSION_LEVEL_FASTEST COMPRESSION_LEVEL_BEST_COMPRESSION ZIP64_SUPPORTED ZIP64_AS_NEEDED ZIP64_EOCD ZIP64_HEADERS</p> </dd> 
<dt>:MISC_CONSTANTS</dt> 
<dd>Exports the following constants (only necessary for extending the module): <p>FA_AMIGA FA_VAX_VMS FA_VM_CMS FA_ATARI_ST FA_OS2_HPFS FA_MACINTOSH FA_Z_SYSTEM FA_CPM FA_WINDOWS_NTFS GPBF_IMPLODING_8K_SLIDING_DICTIONARY_MASK GPBF_IMPLODING_3_SHANNON_FANO_TREES_MASK GPBF_IS_COMPRESSED_PATCHED_DATA_MASK COMPRESSION_SHRUNK DEFLATING_COMPRESSION_NORMAL DEFLATING_COMPRESSION_MAXIMUM DEFLATING_COMPRESSION_FAST DEFLATING_COMPRESSION_SUPER_FAST COMPRESSION_REDUCED_1 COMPRESSION_REDUCED_2 COMPRESSION_REDUCED_3 COMPRESSION_REDUCED_4 COMPRESSION_IMPLODED COMPRESSION_TOKENIZED COMPRESSION_DEFLATED_ENHANCED COMPRESSION_PKWARE_DATA_COMPRESSION_LIBRARY_IMPLODED</p> </dd> 
<dt>:ERROR_CODES</dt> 
<dd>Explained below. Returned from most methods. <p>AZ_OK AZ_STREAM_END AZ_ERROR AZ_FORMAT_ERROR AZ_IO_ERROR</p> </dd>
</dl> <h2>ERROR CODES</h2>
<p>Many of the methods in Archive::Zip return error codes. These are implemented as inline subroutines, using the &quot;use constant&quot; pragma. They can be imported into your namespace using the &quot;:ERROR_CODES&quot; tag:</p>

<pre>  use Archive::Zip qw( :ERROR_CODES );
  ...
  unless ( $zip-&gt;read( 'myfile.zip' ) == AZ_OK ) {
      die &quot;whoops!&quot;;
  }
</pre>
<dl> 
<dt>AZ_OK (0)</dt> 
<dd>Everything is fine.</dd> 
<dt>AZ_STREAM_END (1)</dt> 
<dd>The read stream (or central directory) ended normally.</dd> 
<dt>AZ_ERROR (2)</dt> 
<dd>There was some generic kind of error.</dd> 
<dt>AZ_FORMAT_ERROR (3)</dt> 
<dd>There is a format error in a ZIP file being read.</dd> 
<dt>AZ_IO_ERROR (4)</dt> 
<dd>There was an IO error.</dd>
</dl> <h3>Compression</h3>
<p>Archive::Zip allows each member of a ZIP file to be compressed (using the Deflate algorithm) or uncompressed.</p>
<p>Other compression algorithms that some versions of ZIP have been able to produce are not supported. Each member has two compression methods: the one it's stored as (this is always COMPRESSION_STORED for string and external file members), and the one you desire for the member in the zip file.</p>
<p>These can be different, of course, so you can make a zip member that is not compressed out of one that is, and vice versa.</p>
<p>You can inquire about the current compression and set the desired compression method:</p>

<pre>  my $member = $zip-&gt;memberNamed( 'xyz.txt' );
  $member-&gt;compressionMethod();    # return current compression
  # set to read uncompressed
  $member-&gt;desiredCompressionMethod( COMPRESSION_STORED );
  # set to read compressed
  $member-&gt;desiredCompressionMethod( COMPRESSION_DEFLATED );
</pre>
<p>There are two different compression methods:</p>
<dl> 
<dt>COMPRESSION_STORED</dt> 
<dd>File is stored (no compression)</dd> 
<dt>COMPRESSION_DEFLATED</dt> 
<dd>File is Deflated</dd>
</dl> <h3>Compression Levels</h3>
<p>If a member's desiredCompressionMethod is COMPRESSION_DEFLATED, you can choose different compression levels. This choice may affect the speed of compression and decompression, as well as the size of the compressed member data.</p>

<pre>  $member-&gt;desiredCompressionLevel( 9 );
</pre>
<p>The levels given can be:</p>
<ul> <li>0 or COMPRESSION_LEVEL_NONE <p>This is the same as saying</p>  <pre>  $member-&gt;desiredCompressionMethod( COMPRESSION_STORED );
    </pre> </li> <li>1 .. 9 <p>1 gives the best speed and worst compression, and 9 gives the best compression and worst speed.</p> </li> <li>COMPRESSION_LEVEL_FASTEST <p>This is a synonym for level 1.</p> </li> <li>COMPRESSION_LEVEL_BEST_COMPRESSION <p>This is a synonym for level 9.</p> </li> <li>COMPRESSION_LEVEL_DEFAULT <p>This gives a good compromise between speed and compression, and is currently equivalent to 6 (this is in the zlib code). This is the level that will be used if not specified.</p> </li>
</ul> <h2>Archive::Zip Methods</h2>
<p>The Archive::Zip class (and its invisible subclass Archive::Zip::Archive) implement generic zip file functionality. Creating a new Archive::Zip object actually makes an Archive::Zip::Archive object, but you don't have to worry about this unless you're subclassing.</p> <h3>Constructor</h3>
<dl> 
<dt>new( [$fileName] )</dt> 
 
<dt>new( { filename =&gt; $fileName } )</dt> 
<dd>Make a new, empty zip archive.  <pre>    my $zip = Archive::Zip-&gt;new();
    </pre> <p>If an additional argument is passed, <b>new()</b> will call <b>read()</b> to read the contents of an archive:</p>  <pre>    my $zip = Archive::Zip-&gt;new( 'xyz.zip' );
    </pre> <p>If a filename argument is passed and the read fails for any reason, new will return undef. For this reason, it may be better to call read separately.</p> </dd>
</dl> <h3>Zip Archive Utility Methods</h3>
<p>These Archive::Zip methods may be called as functions or as object methods. Do not call them as class methods:</p>

<pre>    $zip = Archive::Zip-&gt;new();
    $crc = Archive::Zip::computeCRC32( 'ghijkl' );    # OK
    $crc = $zip-&gt;computeCRC32( 'ghijkl' );            # also OK
    $crc = Archive::Zip-&gt;computeCRC32( 'ghijkl' );    # NOT OK
</pre>
<dl> 
<dt>Archive::Zip::computeCRC32( $string [, $crc] )</dt> 
 
<dt>Archive::Zip::computeCRC32( { string =&gt; $string [, checksum =&gt; $crc ] } )</dt> 
<dd>This is a utility function that uses the Compress::Raw::Zlib CRC routine to compute a CRC-32. You can get the CRC of a string:  <pre>    $crc = Archive::Zip::computeCRC32( $string );
    </pre> <p>Or you can compute the running CRC:</p>  <pre>    $crc = 0;
    $crc = Archive::Zip::computeCRC32( 'abcdef', $crc );
    $crc = Archive::Zip::computeCRC32( 'ghijkl', $crc );
    </pre> </dd> 
<dt>Archive::Zip::setChunkSize( $number )</dt> 
 
<dt>Archive::Zip::setChunkSize( { chunkSize =&gt; $number } )</dt> 
<dd>Report or change chunk size used for reading and writing. This can make big differences in dealing with large files. Currently, this defaults to 32K. This also changes the chunk size used for Compress::Raw::Zlib. You must call <b>setChunkSize()</b> before reading or writing. This is not exportable, so you must call it like:  <pre>    Archive::Zip::setChunkSize( 4096 );
    </pre> <p>or as a method on a zip (though this is a global setting). Returns old chunk size.</p> </dd> 
<dt><b>Archive::Zip::chunkSize()</b></dt> 
<dd>Returns the current chunk size:  <pre>    my $chunkSize = Archive::Zip::chunkSize();
    </pre> </dd> 
<dt>Archive::Zip::setErrorHandler( \&amp;subroutine )</dt> 
 
<dt>Archive::Zip::setErrorHandler( { subroutine =&gt; \&amp;subroutine } )</dt> 
<dd>Change the subroutine called with error strings. This defaults to \&amp;Carp::carp, but you may want to change it to get the error strings. This is not exportable, so you must call it like:  <pre>    Archive::Zip::setErrorHandler( \&amp;myErrorHandler );
    </pre> <p>If myErrorHandler is undef, resets handler to default. Returns old error handler. Note that if you call Carp::carp or a similar routine or if you're chaining to the default error handler from your error handler, you may want to increment the number of caller levels that are skipped (do not just set it to a number):</p>  <pre>    $Carp::CarpLevel++;
    </pre> </dd> 
<dt>Archive::Zip::tempFile( [ $tmpdir ] )</dt> 
 
<dt>Archive::Zip::tempFile( { tempDir =&gt; $tmpdir } )</dt> 
<dd>Create a uniquely named temp file. It will be returned open for read/write. If $tmpdir is given, it is used as the name of a directory to create the file in. If not given, creates the file using &quot;File::Spec::tmpdir()&quot;. Generally, you can override this choice using the  <pre>    $ENV{TMPDIR}
    </pre> <p>environment variable. But see the File::Spec documentation for your system. Note that on many systems, if you're running in taint mode, then you must make sure that $ENV{TMPDIR} is untainted for it to be used. Will <i>NOT</i> create $tmpdir if it does not exist (this is a change from prior versions!). Returns file handle and name:</p>  <pre>    my ($fh, $name) = Archive::Zip::tempFile();
    my ($fh, $name) = Archive::Zip::tempFile('myTempDir');
    my $fh = Archive::Zip::tempFile();  # if you don't need the name
    </pre> </dd>
</dl> <h3>Zip Archive Accessors</h3>
<dl> 
<dt><b>members()</b></dt> 
<dd>Return a copy of the members array  <pre>    my @members = $zip-&gt;members();
    </pre> </dd> 
<dt><b>numberOfMembers()</b></dt> 
<dd>Return the number of members I have</dd> 
<dt><b>memberNames()</b></dt> 
<dd>Return a list of the (internal) file names of the zip members</dd> 
<dt>memberNamed( $string )</dt> 
 
<dt>memberNamed( { zipName =&gt; $string } )</dt> 
<dd>Return ref to member whose filename equals given filename or undef. $string must be in Zip (Unix) filename format.</dd> 
<dt>membersMatching( $regex )</dt> 
 
<dt>membersMatching( { regex =&gt; $regex } )</dt> 
<dd>Return array of members whose filenames match given regular expression in list context. Returns number of matching members in scalar context.  <pre>    my @textFileMembers = $zip-&gt;membersMatching( '.*\.txt' );
    # or
    my $numberOfTextFiles = $zip-&gt;membersMatching( '.*\.txt' );
    </pre> </dd> 
<dt><b>zip64()</b></dt> 
<dd>Returns whether the previous read or write of the archive has been done in zip64 format.</dd> 
<dt><b>desiredZip64Mode()</b></dt> 
<dd>Gets or sets which parts of the archive should be written in zip64 format: All parts as needed (ZIP64_AS_NEEDED), the default, force writing the zip64 end of central directory record (ZIP64_EOCD), force writing the zip64 EOCD record and all headers in zip64 format (ZIP64_HEADERS).</dd> 
<dt><b>versionMadeBy()</b></dt> 
 
<dt><b>versionNeededToExtract()</b></dt> 
<dd>Gets the fields from the zip64 end of central directory record. These are always 0 if the archive is not in zip64 format.</dd> 
<dt><b>diskNumber()</b></dt> 
<dd>Return the disk that I start on. Not used for writing zips, but might be interesting if you read a zip in. This should be 0, as Archive::Zip does not handle multi-volume archives.</dd> 
<dt><b>diskNumberWithStartOfCentralDirectory()</b></dt> 
<dd>Return the disk number that holds the beginning of the central directory. Not used for writing zips, but might be interesting if you read a zip in. This should be 0, as Archive::Zip does not handle multi-volume archives.</dd> 
<dt><b>numberOfCentralDirectoriesOnThisDisk()</b></dt> 
<dd>Return the number of CD structures in the zipfile last read in. Not used for writing zips, but might be interesting if you read a zip in.</dd> 
<dt><b>numberOfCentralDirectories()</b></dt> 
<dd>Return the number of CD structures in the zipfile last read in. Not used for writing zips, but might be interesting if you read a zip in.</dd> 
<dt><b>centralDirectorySize()</b></dt> 
<dd>Returns central directory size, as read from an external zip file. Not used for writing zips, but might be interesting if you read a zip in.</dd> 
<dt><b>centralDirectoryOffsetWRTStartingDiskNumber()</b></dt> 
<dd>Returns the offset into the zip file where the CD begins. Not used for writing zips, but might be interesting if you read a zip in.</dd> 
<dt>zipfileComment( [ $string ] )</dt> 
 
<dt>zipfileComment( [ { comment =&gt; $string } ] )</dt> 
<dd>Get or set the zipfile comment. Returns the old comment.  <pre>    print $zip-&gt;zipfileComment();
    $zip-&gt;zipfileComment( 'New Comment' );
    </pre> </dd> 
<dt><b>eocdOffset()</b></dt> 
<dd>Returns the (unexpected) number of bytes between where the EOCD was found and where it expected to be. This is normally 0, but would be positive if something (a virus, perhaps) had added bytes somewhere before the EOCD. Not used for writing zips, but might be interesting if you read a zip in. Here is an example of how you can diagnose this:  <pre>  my $zip = Archive::Zip-&gt;new('somefile.zip');
  if ($zip-&gt;eocdOffset())
  {
    warn &quot;A virus has added &quot;, $zip-&gt;eocdOffset, &quot; bytes of garbage\n&quot;;
  }
    </pre> <p>The &quot;eocdOffset()&quot; is used to adjust the starting position of member headers, if necessary.</p> </dd> 
<dt><b>fileName()</b></dt> 
<dd>Returns the name of the file last read from. If nothing has been read yet, returns an empty string; if read from a file handle, returns the handle in string form.</dd>
</dl> <h3>Zip Archive Member Operations</h3>
<p>Various operations on a zip file modify members. When a member is passed as an argument, you can either use a reference to the member itself, or the name of a member. Of course, using the name requires that names be unique within a zip (this is not enforced).</p>
<dl> 
<dt>removeMember( $memberOrName )</dt> 
 
<dt>removeMember( { memberOrZipName =&gt; $memberOrName } )</dt> 
<dd>Remove and return the given member, or match its name and remove it. Returns undef if member or name does not exist in this Zip. No-op if member does not belong to this zip.</dd> 
<dt>replaceMember( $memberOrName, $newMember )</dt> 
 
<dt>replaceMember( { memberOrZipName =&gt; $memberOrName, newMember =&gt; $newMember } )</dt> 
<dd>Remove and return the given member, or match its name and remove it. Replace with new member. Returns undef if member or name does not exist in this Zip, or if $newMember is undefined. <p>It is an (undiagnosed) error to provide a $newMember that is a member of the zip being modified.</p>  <pre>    my $member1 = $zip-&gt;removeMember( 'xyz' );
    my $member2 = $zip-&gt;replaceMember( 'abc', $member1 );
    # now, $member2 (named 'abc') is not in $zip,
    # and $member1 (named 'xyz') is, having taken $member2's place.
    </pre> </dd> 
<dt>extractMember( $memberOrName [, $extractedName ] )</dt> 
 
<dt>extractMember( { memberOrZipName =&gt; $memberOrName [, name =&gt; $extractedName ] } )</dt> 
<dd>Extract the given member, or match its name and extract it. Returns undef if member does not exist in this Zip. If optional second arg is given, use it as the name of the extracted member. Otherwise, the internal filename of the member is used as the name of the extracted file or directory. If you pass $extractedName, it should be in the local file system's format. If you do not pass $extractedName and the internal filename traverses a parent directory or a symbolic link, the extraction will be aborted with &quot;AC_ERROR&quot; for security reason. All necessary directories will be created. Returns &quot;AZ_OK&quot; on success.</dd> 
<dt>extractMemberWithoutPaths( $memberOrName [, $extractedName ] )</dt> 
 
<dt>extractMemberWithoutPaths( { memberOrZipName =&gt; $memberOrName [, name =&gt; $extractedName ] } )</dt> 
<dd>Extract the given member, or match its name and extract it. Does not use path information (extracts into the current directory). Returns undef if member does not exist in this Zip. If optional second arg is given, use it as the name of the extracted member (its paths will be deleted too). Otherwise, the internal filename of the member (minus paths) is used as the name of the extracted file or directory. Returns &quot;AZ_OK&quot; on success. If you do not pass $extractedName and the internal filename is equalled to a local symbolic link, the extraction will be aborted with &quot;AC_ERROR&quot; for security reason.</dd> 
<dt>addMember( $member )</dt> 
 
<dt>addMember( { member =&gt; $member } )</dt> 
<dd>Append a member (possibly from another zip file) to the zip file. Returns the new member. Generally, you will use <b>addFile()</b>, <b>addDirectory()</b>, <b>addFileOrDirectory()</b>, <b>addString()</b>, or <b>read()</b> to add members.  <pre>    # Move member named 'abc' to end of zip:
    my $member = $zip-&gt;removeMember( 'abc' );
    $zip-&gt;addMember( $member );
    </pre> </dd> 
<dt>updateMember( $memberOrName, $fileName )</dt> 
 
<dt>updateMember( { memberOrZipName =&gt; $memberOrName, name =&gt; $fileName } )</dt> 
<dd>Update a single member from the file or directory named $fileName. Returns the (possibly added or updated) member, if any; &quot;undef&quot; on errors. The comparison is based on &quot;lastModTime()&quot; and (in the case of a non-directory) the size of the file.</dd> 
<dt>addFile( $fileName [, $newName, $compressionLevel ] )</dt> 
 
<dt>addFile( { filename =&gt; $fileName [, zipName =&gt; $newName, compressionLevel =&gt; $compressionLevel } ] )</dt> 
<dd>Append a member whose data comes from an external file, returning the member or undef. The member will have its file name set to the name of the external file, and its desiredCompressionMethod set to COMPRESSION_DEFLATED. The file attributes and last modification time will be set from the file. If the name given does not represent a readable plain file or symbolic link, undef will be returned. $fileName must be in the format required for the local file system. The optional $newName argument sets the internal file name to something different than the given $fileName. $newName, if given, must be in Zip name format (i.e. Unix). The text mode bit will be set if the contents appears to be text (as returned by the &quot;-T&quot; perl operator). <p><i>NOTE</i> that you should not (generally) use absolute path names in zip member names, as this will cause problems with some zip tools as well as introduce a security hole and make the zip harder to use.</p> </dd> 
<dt>addDirectory( $directoryName [, $fileName ] )</dt> 
 
<dt>addDirectory( { directoryName =&gt; $directoryName [, zipName =&gt; $fileName ] } )</dt> 
<dd>Append a member created from the given directory name. The directory name does not have to name an existing directory. If the named directory exists, the file modification time and permissions are set from the existing directory, otherwise they are set to now and permissive default permissions. $directoryName must be in local file system format. The optional second argument sets the name of the archive member (which defaults to $directoryName). If given, it must be in Zip (Unix) format. Returns the new member.</dd> 
<dt>addFileOrDirectory( $name [, $newName, $compressionLevel ] )</dt> 
 
<dt>addFileOrDirectory( { name =&gt; $name [, zipName =&gt; $newName, compressionLevel =&gt; $compressionLevel ] } )</dt> 
<dd>Append a member from the file or directory named $name. If $newName is given, use it for the name of the new member. Will add or remove trailing slashes from $newName as needed. $name must be in local file system format. The optional second argument sets the name of the archive member (which defaults to $name). If given, it must be in Zip (Unix) format.</dd> 
<dt>addString( $stringOrStringRef, $name, [$compressionLevel] )</dt> 
 
<dt>addString( { string =&gt; $stringOrStringRef [, zipName =&gt; $name, compressionLevel =&gt; $compressionLevel ] } )</dt> 
<dd>Append a member created from the given string or string reference. The name is given by the second argument. Returns the new member. The last modification time will be set to now, and the file attributes will be set to permissive defaults.  <pre>    my $member = $zip-&gt;addString( 'This is a test', 'test.txt' );
    </pre> </dd> 
<dt>contents( $memberOrMemberName [, $newContents ] )</dt> 
 
<dt>contents( { memberOrZipName =&gt; $memberOrMemberName [, contents =&gt; $newContents ] } )</dt> 
<dd>Returns the uncompressed data for a particular member, or undef.  <pre>    print &quot;xyz.txt contains &quot; . $zip-&gt;contents( 'xyz.txt' );
    </pre> <p>Also can change the contents of a member:</p>  <pre>    $zip-&gt;contents( 'xyz.txt', 'This is the new contents' );
    </pre> <p>If called expecting an array as the return value, it will include the status as the second value in the array.</p>  <pre>    ($content, $status) = $zip-&gt;contents( 'xyz.txt');
    </pre> </dd>
</dl> <h3>Zip Archive I/O operations</h3>
<p>A Zip archive can be written to a file or file handle, or read from one.</p>
<dl> 
<dt>writeToFileNamed( $fileName )</dt> 
 
<dt>writeToFileNamed( { fileName =&gt; $fileName } )</dt> 
<dd>Write a zip archive to named file. Returns &quot;AZ_OK&quot; on success.  <pre>    my $status = $zip-&gt;writeToFileNamed( 'xx.zip' );
    die &quot;error somewhere&quot; if $status != AZ_OK;
    </pre> <p>Note that if you use the same name as an existing zip file that you read in, you will clobber ZipFileMembers. So instead, write to a different file name, then delete the original. If you use the &quot;overwrite()&quot; or &quot;overwriteAs()&quot; methods, you can re-write the original zip in this way. $fileName should be a valid file name on your system.</p> </dd> 
<dt>writeToFileHandle( $fileHandle [, $seekable] )</dt> 
<dd>Write a zip archive to a file handle. Return AZ_OK on success. The optional second arg tells whether or not to try to seek backwards to re-write headers. If not provided, it is set if the Perl &quot;-f&quot; test returns true. This could fail on some operating systems, though.  <pre>    my $fh = IO::File-&gt;new( 'someFile.zip', 'w' );
    unless ( $zip-&gt;writeToFileHandle( $fh ) == AZ_OK ) {
        # error handling
    }
    </pre> <p>If you pass a file handle that is not seekable (like if you're writing to a pipe or a socket), pass a false second argument:</p>  <pre>    my $fh = IO::File-&gt;new( '| cat &gt; somefile.zip', 'w' );
    $zip-&gt;writeToFileHandle( $fh, 0 );   # fh is not seekable
    </pre> <p>If this method fails during the write of a member, that member and all following it will return false from &quot;wasWritten()&quot;. See <b>writeCentralDirectory()</b> for a way to deal with this. If you want, you can write data to the file handle before passing it to <b>writeToFileHandle()</b>; this could be used (for instance) for making self-extracting archives. However, this only works reliably when writing to a real file (as opposed to STDOUT or some other possible non-file).</p> <p>See examples/selfex.pl for how to write a self-extracting archive.</p> </dd> 
<dt>writeCentralDirectory( $fileHandle [, $offset ] )</dt> 
 
<dt>writeCentralDirectory( { fileHandle =&gt; $fileHandle [, offset =&gt; $offset ] } )</dt> 
<dd>Writes the central directory structure to the given file handle. <p>Returns AZ_OK on success. If given an $offset, will seek to that point before writing. This can be used for recovery in cases where writeToFileHandle or writeToFileNamed returns an IO error because of running out of space on the destination file.</p> <p>You can truncate the zip by seeking backwards and then writing the directory:</p>  <pre>    my $fh = IO::File-&gt;new( 'someFile.zip', 'w' );
        my $retval = $zip-&gt;writeToFileHandle( $fh );
    if ( $retval == AZ_IO_ERROR ) {
        my @unwritten = grep { not $_-&gt;wasWritten() } $zip-&gt;members();
        if (@unwritten) {
            $zip-&gt;removeMember( $member ) foreach my $member ( @unwritten );
            $zip-&gt;writeCentralDirectory( $fh,
            $unwritten[0]-&gt;writeLocalHeaderRelativeOffset());
        }
    }
    </pre> </dd> 
<dt>overwriteAs( $newName )</dt> 
 
<dt>overwriteAs( { filename =&gt; $newName } )</dt> 
<dd>Write the zip to the specified file, as safely as possible. This is done by first writing to a temp file, then renaming the original if it exists, then renaming the temp file, then deleting the renamed original if it exists. Returns AZ_OK if successful.</dd> 
<dt><b>overwrite()</b></dt> 
<dd>Write back to the original zip file. See <b>overwriteAs()</b> above. If the zip was not ever read from a file, this generates an error.</dd> 
<dt>read( $fileName )</dt> 
 
<dt>read( { filename =&gt; $fileName } )</dt> 
<dd>Read zipfile headers from a zip file, appending new members. Returns &quot;AZ_OK&quot; or error code.  <pre>    my $zipFile = Archive::Zip-&gt;new();
    my $status = $zipFile-&gt;read( '/some/FileName.zip' );
    </pre> </dd> 
<dt>readFromFileHandle( $fileHandle, $filename )</dt> 
 
<dt>readFromFileHandle( { fileHandle =&gt; $fileHandle, filename =&gt; $filename } )</dt> 
<dd>Read zipfile headers from an already-opened file handle, appending new members. Does not close the file handle. Returns &quot;AZ_OK&quot; or error code. Note that this requires a seekable file handle; reading from a stream is not yet supported, but using in-memory data is.  <pre>    my $fh = IO::File-&gt;new( '/some/FileName.zip', 'r' );
    my $zip1 = Archive::Zip-&gt;new();
    my $status = $zip1-&gt;readFromFileHandle( $fh );
    my $zip2 = Archive::Zip-&gt;new();
    $status = $zip2-&gt;readFromFileHandle( $fh );
    </pre> <p>Read zip using in-memory data (recursable):</p>  <pre>    open my $fh, &quot;&lt;&quot;, &quot;archive.zip&quot; or die $!;
    my $zip_data = do { local $.; &lt;$fh&gt; };
    my $zip = Archive::Zip-&gt;new;
    open my $dh, &quot;+&lt;&quot;, \$zip_data;
    $zip-&gt;readFromFileHandle ($dh);
    </pre> </dd>
</dl> <h3>Zip Archive Tree operations</h3>
<p>These used to be in Archive::Zip::Tree but got moved into Archive::Zip. They enable operation on an entire tree of members or files. A usage example:</p>

<pre>  use Archive::Zip;
  my $zip = Archive::Zip-&gt;new();
  # add all readable files and directories below . as xyz/*
  $zip-&gt;addTree( '.', 'xyz' );
  # add all readable plain files below /abc as def/*
  $zip-&gt;addTree( '/abc', 'def', sub { -f &amp;&amp; -r } );
  # add all .c files below /tmp as stuff/*
  $zip-&gt;addTreeMatching( '/tmp', 'stuff', '\.c$' );
  # add all .o files below /tmp as stuff/* if they aren't writable
  $zip-&gt;addTreeMatching( '/tmp', 'stuff', '\.o$', sub { ! -w } );
  # add all .so files below /tmp that are smaller than 200 bytes as stuff/*
  $zip-&gt;addTreeMatching( '/tmp', 'stuff', '\.o$', sub { -s &lt; 200 } );
  # and write them into a file
  $zip-&gt;writeToFileNamed('xxx.zip');
  # now extract the same files into /tmpx
  $zip-&gt;extractTree( 'stuff', '/tmpx' );
</pre>
<dl> 
<dt>$zip-&gt;addTree( $root, $dest [, $pred, $compressionLevel ] ) -- Add tree of files to a zip</dt> 
 
<dt>$zip-&gt;addTree( { root =&gt; $root, zipName =&gt; $dest [, select =&gt; $pred, compressionLevel =&gt; $compressionLevel ] )</dt> 
<dd>$root is the root of the tree of files and directories to be added. It is a valid directory name on your system. $dest is the name for the root in the zip file (undef or blank means to use relative pathnames). It is a valid ZIP directory name (that is, it uses forward slashes (/) for separating directory components). $pred is an optional subroutine reference to select files: it is passed the name of the prospective file or directory using $_, and if it returns true, the file or directory will be included. The default is to add all readable files and directories. For instance, using  <pre>  my $pred = sub { /\.txt/ };
  $zip-&gt;addTree( '.', '', $pred );
    </pre> <p>will add all the .txt files in and below the current directory, using relative names, and making the names identical in the zipfile:</p>  <pre>  original name           zip member name
  ./xyz                   xyz
  ./a/                    a/
  ./a/b                   a/b
    </pre> <p>To translate absolute to relative pathnames, just pass them in: $zip-&gt;addTree( '/c/d', 'a' );</p>  <pre>  original name           zip member name
  /c/d/xyz                a/xyz
  /c/d/a/                 a/a/
  /c/d/a/b                a/a/b
    </pre> <p>Returns AZ_OK on success. Note that this will not follow symbolic links to directories. Note also that this does not check for the validity of filenames.</p> <p>Note that you generally <i>don't</i> want to make zip archive member names absolute.</p> </dd> 
<dt>$zip-&gt;addTreeMatching( $root, $dest, $pattern [, $pred, $compressionLevel ] )</dt> 
 
<dt>$zip-&gt;addTreeMatching( { root =&gt; $root, zipName =&gt; $dest, pattern =&gt; $pattern [, select =&gt; $pred, compressionLevel =&gt; $compressionLevel ] } )</dt> 
<dd>$root is the root of the tree of files and directories to be added $dest is the name for the root in the zip file (undef means to use relative pathnames) $pattern is a (non-anchored) regular expression for filenames to match $pred is an optional subroutine reference to select files: it is passed the name of the prospective file or directory in $_, and if it returns true, the file or directory will be included. The default is to add all readable files and directories. To add all files in and below the current directory whose names end in &quot;.pl&quot;, and make them extract into a subdirectory named &quot;xyz&quot;, do this:  <pre>  $zip-&gt;addTreeMatching( '.', 'xyz', '\.pl$' )
    </pre> <p>To add all <i>writable</i> files in and below the directory named &quot;/abc&quot; whose names end in &quot;.pl&quot;, and make them extract into a subdirectory named &quot;xyz&quot;, do this:</p>  <pre>  $zip-&gt;addTreeMatching( '/abc', 'xyz', '\.pl$', sub { -w } )
    </pre> <p>Returns AZ_OK on success. Note that this will not follow symbolic links to directories.</p> </dd> 
<dt>$zip-&gt;updateTree( $root [, $dest , $pred , $mirror, $compressionLevel ] );</dt> 
 
<dt>$zip-&gt;updateTree( { root =&gt; $root [, zipName =&gt; $dest, select =&gt; $pred, mirror =&gt; $mirror, compressionLevel =&gt; $compressionLevel ] } );</dt> 
<dd>Update a zip file from a directory tree. <p>&quot;updateTree()&quot; takes the same arguments as &quot;addTree()&quot;, but first checks to see whether the file or directory already exists in the zip file, and whether it has been changed.</p> <p>If the fourth argument $mirror is true, then delete all my members if corresponding files were not found.</p> <p>Returns an error code or AZ_OK if all is well.</p> </dd> 
<dt>$zip-&gt;extractTree( [ $root, $dest, $volume } ] )</dt> 
 
<dt>$zip-&gt;extractTree( [ { root =&gt; $root, zipName =&gt; $dest, volume =&gt; $volume } ] )</dt> 
<dd>If you don't give any arguments at all, will extract all the files in the zip with their original names. <p>If you supply one argument for $root, &quot;extractTree&quot; will extract all the members whose names start with $root into the current directory, stripping off $root first. $root is in Zip (Unix) format. For instance,</p>  <pre>  $zip-&gt;extractTree( 'a' );
    </pre> <p>when applied to a zip containing the files: a/x a/b/c ax/d/e d/e will extract:</p> <p>a/x as ./x</p> <p>a/b/c as ./b/c</p> <p>If you give two arguments, &quot;extractTree&quot; extracts all the members whose names start with $root. It will translate $root into $dest to construct the destination file name. $root and $dest are in Zip (Unix) format. For instance,</p>  <pre>   $zip-&gt;extractTree( 'a', 'd/e' );
    </pre> <p>when applied to a zip containing the files: a/x a/b/c ax/d/e d/e will extract:</p> <p>a/x to d/e/x</p> <p>a/b/c to d/e/b/c and ignore ax/d/e and d/e</p> <p>If you give three arguments, &quot;extractTree&quot; extracts all the members whose names start with $root. It will translate $root into $dest to construct the destination file name, and then it will convert to local file system format, using $volume as the name of the destination volume.</p> <p>$root and $dest are in Zip (Unix) format.</p> <p>$volume is in local file system format.</p> <p>For instance, under Windows,</p>  <pre>   $zip-&gt;extractTree( 'a', 'd/e', 'f:' );
    </pre> <p>when applied to a zip containing the files: a/x a/b/c ax/d/e d/e will extract:</p> <p>a/x to f:d/e/x</p> <p>a/b/c to f:d/e/b/c and ignore ax/d/e and d/e</p> <p>If you want absolute paths (the prior example used paths relative to the current directory on the destination volume, you can specify these in $dest:</p>  <pre>   $zip-&gt;extractTree( 'a', '/d/e', 'f:' );
    </pre> <p>when applied to a zip containing the files: a/x a/b/c ax/d/e d/e will extract:</p> <p>a/x to f:\d\e\x</p> <p>a/b/c to f:\d\e\b\c and ignore ax/d/e and d/e</p> <p>If the path to the extracted file traverses a parent directory or a symbolic link, the extraction will be aborted with &quot;AC_ERROR&quot; for security reason. Returns an error code or AZ_OK if everything worked OK.</p> </dd>
</dl> <h2>Archive::Zip Global Variables</h2>
<dl> 
<dt>$Archive::Zip::UNICODE</dt> 
<dd>This variable governs how Unicode file and directory names are added to or extracted from an archive. If set, file and directory names are considered to be UTF-8 encoded. This is <i>EXPERIMENTAL AND BUGGY (there are some edge cases</i> <i>on Win32)</i>. Please report problems.  <pre>    {
        local $Archive::Zip::UNICODE = 1;
        $zip-&gt;addFile('Déjà vu.txt');
    }
    </pre> </dd>
</dl> <h2>MEMBER OPERATIONS</h2> <h3>Member Class Methods</h3>
<p>Several constructors allow you to construct members without adding them to a zip archive. These work the same as the <b>addFile()</b>, <b>addDirectory()</b>, and <b>addString()</b> zip instance methods described above, but they don't add the new members to a zip.</p>
<dl> 
<dt>Archive::Zip::Member-&gt;newFromString( $stringOrStringRef [, $fileName ] )</dt> 
 
<dt>Archive::Zip::Member-&gt;newFromString( { string =&gt; $stringOrStringRef [, zipName =&gt; $fileName ] )</dt> 
<dd>Construct a new member from the given string. Returns undef on error.  <pre>    my $member = Archive::Zip::Member-&gt;newFromString( 'This is a test' );
    my $member = Archive::Zip::Member-&gt;newFromString( 'This is a test', 'test.txt' );
    my $member = Archive::Zip::Member-&gt;newFromString( { string =&gt; 'This is a test', zipName =&gt; 'test.txt' } );
    </pre> </dd> 
<dt>newFromFile( $fileName [, $zipName ] )</dt> 
 
<dt>newFromFile( { filename =&gt; $fileName [, zipName =&gt; $zipName ] } )</dt> 
<dd>Construct a new member from the given file. Returns undef on error.  <pre>    my $member = Archive::Zip::Member-&gt;newFromFile( 'xyz.txt' );
    </pre> </dd> 
<dt>newDirectoryNamed( $directoryName [, $zipname ] )</dt> 
 
<dt>newDirectoryNamed( { directoryName =&gt; $directoryName [, zipName =&gt; $zipname ] } )</dt> 
<dd>Construct a new member from the given directory. $directoryName must be a valid name on your file system; it does not have to exist. <p>If given, $zipname will be the name of the zip member; it must be a valid Zip (Unix) name. If not given, it will be converted from $directoryName.</p> <p>Returns undef on error.</p>  <pre>    my $member = Archive::Zip::Member-&gt;newDirectoryNamed( 'CVS/' );
    </pre> </dd>
</dl> <h3>Member Simple Accessors</h3>
<p>These methods get (and/or set) member attribute values.</p>
<p>The zip64 format requires parts of the member data to be stored in the so-called extra fields. You cannot get nor set this zip64 data through the extra field accessors described in this section. In fact, the low-level member methods ensure that the zip64 data in the extra fields is handled completely transparently and invisibly to the user when members are read or written.</p>
<dl> 
<dt><b>zip64()</b></dt> 
<dd>Returns whether the previous read or write of the member has been done in zip64 format.</dd> 
<dt><b>desiredZip64Mode()</b></dt> 
<dd>Gets or sets whether the member's headers should be written in zip64 format: As needed (ZIP64_AS_NEEDED), the default, or always (ZIP64_HEADERS).</dd> 
<dt><b>versionMadeBy()</b></dt> 
<dd>Gets the field from the member header.</dd> 
<dt>fileAttributeFormat( [ $format ] )</dt> 
 
<dt>fileAttributeFormat( [ { format =&gt; $format ] } )</dt> 
<dd>Gets or sets the field from the member header. These are &quot;FA_*&quot; values.</dd> 
<dt><b>versionNeededToExtract()</b></dt> 
<dd>Gets the field from the member header.</dd> 
<dt><b>bitFlag()</b></dt> 
<dd>Gets the general purpose bit field from the member header. This is where the &quot;GPBF_*&quot; bits live.</dd> 
<dt><b>compressionMethod()</b></dt> 
<dd>Returns the member compression method. This is the method that is currently being used to compress the member data. This will be COMPRESSION_STORED for added string or file members, or any of the &quot;COMPRESSION_*&quot; values for members from a zip file. However, this module can only handle members whose data is in COMPRESSION_STORED or COMPRESSION_DEFLATED format.</dd> 
<dt>desiredCompressionMethod( [ $method ] )</dt> 
 
<dt>desiredCompressionMethod( [ { compressionMethod =&gt; $method } ] )</dt> 
<dd>Get or set the member's &quot;desiredCompressionMethod&quot;. This is the compression method that will be used when the member is written. Returns prior desiredCompressionMethod. Only COMPRESSION_DEFLATED or COMPRESSION_STORED are valid arguments. Changing to COMPRESSION_STORED will change the member desiredCompressionLevel to 0; changing to COMPRESSION_DEFLATED will change the member desiredCompressionLevel to COMPRESSION_LEVEL_DEFAULT.</dd> 
<dt>desiredCompressionLevel( [ $level ] )</dt> 
 
<dt>desiredCompressionLevel( [ { compressionLevel =&gt; $level } ] )</dt> 
<dd>Get or set the member's desiredCompressionLevel This is the method that will be used to write. Returns prior desiredCompressionLevel. Valid arguments are 0 through 9, COMPRESSION_LEVEL_NONE, COMPRESSION_LEVEL_DEFAULT, COMPRESSION_LEVEL_BEST_COMPRESSION, and COMPRESSION_LEVEL_FASTEST. 0 or COMPRESSION_LEVEL_NONE will change the desiredCompressionMethod to COMPRESSION_STORED. All other arguments will change the desiredCompressionMethod to COMPRESSION_DEFLATED.</dd> 
<dt><b>externalFileName()</b></dt> 
<dd>Return the member's external file name, if any, or undef.</dd> 
<dt><b>fileName()</b></dt> 
<dd>Get or set the member's internal filename. Returns the (possibly new) filename. Names will have backslashes converted to forward slashes, and will have multiple consecutive slashes converted to single ones.</dd> 
<dt><b>lastModFileDateTime()</b></dt> 
<dd>Return the member's last modification date/time stamp in MS-DOS format.</dd> 
<dt><b>lastModTime()</b></dt> 
<dd>Return the member's last modification date/time stamp, converted to unix localtime format.  <pre>    print &quot;Mod Time: &quot; . scalar( localtime( $member-&gt;lastModTime() ) );
    </pre> </dd> 
<dt><b>setLastModFileDateTimeFromUnix()</b></dt> 
<dd>Set the member's lastModFileDateTime from the given unix time.  <pre>    $member-&gt;setLastModFileDateTimeFromUnix( time() );
    </pre> </dd> 
<dt><b>internalFileAttributes()</b></dt> 
<dd>Return the internal file attributes field from the zip header. This is only set for members read from a zip file.</dd> 
<dt><b>externalFileAttributes()</b></dt> 
<dd>Return member attributes as read from the ZIP file. Note that these are NOT UNIX!</dd> 
<dt>unixFileAttributes( [ $newAttributes ] )</dt> 
 
<dt>unixFileAttributes( [ { attributes =&gt; $newAttributes } ] )</dt> 
<dd>Get or set the member's file attributes using UNIX file attributes. Returns old attributes.  <pre>    my $oldAttribs = $member-&gt;unixFileAttributes( 0666 );
    </pre> <p>Note that the return value has more than just the file permissions, so you will have to mask off the lowest bits for comparisons.</p> </dd> 
<dt>localExtraField( [ $newField ] )</dt> 
 
<dt>localExtraField( [ { field =&gt; $newField } ] )</dt> 
<dd>Gets or sets the extra field that was read from the local header. The extra field must be in the proper format. If it is not or if the new field contains data related to the zip64 format, this method does not modify the extra field and returns AZ_FORMAT_ERROR, otherwise it returns AZ_OK.</dd> 
<dt>cdExtraField( [ $newField ] )</dt> 
 
<dt>cdExtraField( [ { field =&gt; $newField } ] )</dt> 
<dd>Gets or sets the extra field that was read from the central directory header. The extra field must be in the proper format. If it is not or if the new field contains data related to the zip64 format, this method does not modify the extra field and returns AZ_FORMAT_ERROR, otherwise it returns AZ_OK.</dd> 
<dt><b>extraFields()</b></dt> 
<dd>Return both local and CD extra fields, concatenated.</dd> 
<dt>fileComment( [ $newComment ] )</dt> 
 
<dt>fileComment( [ { comment =&gt; $newComment } ] )</dt> 
<dd>Get or set the member's file comment.</dd> 
<dt><b>hasDataDescriptor()</b></dt> 
<dd>Get or set the data descriptor flag. If this is set, the local header will not necessarily have the correct data sizes. Instead, a small structure will be stored at the end of the member data with these values. This should be transparent in normal operation.</dd> 
<dt><b>crc32()</b></dt> 
<dd>Return the CRC-32 value for this member. This will not be set for members that were constructed from strings or external files until after the member has been written.</dd> 
<dt><b>crc32String()</b></dt> 
<dd>Return the CRC-32 value for this member as an 8 character printable hex string. This will not be set for members that were constructed from strings or external files until after the member has been written.</dd> 
<dt><b>compressedSize()</b></dt> 
<dd>Return the compressed size for this member. This will not be set for members that were constructed from strings or external files until after the member has been written.</dd> 
<dt><b>uncompressedSize()</b></dt> 
<dd>Return the uncompressed size for this member.</dd> 
<dt>password( [ $password ] )</dt> 
<dd>Returns the password for this member to be used on decryption. If $password is given, it will set the password for the decryption.</dd> 
<dt><b>isEncrypted()</b></dt> 
<dd>Return true if this member is encrypted. The Archive::Zip module does not currently support creation of encrypted members. Decryption works more or less like this:  <pre>  my $zip = Archive::Zip-&gt;new;
  $zip-&gt;read (&quot;encrypted.zip&quot;);
  for my $m (map { $zip-&gt;memberNamed ($_) } $zip-&gt;memberNames) {
      $m-&gt;password (&quot;secret&quot;);
      $m-&gt;contents;  # is &quot;&quot; when password was wrong
    </pre> <p>That shows that the password has to be set per member, and not per archive. This might change in the future.</p> </dd> 
<dt>isTextFile( [ $flag ] )</dt> 
 
<dt>isTextFile( [ { flag =&gt; $flag } ] )</dt> 
<dd>Returns true if I am a text file. Also can set the status if given an argument (then returns old state). Note that this module does not currently do anything with this flag upon extraction or storage. That is, bytes are stored in native format whether or not they came from a text file.</dd> 
<dt><b>isBinaryFile()</b></dt> 
<dd>Returns true if I am a binary file. Also can set the status if given an argument (then returns old state). Note that this module does not currently do anything with this flag upon extraction or storage. That is, bytes are stored in native format whether or not they came from a text file.</dd> 
<dt>extractToFileNamed( $fileName )</dt> 
 
<dt>extractToFileNamed( { name =&gt; $fileName } )</dt> 
<dd>Extract me to a file with the given name. The file will be created with default modes. Directories will be created as needed. The $fileName argument should be a valid file name on your file system. Returns AZ_OK on success.</dd> 
<dt><b>isDirectory()</b></dt> 
<dd>Returns true if I am a directory.</dd> 
<dt><b>isSymbolicLink()</b></dt> 
<dd>Returns true if I am a symbolic link.</dd> 
<dt><b>writeLocalHeaderRelativeOffset()</b></dt> 
<dd>Returns the file offset in bytes the last time I was written.</dd> 
<dt><b>wasWritten()</b></dt> 
<dd>Returns true if I was successfully written. Reset at the beginning of a write attempt.</dd>
</dl> <h3>Low-level member data reading</h3>
<p>It is possible to use lower-level routines to access member data streams, rather than the extract* methods and <b>contents()</b>. For instance, here is how to print the uncompressed contents of a member in chunks using these methods:</p>

<pre>    my ( $member, $status, $bufferRef );
    $member = $zip-&gt;memberNamed( 'xyz.txt' );
    $member-&gt;desiredCompressionMethod( COMPRESSION_STORED );
    $status = $member-&gt;rewindData();
    die &quot;error $status&quot; unless $status == AZ_OK;
    while ( ! $member-&gt;readIsDone() )
    {
    ( $bufferRef, $status ) = $member-&gt;readChunk();
    die &quot;error $status&quot;
                if $status != AZ_OK &amp;&amp; $status != AZ_STREAM_END;
    # do something with $bufferRef:
    print $$bufferRef;
    }
    $member-&gt;endRead();
</pre>
<dl> 
<dt>readChunk( [ $chunkSize ] )</dt> 
 
<dt>readChunk( [ { chunkSize =&gt; $chunkSize } ] )</dt> 
<dd>This reads the next chunk of given size from the member's data stream and compresses or uncompresses it as necessary, returning a reference to the bytes read and a status. If size argument is not given, defaults to global set by Archive::Zip::setChunkSize. Status is AZ_OK on success until the last chunk, where it returns AZ_STREAM_END. Returns &quot;( \$bytes, $status)&quot;.  <pre>    my ( $outRef, $status ) = $self-&gt;readChunk();
    print $$outRef if $status != AZ_OK &amp;&amp; $status != AZ_STREAM_END;
    </pre> </dd> 
<dt><b>rewindData()</b></dt> 
<dd>Rewind data and set up for reading data streams or writing zip files. Can take options for &quot;inflateInit()&quot; or &quot;deflateInit()&quot;, but this is not likely to be necessary. Subclass overrides should call this method. Returns &quot;AZ_OK&quot; on success.</dd> 
<dt><b>endRead()</b></dt> 
<dd>Reset the read variables and free the inflater or deflater. Must be called to close files, etc. Returns AZ_OK on success.</dd> 
<dt><b>readIsDone()</b></dt> 
<dd>Return true if the read has run out of data or encountered an error.</dd> 
<dt><b>contents()</b></dt> 
<dd>Return the entire uncompressed member data or undef in scalar context. When called in array context, returns &quot;( $string, $status )&quot;; status will be AZ_OK on success:  <pre>    my $string = $member-&gt;contents();
    # or
    my ( $string, $status ) = $member-&gt;contents();
    die &quot;error $status&quot; unless $status == AZ_OK;
    </pre> <p>Can also be used to set the contents of a member (this may change the class of the member):</p>  <pre>    $member-&gt;contents( &quot;this is my new contents&quot; );
    </pre> </dd> 
<dt>extractToFileHandle( $fh )</dt> 
 
<dt>extractToFileHandle( { fileHandle =&gt; $fh } )</dt> 
<dd>Extract (and uncompress, if necessary) the member's contents to the given file handle. Return AZ_OK on success. <p>For members representing symbolic links, pass the name of the symbolic link as file handle. Ensure that all directories in the path to the symbolic link already exist.</p> </dd>
</dl> <h2>Archive::Zip::FileMember methods</h2>
<p>The Archive::Zip::FileMember class extends Archive::Zip::Member. It is the base class for both ZipFileMember and NewFileMember classes. This class adds an &quot;externalFileName&quot; and an &quot;fh&quot; member to keep track of the external file.</p>
<dl> 
<dt><b>externalFileName()</b></dt> 
<dd>Return the member's external filename.</dd> 
<dt><b>fh()</b></dt> 
<dd>Return the member's read file handle. Automatically opens file if necessary.</dd>
</dl> <h2>Archive::Zip::ZipFileMember methods</h2>
<p>The Archive::Zip::ZipFileMember class represents members that have been read from external zip files.</p>
<dl> 
<dt><b>diskNumberStart()</b></dt> 
<dd>Returns the disk number that the member's local header resides in. Should be 0.</dd> 
<dt><b>localHeaderRelativeOffset()</b></dt> 
<dd>Returns the offset into the zip file where the member's local header is.</dd> 
<dt><b>dataOffset()</b></dt> 
<dd>Returns the offset from the beginning of the zip file to the member's data.</dd>
</dl> <h2>REQUIRED MODULES</h2>
<p>Archive::Zip requires several other modules:</p>
<p>Carp</p>
<p>Compress::Raw::Zlib</p>
<p>Cwd</p>
<p>File::Basename</p>
<p>File::Copy</p>
<p>File::Find</p>
<p>File::Path</p>
<p>File::Spec</p>
<p>IO::File</p>
<p>IO::Seekable</p>
<p>Time::Local</p> <h2>BUGS AND CAVEATS</h2> <h3>When not to use Archive::Zip</h3>
<p>If you are just going to be extracting zips (and/or other archives) you are recommended to look at using Archive::Extract instead, as it is much easier to use and factors out archive-specific functionality.</p> <h3>Zip64 Format Support</h3>
<p>Since version 1.66 Archive::Zip supports the so-called zip64 format, which overcomes various limitations in the original zip file format. On some Perl interpreters, however, even version 1.66 and newer of Archive::Zip cannot support the zip64 format. Among these are all Perl interpreters that lack 64-bit support and those older than version 5.10.0.</p>
<p>Constant &quot;ZIP64_SUPPORTED&quot;, exported with tag :CONSTANTS, equals true if Archive::Zip on the current Perl interpreter supports the zip64 format. If it does not and you try to read or write an archive in zip64 format, anyway, Archive::Zip returns an error &quot;AZ_ERROR&quot; and reports an error message along the lines of &quot;zip64 format not supported on this Perl interpreter&quot;.</p> <h3>&quot;versionMadeBy&quot; and &quot;versionNeededToExtract&quot;</h3>
<p>The zip64 format and the zip file format in general specify what values to use for the &quot;versionMadeBy&quot; and &quot;versionNeededToExtract&quot; fields in the local file header, central directory file header, and zip64 EOCD record. In practice however, these fields seem to be more or less randomly used by various archiver implementations.</p>
<p>To achieve a compromise between backward compatibility and (whatever) standard compliance, Archive::Zip handles them as follows:</p>
<ul> <li>For field &quot;versionMadeBy&quot;, Archive::Zip uses default value 20 (45 for the zip64 EOCD record) or any previously read value. It never changes that value when writing a header, even if it is written in zip64 format, or when writing the zip64 EOCD record.</li> <li>Likewise for field &quot;versionNeededToExtract&quot;, but here Archive::Zip forces a minimum value of 45 when writing a header in zip64 format or the zip64 EOCD record.</li> <li>Finally, Archive::Zip never depends on the values of these fields in any way when reading an archive from a file or file handle.</li>
</ul> <h3>Try to avoid IO::Scalar</h3>
<p>One of the most common ways to use Archive::Zip is to generate Zip files in-memory. Most people use IO::Scalar for this purpose.</p>
<p>Unfortunately, as of 1.11 this module no longer works with IO::Scalar as it incorrectly implements seeking.</p>
<p>Anybody using IO::Scalar should consider porting to IO::String, which is smaller, lighter, and is implemented to be perfectly compatible with regular seekable filehandles.</p>
<p>Support for IO::Scalar most likely will <b>not</b> be restored in the future, as IO::Scalar itself cannot change the way it is implemented due to back-compatibility issues.</p> <h3>Wrong password for encrypted members</h3>
<p>When an encrypted member is read using the wrong password, you currently have to re-read the entire archive to try again with the correct password.</p> <h2>TO DO</h2>
<p>* auto-choosing storing vs compression</p>
<p>* extra field hooks (see notes.txt)</p>
<p>* check for duplicates on addition/renaming?</p>
<p>* Text file extraction (line end translation)</p>
<p>* Reading zip files from non-seekable inputs <br/> (Perhaps by proxying through IO::String?)</p>
<p>* separate unused constants into separate module</p>
<p>* cookbook style docs</p>
<p>* Handle tainted paths correctly</p>
<p>* Work on better compatibility with other IO:: modules</p>
<p>* Support encryption</p>
<p>* More user-friendly decryption</p> <h2>SUPPORT</h2>
<p>Bugs should be reported on GitHub</p>
<p>&lt;https://github.com/redhotpenguin/perl-Archive-Zip/issues&gt;</p>
<p>For other issues contact the maintainer.</p> <h2>AUTHOR</h2>
<p>Currently maintained by Fred Moyer &lt;fred@redhotpenguin.com&gt;</p>
<p>Previously maintained by Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Previously maintained by Steve Peters &lt;steve@fisharerojo.org&gt;.</p>
<p>File attributes code by Maurice Aubrey &lt;maurice@lovelyfilth.com&gt;.</p>
<p>Originally by Ned Konz &lt;nedkonz@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Some parts copyright 2006 - 2012 Adam Kennedy.</p>
<p>Some parts copyright 2005 Steve Peters.</p>
<p>Original work copyright 2000 - 2004 Ned Konz.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Look at Archive::Zip::MemberRead which is a wrapper that allows one to read Zip archive members as if they were files.</p>
<p>Compress::Raw::Zlib, Archive::Tar, Archive::Extract</p>
