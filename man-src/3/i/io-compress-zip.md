---
title: "IO::Compress::Zip(3)"
name: "io-compress-zip"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-compress-zip/"
description: "IO::Compress::Zip – Write zip files/buffers"
---

<p>IO::Compress::Zip – Write zip files/buffers</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Compress::Zip qw(zip $ZipError) ;
    my $status = zip $input =&gt; $output [,OPTS]
        or die "zip failed: $ZipError\n";
    my $z = IO::Compress::Zip-&gt;new( $output [,OPTS] )
        or die "zip failed: $ZipError\n";
    $z-&gt;print($string);
    $z-&gt;printf($format, $string);
    $z-&gt;write($string);
    $z-&gt;syswrite($string [, $length, $offset]);
    $z-&gt;flush();
    $z-&gt;tell();
    $z-&gt;eof();
    $z-&gt;seek($position, $whence);
    $z-&gt;binmode();
    $z-&gt;fileno();
    $z-&gt;opened();
    $z-&gt;autoflush();
    $z-&gt;input_line_number();
    $z-&gt;newStream( [OPTS] );
    $z-&gt;deflateParams();
    $z-&gt;close() ;
    $ZipError ;
    # IO::File mode
    print $z $string;
    printf $z $format, $string;
    tell $z
    eof $z
    seek $z, $position, $whence
    binmode $z
    fileno $z
    close $z ;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perl interface that allows writing zip compressed data to files or buffer.</p>
<p>The primary purpose of this module is to provide streaming write access to zip files and buffers.</p>
<p>At present the following compression methods are supported by IO::Compress::Zip</p>
<dl> 
<dt>Store (0)</dt> 
 
<dt>Deflate (8)</dt> 
 
<dt>Bzip2 (12)</dt> 
<dd>To write Bzip2 content, the module &quot;IO::Uncompress::Bunzip2&quot; must be installed.</dd> 
<dt>Lzma (14)</dt> 
<dd>To write LZMA content, the module &quot;IO::Uncompress::UnLzma&quot; must be installed.</dd> 
<dt>Zstandard (93)</dt> 
<dd>To write Zstandard content, the module &quot;IO::Compress::Zstd&quot; must be installed.</dd> 
<dt>Xz (95)</dt> 
<dd>To write Xz content, the module &quot;IO::Uncompress::UnXz&quot; must be installed.</dd>
</dl>
<p>For reading zip files/buffers, see the companion module IO::Uncompress::Unzip.</p> <h2>Functional Interface</h2>
<p>A top-level function, &quot;zip&quot;, is provided to carry out &quot;one-shot&quot; compression between buffers and/or files. For finer control over the compression process, see the &quot;OO Interface&quot; section.</p>

<pre>    use IO::Compress::Zip qw(zip $ZipError) ;
    zip $input_filename_or_reference =&gt; $output_filename_or_reference [,OPTS]
        or die &quot;zip failed: $ZipError\n&quot;;
</pre>
<p>The functional interface needs Perl5.005 or better.</p> <h3>zip $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</h3>
<p>&quot;zip&quot; expects at least two parameters, $input_filename_or_reference and $output_filename_or_reference and zero or more optional parameters (see &quot;Optional Parameters&quot;)</p>
<p><i>The </i><i>$input_filename_or_reference</i><i> parameter</i></p>
<p>The parameter, $input_filename_or_reference, is used to define the source of the uncompressed data.</p>
<p>It can take one of the following forms:</p>
<dl> 
<dt>A filename</dt> 
<dd>If the $input_filename_or_reference parameter is a simple scalar, it is assumed to be a filename. This file will be opened for reading and the input data will be read from it.</dd> 
<dt>A filehandle</dt> 
<dd>If the $input_filename_or_reference parameter is a filehandle, the input data will be read from it. The string '-' can be used as an alias for standard input.</dd> 
<dt>A scalar reference</dt> 
<dd>If $input_filename_or_reference is a scalar reference, the input data will be read from $$input_filename_or_reference.</dd> 
<dt>An array reference</dt> 
<dd>If $input_filename_or_reference is an array reference, each element in the array must be a filename. <p>The input data will be read from each file in turn.</p> <p>The complete array will be walked to ensure that it only contains valid filenames before any data is compressed.</p> </dd> 
<dt>An Input FileGlob string</dt> 
<dd>If $input_filename_or_reference is a string that is delimited by the characters &quot;&lt;&quot; and &quot;&gt;&quot; &quot;zip&quot; will assume that it is an <i>input fileglob string</i>. The input is the list of files that match the fileglob. <p>See File::GlobMapper for more details.</p> </dd>
</dl>
<p>If the $input_filename_or_reference parameter is any other type, &quot;undef&quot; will be returned.</p>
<p>In addition, if $input_filename_or_reference corresponds to a filename from the filesystem, a number of zip file header fields will be populated by default using the following attributes from the input file</p>
<ul> <li>the full filename contained in $input_filename_or_reference</li> <li>the file protection attributes</li> <li>the UID/GID for the file</li> <li>the file timestamps</li>
</ul>
<p>If you do not want to use these defaults they can be overridden by explicitly setting one, or more, of the &quot;Name&quot;, &quot;Time&quot;, &quot;TextFlag&quot;, &quot;ExtAttr&quot;, &quot;exUnixN&quot; and &quot;exTime&quot; options or by setting the &quot;Minimal&quot; parameter.</p>
<p><i>The </i><i>$output_filename_or_reference</i><i> parameter</i></p>
<p>The parameter $output_filename_or_reference is used to control the destination of the compressed data. This parameter can take one of these forms.</p>
<dl> 
<dt>A filename</dt> 
<dd>If the $output_filename_or_reference parameter is a simple scalar, it is assumed to be a filename. This file will be opened for writing and the compressed data will be written to it.</dd> 
<dt>A filehandle</dt> 
<dd>If the $output_filename_or_reference parameter is a filehandle, the compressed data will be written to it. The string '-' can be used as an alias for standard output.</dd> 
<dt>A scalar reference</dt> 
<dd>If $output_filename_or_reference is a scalar reference, the compressed data will be stored in $$output_filename_or_reference.</dd> 
<dt>An Array Reference</dt> 
<dd>If $output_filename_or_reference is an array reference, the compressed data will be pushed onto the array.</dd> 
<dt>An Output FileGlob</dt> 
<dd>If $output_filename_or_reference is a string that is delimited by the characters &quot;&lt;&quot; and &quot;&gt;&quot; &quot;zip&quot; will assume that it is an <i>output fileglob string</i>. The output is the list of files that match the fileglob. <p>When $output_filename_or_reference is an fileglob string, $input_filename_or_reference must also be a fileglob string. Anything else is an error.</p> <p>See File::GlobMapper for more details.</p> </dd>
</dl>
<p>If the $output_filename_or_reference parameter is any other type, &quot;undef&quot; will be returned.</p> <h3>Notes</h3>
<p>When $input_filename_or_reference maps to multiple files/buffers and $output_filename_or_reference is a single file/buffer the input files/buffers will each be stored in $output_filename_or_reference as a distinct entry.</p> <h3>Optional Parameters</h3>
<p>The optional parameters for the one-shot function &quot;zip&quot; are (for the most part) identical to those used with the OO interface defined in the &quot;Constructor Options&quot; section. The exceptions are listed below</p>
<dl> 
<dt>&quot;AutoClose =&gt; 0|1&quot;</dt> 
<dd>This option applies to any input or output data streams to &quot;zip&quot; that are filehandles. <p>If &quot;AutoClose&quot; is specified, and the value is true, it will result in all input and/or output filehandles being closed once &quot;zip&quot; has completed.</p> <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;BinModeIn =&gt; 0|1&quot;</dt> 
<dd>This option is now a no-op. All files will be read in binmode.</dd> 
<dt>&quot;Append =&gt; 0|1&quot;</dt> 
<dd>The behaviour of this option is dependent on the type of output data stream.</dd>
</dl> <ul> <li>A Buffer <p>If &quot;Append&quot; is enabled, all compressed data will be append to the end of the output buffer. Otherwise the output buffer will be cleared before any compressed data is written to it.</p> </li> <li>A Filename <p>If &quot;Append&quot; is enabled, the file will be opened in append mode. Otherwise the contents of the file, if any, will be truncated before any compressed data is written to it.</p> </li> <li>A Filehandle <p>If &quot;Append&quot; is enabled, the filehandle will be positioned to the end of the file via a call to &quot;seek&quot; before any compressed data is written to it. Otherwise the file pointer will not be moved.</p> </li>
</ul> <p>When &quot;Append&quot; is specified, and set to true, it will <i>append</i> all compressed data to the output data stream.</p>
<p>So when the output is a filehandle it will carry out a seek to the eof before writing any compressed data. If the output is a filename, it will be opened for appending. If the output is a buffer, all compressed data will be appended to the existing buffer.</p>
<p>Conversely when &quot;Append&quot; is not specified, or it is present and is set to false, it will operate as follows.</p>
<p>When the output is a filename, it will truncate the contents of the file before writing any compressed data. If the output is a filehandle its position will not be changed. If the output is a buffer, it will be wiped before any compressed data is output.</p>
<p>Defaults to 0.</p> <h3>Oneshot Examples</h3>
<p>Here are a few example that show the capabilities of the module.</p>
<p><i>Streaming</i></p>
<p>This very simple command line example demonstrates the streaming capabilities of the module. The code reads data from STDIN, compresses it, and writes the compressed data to STDOUT.</p>

<pre>    $ echo hello world | perl -MIO::Compress::Zip=zip -e 'zip \*STDIN =&gt; \*STDOUT' &gt;output.zip
</pre>
<p>The special filename &quot;-&quot; can be used as a standin for both &quot;\*STDIN&quot; and &quot;\*STDOUT&quot;, so the above can be rewritten as</p>

<pre>    $ echo hello world | perl -MIO::Compress::Zip=zip -e 'zip &quot;-&quot; =&gt; &quot;-&quot;' &gt;output.zip
</pre>
<p>One problem with creating a zip archive directly from STDIN can be demonstrated by looking at the contents of the zip file, output.zip, that we have just created.</p>

<pre>    $ unzip -l output.zip
    Archive:  output.zip
    Length      Date    Time    Name
    ---------  ---------- -----   ----
        12  2019-08-16 22:21
    ---------                     -------
        12                     1 file
</pre>
<p>The archive member (filename) used is the empty string.</p>
<p>If that doesn't suit your needs, you can explicitly set the filename used in the zip archive by specifying the Name option, like so</p>

<pre>    echo hello world | perl -MIO::Compress::Zip=zip -e 'zip &quot;-&quot; =&gt; &quot;-&quot;, Name =&gt; &quot;hello.txt&quot;' &gt;output.zip
</pre>
<p>Now the contents of the zip file looks like this</p>

<pre>    $ unzip -l output.zip
    Archive:  output.zip
    Length      Date    Time    Name
    ---------  ---------- -----   ----
        12  2019-08-16 22:22   hello.txt
    ---------                     -------
        12                     1 file
</pre>
<p><i>Compressing a file from the filesystem</i></p>
<p>To read the contents of the file &quot;file1.txt&quot; and write the compressed data to the file &quot;file1.txt.zip&quot;.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Zip qw(zip $ZipError) ;
    my $input = &quot;file1.txt&quot;;
    zip $input =&gt; &quot;$input.zip&quot;
        or die &quot;zip failed: $ZipError\n&quot;;
</pre>
<p><i>Reading from a Filehandle and writing to an in-memory buffer</i></p>
<p>To read from an existing Perl filehandle, $input, and write the compressed data to a buffer, $buffer.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Zip qw(zip $ZipError) ;
    use IO::File ;
    my $input = IO::File-&gt;new( &quot;&lt;file1.txt&quot; )
        or die &quot;Cannot open 'file1.txt': $!\n&quot; ;
    my $buffer ;
    zip $input =&gt; \$buffer
        or die &quot;zip failed: $ZipError\n&quot;;
</pre>
<p><i>Compressing multiple files</i></p>
<p>To create a zip file, &quot;output.zip&quot;, that contains the compressed contents of the files &quot;alpha.txt&quot; and &quot;beta.txt&quot;</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Zip qw(zip $ZipError) ;
    zip [ 'alpha.txt', 'beta.txt' ] =&gt; 'output.zip'
        or die &quot;zip failed: $ZipError\n&quot;;
</pre>
<p>Alternatively, rather than having to explicitly name each of the files that you want to compress, you could use a fileglob to select all the &quot;txt&quot; files in the current directory, as follows</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Zip qw(zip $ZipError) ;
    my @files = &lt;*.txt&gt;;
    zip \@files =&gt; 'output.zip'
        or die &quot;zip failed: $ZipError\n&quot;;
</pre>
<p>or more succinctly</p>

<pre>    zip [ &lt;*.txt&gt; ] =&gt; 'output.zip'
        or die &quot;zip failed: $ZipError\n&quot;;
</pre> <h2>OO Interface</h2> <h3>Constructor</h3>
<p>The format of the constructor for &quot;IO::Compress::Zip&quot; is shown below</p>

<pre>    my $z = IO::Compress::Zip-&gt;new( $output [,OPTS] )
        or die &quot;IO::Compress::Zip failed: $ZipError\n&quot;;
</pre>
<p>The constructor takes one mandatory parameter, $output, defined below and zero or more &quot;OPTS&quot;, defined in &quot;Constructor Options&quot;.</p>
<p>It returns an &quot;IO::Compress::Zip&quot; object on success and &quot;undef&quot; on failure. The variable $ZipError will contain an error message on failure.</p>
<p>If you are running Perl 5.005 or better the object, $z, returned from IO::Compress::Zip can be used exactly like an IO::File filehandle. This means that all normal output file operations can be carried out with $z. For example, to write to a compressed file/buffer you can use either of these forms</p>

<pre>    $z-&gt;print(&quot;hello world\n&quot;);
    print $z &quot;hello world\n&quot;;
</pre>
<p>Below is a simple exaple of using the OO interface to create an output file &quot;myfile.zip&quot; and write some data to it.</p>

<pre>    my $filename = &quot;myfile.zip&quot;;
    my $z = IO::Compress::Zip-&gt;new($filename)
        or die &quot;IO::Compress::Zip failed: $ZipError\n&quot;;
    $z-&gt;print(&quot;abcde&quot;);
    $z-&gt;close();
</pre>
<p>See the &quot;Examples&quot; for more.</p>
<p>The mandatory parameter $output is used to control the destination of the compressed data. This parameter can take one of these forms.</p>
<dl> 
<dt>A filename</dt> 
<dd>If the $output parameter is a simple scalar, it is assumed to be a filename. This file will be opened for writing and the compressed data will be written to it.</dd> 
<dt>A filehandle</dt> 
<dd>If the $output parameter is a filehandle, the compressed data will be written to it. The string '-' can be used as an alias for standard output.</dd> 
<dt>A scalar reference</dt> 
<dd>If $output is a scalar reference, the compressed data will be stored in $$output.</dd>
</dl>
<p>If the $output parameter is any other type, &quot;IO::Compress::Zip&quot;::new will return undef.</p> <h3>Constructor Options</h3>
<p>&quot;OPTS&quot; is any combination of zero or more the following options:</p>
<dl> 
<dt>&quot;AutoClose =&gt; 0|1&quot;</dt> 
<dd>This option is only valid when the $output parameter is a filehandle. If specified, and the value is true, it will result in the $output being closed once either the &quot;close&quot; method is called or the &quot;IO::Compress::Zip&quot; object is destroyed. <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;Append =&gt; 0|1&quot;</dt> 
<dd>Opens $output in append mode. <p>The behaviour of this option is dependent on the type of $output.</p> </dd>
</dl> <ul> <li>A Buffer <p>If $output is a buffer and &quot;Append&quot; is enabled, all compressed data will be append to the end of $output. Otherwise $output will be cleared before any data is written to it.</p> </li> <li>A Filename <p>If $output is a filename and &quot;Append&quot; is enabled, the file will be opened in append mode. Otherwise the contents of the file, if any, will be truncated before any compressed data is written to it.</p> </li> <li>A Filehandle <p>If $output is a filehandle, the file pointer will be positioned to the end of the file via a call to &quot;seek&quot; before any compressed data is written to it. Otherwise the file pointer will not be moved.</p> </li>
</ul> <p>This parameter defaults to 0.</p> <p><i>File Naming Options</i></p>
<p>A quick bit of zip file terminology -- A zip archive consists of one or more <i>archive members</i>, where each member has an associated filename, known as the <i>archive member name</i>.</p>
<p>The options listed in this section control how the <i>archive member name</i> (or filename) is stored the zip archive.</p>
<dl> 
<dt>&quot;Name =&gt; $string&quot;</dt> 
<dd>This option is used to explicitly set the <i>archive member name</i> in the zip archive to $string. Most of the time you don't need to make use of this option. By default when adding a filename to the zip archive, the <i>archive member name</i> will match the filename. <p>You should only need to use this option if you want the <i>archive member name</i> to be different from the uncompressed filename or when the input is a filehandle or a buffer.</p> <p>The default behaviour for what <i>archive member name</i> is used when the &quot;Name&quot; option is <i>not</i> specified depends on the form of the $input parameter:</p> </dd>
</dl> <ul> <li>If the $input parameter is a filename, the value of $input will be used for the <i>archive member name</i> .</li> <li>If the $input parameter is not a filename, the <i>archive member name</i> will be an empty string.</li>
</ul> <p>Note that both the &quot;CanonicalName&quot; and &quot;FilterName&quot; options can modify the value used for the <i>archive member name</i>.</p>
<p>Also note that you should set the &quot;Efs&quot; option to true if you are working with UTF8 filenames.</p> <dl> 
<dt>&quot;CanonicalName =&gt; 0|1&quot;</dt> 
<dd>This option controls whether the <i>archive member name</i> is <i>normalized</i> into Unix format before being written to the zip file. <p>It is recommended that you enable this option unless you really need to create a non-standard Zip file.</p> <p>This is what APPNOTE.TXT has to say on what should be stored in the zip filename header field.</p>  <pre>    The name of the file, with optional relative path.
    The path stored should not contain a drive or
    device letter, or a leading slash.  All slashes
    should be forward slashes '/' as opposed to
    backwards slashes '\' for compatibility with Amiga
    and UNIX file systems etc.
    </pre> <p>This option defaults to <b>false</b>.</p> </dd> 
<dt>&quot;FilterName =&gt; sub { ... }&quot;</dt> 
<dd>This option allow the <i>archive member</i> name to be modified before it is written to the zip file. <p>This option takes a parameter that must be a reference to a sub. On entry to the sub the $_ variable will contain the name to be filtered. If no filename is available $_ will contain an empty string.</p> <p>The value of $_ when the sub returns will be used as the <i>archive member name</i>.</p> <p>Note that if &quot;CanonicalName&quot; is enabled, a normalized filename will be passed to the sub.</p> <p>If you use &quot;FilterName&quot; to modify the filename, it is your responsibility to keep the filename in Unix format.</p> <p>Although this option can be used with the OO interface, it is of most use with the one-shot interface. For example, the code below shows how &quot;FilterName&quot; can be used to remove the path component from a series of filenames before they are stored in $zipfile.</p>  <pre>    sub compressTxtFiles
    {
        my $zipfile = shift ;
        my $dir     = shift ;
        zip [ &lt;$dir/*.txt&gt; ] =&gt; $zipfile,
            FilterName =&gt; sub { s[^$dir/][] } ;
    }
    </pre> </dd> 
<dt>&quot;Efs =&gt; 0|1&quot;</dt> 
<dd>This option controls setting of the &quot;Language Encoding Flag&quot; (EFS) in the zip archive. When set, the filename and comment fields for the zip archive MUST be valid UTF-8. <p>If the string used for the filename and/or comment is not valid UTF-8 when this option is true, the script will die with a &quot;wide character&quot; error.</p> <p>Note that this option only works with Perl 5.8.4 or better.</p> <p>This option defaults to <b>false</b>.</p> </dd>
</dl>
<p><i>Overall Zip Archive Structure</i></p>
<dl> 
<dt>&quot;Minimal =&gt; 1|0&quot;</dt> 
<dd>If specified, this option will disable the creation of all extra fields in the zip local and central headers. So the &quot;exTime&quot;, &quot;exUnix2&quot;, &quot;exUnixN&quot;, &quot;ExtraFieldLocal&quot; and &quot;ExtraFieldCentral&quot; options will be ignored. <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;Stream =&gt; 0|1&quot;</dt> 
<dd>This option controls whether the zip file/buffer output is created in streaming mode. <p>Note that when outputting to a file with streaming mode disabled (&quot;Stream&quot; is 0), the output file must be seekable.</p> <p>The default is 1.</p> </dd> 
<dt>&quot;Zip64 =&gt; 0|1&quot;</dt> 
<dd>Create a Zip64 zip file/buffer. This option is used if you want to store files larger than 4 Gig or store more than 64K files in a single zip archive. <p>&quot;Zip64&quot; will be automatically set, as needed, if working with the one-shot interface when the input is either a filename or a scalar reference.</p> <p>If you intend to manipulate the Zip64 zip files created with this module using an external zip/unzip, make sure that it supports Zip64.</p> <p>In particular, if you are using Info-Zip you need to have zip version 3.x or better to update a Zip64 archive and unzip version 6.x to read a zip64 archive.</p> <p>The default is 0.</p> </dd>
</dl>
<p><i>Deflate Compression Options</i></p>
<dl> 
<dt>-Level</dt> 
<dd>Defines the compression level used by zlib. The value should either be a number between 0 and 9 (0 means no compression and 9 is maximum compression), or one of the symbolic constants defined below.  <pre>   Z_NO_COMPRESSION
   Z_BEST_SPEED
   Z_BEST_COMPRESSION
   Z_DEFAULT_COMPRESSION
    </pre> <p>The default is Z_DEFAULT_COMPRESSION.</p> <p>Note, these constants are not imported by &quot;IO::Compress::Zip&quot; by default.</p>  <pre>    use IO::Compress::Zip qw(:strategy);
    use IO::Compress::Zip qw(:constants);
    use IO::Compress::Zip qw(:all);
    </pre> </dd> 
<dt>-Strategy</dt> 
<dd>Defines the strategy used to tune the compression. Use one of the symbolic constants defined below.  <pre>   Z_FILTERED
   Z_HUFFMAN_ONLY
   Z_RLE
   Z_FIXED
   Z_DEFAULT_STRATEGY
    </pre> <p>The default is Z_DEFAULT_STRATEGY.</p> </dd>
</dl>
<p><i>Bzip2 Compression Options</i></p>
<dl> 
<dt>&quot;BlockSize100K =&gt; number&quot;</dt> 
<dd>Specify the number of 100K blocks bzip2 uses during compression. <p>Valid values are from 1 to 9, where 9 is best compression.</p> <p>This option is only valid if the &quot;Method&quot; is ZIP_CM_BZIP2. It is ignored otherwise.</p> <p>The default is 1.</p> </dd> 
<dt>&quot;WorkFactor =&gt; number&quot;</dt> 
<dd>Specifies how much effort bzip2 should take before resorting to a slower fallback compression algorithm. <p>Valid values range from 0 to 250, where 0 means use the default value 30.</p> <p>This option is only valid if the &quot;Method&quot; is ZIP_CM_BZIP2. It is ignored otherwise.</p> <p>The default is 0.</p> </dd>
</dl>
<p><i>Lzma and Xz Compression Options</i></p>
<dl> 
<dt>&quot;Preset =&gt; number&quot;</dt> 
<dd>Used to choose the LZMA compression preset. <p>Valid values are 0-9 and &quot;LZMA_PRESET_DEFAULT&quot;.</p> <p>0 is the fastest compression with the lowest memory usage and the lowest compression.</p> <p>9 is the slowest compression with the highest memory usage but with the best compression.</p> <p>This option is only valid if the &quot;Method&quot; is ZIP_CM_LZMA. It is ignored otherwise.</p> <p>Defaults to &quot;LZMA_PRESET_DEFAULT&quot; (6).</p> </dd> 
<dt>&quot;Extreme =&gt; 0|1&quot;</dt> 
<dd>Makes LZMA compression a lot slower, but a small compression gain. <p>This option is only valid if the &quot;Method&quot; is ZIP_CM_LZMA. It is ignored otherwise.</p> <p>Defaults to 0.</p> </dd>
</dl>
<p><i>Other Options</i></p>
<dl> 
<dt>&quot;Time =&gt; $number&quot;</dt> 
<dd>Sets the last modified time field in the zip header to $number. <p>This field defaults to the time the &quot;IO::Compress::Zip&quot; object was created if this option is not specified and the $input parameter is not a filename.</p> </dd> 
<dt>&quot;ExtAttr =&gt; $attr&quot;</dt> 
<dd>This option controls the &quot;external file attributes&quot; field in the central header of the zip file. This is a 4 byte field. <p>If you are running a Unix derivative this value defaults to</p>  <pre>    0100644 &lt;&lt; 16
    </pre> <p>This should allow read/write access to any files that are extracted from the zip file/buffer`.</p> <p>For all other systems it defaults to 0.</p> </dd> 
<dt>&quot;exTime =&gt; [$atime, $mtime, $ctime]&quot;</dt> 
<dd>This option expects an array reference with exactly three elements: $atime, &quot;mtime&quot; and $ctime. These correspond to the last access time, last modification time and creation time respectively. <p>It uses these values to set the extended timestamp field (ID is &quot;UT&quot;) in the local zip header using the three values, $atime, $mtime, $ctime. In addition it sets the extended timestamp field in the central zip header using $mtime.</p> <p>If any of the three values is &quot;undef&quot; that time value will not be used. So, for example, to set only the $mtime you would use this</p>  <pre>    exTime =&gt; [undef, $mtime, undef]
    </pre> <p>If the &quot;Minimal&quot; option is set to true, this option will be ignored.</p> <p>By default no extended time field is created.</p> </dd> 
<dt>&quot;exUnix2 =&gt; [$uid, $gid]&quot;</dt> 
<dd>This option expects an array reference with exactly two elements: $uid and $gid. These values correspond to the numeric User ID (UID) and Group ID (GID) of the owner of the files respectively. <p>When the &quot;exUnix2&quot; option is present it will trigger the creation of a Unix2 extra field (ID is &quot;Ux&quot;) in the local zip header. This will be populated with $uid and $gid. An empty Unix2 extra field will also be created in the central zip header.</p> <p>Note - The UID &amp; GID are stored as 16-bit integers in the &quot;Ux&quot; field. Use &quot;exUnixN&quot; if your UID or GID are 32-bit.</p> <p>If the &quot;Minimal&quot; option is set to true, this option will be ignored.</p> <p>By default no Unix2 extra field is created.</p> </dd> 
<dt>&quot;exUnixN =&gt; [$uid, $gid]&quot;</dt> 
<dd>This option expects an array reference with exactly two elements: $uid and $gid. These values correspond to the numeric User ID (UID) and Group ID (GID) of the owner of the files respectively. <p>When the &quot;exUnixN&quot; option is present it will trigger the creation of a UnixN extra field (ID is &quot;ux&quot;) in both the local and central zip headers. This will be populated with $uid and $gid. The UID &amp; GID are stored as 32-bit integers.</p> <p>If the &quot;Minimal&quot; option is set to true, this option will be ignored.</p> <p>By default no UnixN extra field is created.</p> </dd> 
<dt>&quot;Comment =&gt; $comment&quot;</dt> 
<dd>Stores the contents of $comment in the Central File Header of the zip file. <p>Set the &quot;Efs&quot; option to true if you want to store a UTF8 comment.</p> <p>By default, no comment field is written to the zip file.</p> </dd> 
<dt>&quot;ZipComment =&gt; $comment&quot;</dt> 
<dd>Stores the contents of $comment in the End of Central Directory record of the zip file. <p>By default, no comment field is written to the zip file.</p> </dd> 
<dt>&quot;Method =&gt; $method&quot;</dt> 
<dd>Controls which compression method is used. At present the compression methods supported are: Store (no compression at all), Deflate, Bzip2, Zstd, Xz and Lzma. <p>The symbols ZIP_CM_STORE, ZIP_CM_DEFLATE, ZIP_CM_BZIP2, ZIP_CM_ZSTD, ZIP_CM_XZ and ZIP_CM_LZMA are used to select the compression method.</p> <p>These constants are not imported by &quot;IO::Compress::Zip&quot; by default.</p>  <pre>    use IO::Compress::Zip qw(:zip_method);
    use IO::Compress::Zip qw(:constants);
    use IO::Compress::Zip qw(:all);
    </pre> <p>Note that to create Bzip2 content, the module &quot;IO::Compress::Bzip2&quot; must be installed. A fatal error will be thrown if you attempt to create Bzip2 content when &quot;IO::Compress::Bzip2&quot; is not available.</p> <p>Note that to create Lzma content, the module &quot;IO::Compress::Lzma&quot; must be installed. A fatal error will be thrown if you attempt to create Lzma content when &quot;IO::Compress::Lzma&quot; is not available.</p> <p>Note that to create Xz content, the module &quot;IO::Compress::Xz&quot; must be installed. A fatal error will be thrown if you attempt to create Xz content when &quot;IO::Compress::Xz&quot; is not available.</p> <p>Note that to create Zstd content, the module &quot;IO::Compress::Zstd&quot; must be installed. A fatal error will be thrown if you attempt to create Zstd content when &quot;IO::Compress::Zstd&quot; is not available.</p> <p>The default method is ZIP_CM_DEFLATE.</p> </dd> 
<dt>&quot;TextFlag =&gt; 0|1&quot;</dt> 
<dd>This parameter controls the setting of a bit in the zip central header. It is used to signal that the data stored in the zip file/buffer is probably text. <p>In one-shot mode this flag will be set to true if the Perl &quot;-T&quot; operator thinks the file contains text.</p> <p>The default is 0.</p> </dd> 
<dt>&quot;ExtraFieldLocal =&gt; $data&quot;</dt> 
 
<dt>&quot;ExtraFieldCentral =&gt; $data&quot;</dt> 
<dd>The &quot;ExtraFieldLocal&quot; option is used to store additional metadata in the local header for the zip file/buffer. The &quot;ExtraFieldCentral&quot; does the same for the matching central header. <p>An extra field consists of zero or more subfields. Each subfield consists of a two byte header followed by the subfield data.</p> <p>The list of subfields can be supplied in any of the following formats</p>  <pre>    ExtraFieldLocal =&gt; [$id1, $data1,
                        $id2, $data2,
                         ...
                       ]
    ExtraFieldLocal =&gt; [ [$id1 =&gt; $data1],
                         [$id2 =&gt; $data2],
                         ...
                       ]
    ExtraFieldLocal =&gt; { $id1 =&gt; $data1,
                         $id2 =&gt; $data2,
                         ...
                       }
    </pre> <p>Where $id1, $id2 are two byte subfield ID's.</p> <p>If you use the hash syntax, you have no control over the order in which the ExtraSubFields are stored, plus you cannot have SubFields with duplicate ID.</p> <p>Alternatively the list of subfields can by supplied as a scalar, thus</p>  <pre>    ExtraField =&gt; $rawdata
    </pre> <p>In this case &quot;IO::Compress::Zip&quot; will check that $rawdata consists of zero or more conformant sub-fields.</p> <p>The Extended Time field (ID &quot;UT&quot;), set using the &quot;exTime&quot; option, and the Unix2 extra field (ID &quot;Ux), set using the &quot;exUnix2&quot; option, are examples of extra fields.</p> <p>If the &quot;Minimal&quot; option is set to true, this option will be ignored.</p> <p>The maximum size of an extra field 65535 bytes.</p> </dd> 
<dt>&quot;Strict =&gt; 0|1&quot;</dt> 
<dd>This is a placeholder option.</dd>
</dl> <h3>Examples</h3>
<p><i>Streaming</i></p>
<p>This very simple command line example demonstrates the streaming capabilities of the module. The code reads data from STDIN or all the files given on the commandline, compresses it, and writes the compressed data to STDOUT.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Zip qw(zip $ZipError) ;
    my $z = IO::Compress::Zip-&gt;new(&quot;-&quot;, Stream =&gt; 1)
        or die &quot;IO::Compress::Zip failed: $ZipError\n&quot;;
    while (&lt;&gt;) {
        $z-&gt;print(&quot;abcde&quot;);
    }
    $z-&gt;close();
</pre>
<p>Note the use of &quot;-&quot; to means &quot;STDOUT&quot;. Alternatively you can use &quot;\*STDOUT&quot;.</p>
<p>One problem with creating a zip archive directly from STDIN can be demonstrated by looking at the contents of the zip file, output.zip, that we have just created (assumg you have redirected it to a file called &quot;output.zip&quot;).</p>

<pre>    $ unzip -l output.zip
    Archive:  output.zip
    Length      Date    Time    Name
    ---------  ---------- -----   ----
        12  2019-08-16 22:21
    ---------                     -------
        12                     1 file
</pre>
<p>The archive member (filename) used is the empty string.</p>
<p>If that doesn't suit your needs, you can explicitly set the filename used in the zip archive by specifying the Name option, like so</p>

<pre>    my $z = IO::Compress::Zip-&gt;new(&quot;-&quot;, Name =&gt; &quot;hello.txt&quot;, Stream =&gt; 1)
</pre>
<p>Now the contents of the zip file looks like this</p>

<pre>    $ unzip -l output.zip
    Archive:  output.zip
    Length      Date    Time    Name
    ---------  ---------- -----   ----
        12  2019-08-16 22:22   hello.txt
    ---------                     -------
        12                     1 file
</pre>
<p><i>Compressing a file from the filesystem</i></p>
<p>To read the contents of the file &quot;file1.txt&quot; and write the compressed data to the file &quot;file1.txt.zip&quot; there are a few options</p>
<p>Start by creating the compression object and opening the input file</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Zip qw(zip $ZipError) ;
    my $input = &quot;file1.txt&quot;;
    my $z = IO::Compress::Zip-&gt;new(&quot;file1.txt.zip&quot;)
        or die &quot;IO::Compress::Zip failed: $ZipError\n&quot;;
    # open the input file
    open my $fh, &quot;&lt;&quot;, &quot;file1.txt&quot;
        or die &quot;Cannot open file1.txt: $!\n&quot;;
    # loop through the input file &amp; write to the compressed file
    while (&lt;$fh&gt;) {
        $z-&gt;print($_);
    }
    # not forgetting to close the compressed file
    $z-&gt;close();
</pre>
<p><i>Compressing multiple files</i></p>
<p>To create a zip file, &quot;output.zip&quot;, that contains the compressed contents of the files &quot;alpha.txt&quot; and &quot;beta.txt&quot;</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Zip qw(zip $ZipError) ;
    my $z = IO::Compress::Zip-&gt;new(&quot;output.zip&quot;, Name =&gt; &quot;alpha.txt&quot;)
        or die &quot;IO::Compress::Zip failed: $ZipError\n&quot;;
    # open the input file
    open my $fh, &quot;&lt;&quot;, &quot;file1.txt&quot;
        or die &quot;Cannot open file1.txt: $!\n&quot;;
    # loop through the input file &amp; write to the compressed file
    while (&lt;$fh&gt;) {
        $z-&gt;print($_);
    }
    # move to next file
    $z-&gt;newStream(Name =&gt; &quot;beta.txt&quot;)
    while (&lt;$fh&gt;) {
        $z-&gt;print($_);
    }
    $z-&gt;close();
</pre> <h2>Methods</h2> <h3>print</h3>
<p>Usage is</p>

<pre>    $z-&gt;print($data)
    print $z $data
</pre>
<p>Compresses and outputs the contents of the $data parameter. This has the same behaviour as the &quot;print&quot; built-in.</p>
<p>Returns true if successful.</p> <h3>printf</h3>
<p>Usage is</p>

<pre>    $z-&gt;printf($format, $data)
    printf $z $format, $data
</pre>
<p>Compresses and outputs the contents of the $data parameter.</p>
<p>Returns true if successful.</p> <h3>syswrite</h3>
<p>Usage is</p>

<pre>    $z-&gt;syswrite $data
    $z-&gt;syswrite $data, $length
    $z-&gt;syswrite $data, $length, $offset
</pre>
<p>Compresses and outputs the contents of the $data parameter.</p>
<p>Returns the number of uncompressed bytes written, or &quot;undef&quot; if unsuccessful.</p> <h3>write</h3>
<p>Usage is</p>

<pre>    $z-&gt;write $data
    $z-&gt;write $data, $length
    $z-&gt;write $data, $length, $offset
</pre>
<p>Compresses and outputs the contents of the $data parameter.</p>
<p>Returns the number of uncompressed bytes written, or &quot;undef&quot; if unsuccessful.</p> <h3>flush</h3>
<p>Usage is</p>

<pre>    $z-&gt;flush;
    $z-&gt;flush($flush_type);
</pre>
<p>Flushes any pending compressed data to the output file/buffer.</p>
<p>This method takes an optional parameter, $flush_type, that controls how the flushing will be carried out. By default the $flush_type used is &quot;Z_FINISH&quot;. Other valid values for $flush_type are &quot;Z_NO_FLUSH&quot;, &quot;Z_SYNC_FLUSH&quot;, &quot;Z_FULL_FLUSH&quot; and &quot;Z_BLOCK&quot;. It is strongly recommended that you only set the &quot;flush_type&quot; parameter if you fully understand the implications of what it does - overuse of &quot;flush&quot; can seriously degrade the level of compression achieved. See the &quot;zlib&quot; documentation for details.</p>
<p>Returns true on success.</p> <h3>tell</h3>
<p>Usage is</p>

<pre>    $z-&gt;tell()
    tell $z
</pre>
<p>Returns the uncompressed file offset.</p> <h3>eof</h3>
<p>Usage is</p>

<pre>    $z-&gt;eof();
    eof($z);
</pre>
<p>Returns true if the &quot;close&quot; method has been called.</p> <h3>seek</h3>
<pre>    $z-&gt;seek($position, $whence);
    seek($z, $position, $whence);
</pre>
<p>Provides a sub-set of the &quot;seek&quot; functionality, with the restriction that it is only legal to seek forward in the output file/buffer. It is a fatal error to attempt to seek backward.</p>
<p>Empty parts of the file/buffer will have NULL (0x00) bytes written to them.</p>
<p>The $whence parameter takes one the usual values, namely SEEK_SET, SEEK_CUR or SEEK_END.</p>
<p>Returns 1 on success, 0 on failure.</p> <h3>binmode</h3>
<p>Usage is</p>

<pre>    $z-&gt;binmode
    binmode $z ;
</pre>
<p>This is a noop provided for completeness.</p> <h3>opened</h3>
<pre>    $z-&gt;opened()
</pre>
<p>Returns true if the object currently refers to a opened file/buffer.</p> <h3>autoflush</h3>
<pre>    my $prev = $z-&gt;autoflush()
    my $prev = $z-&gt;autoflush(EXPR)
</pre>
<p>If the $z object is associated with a file or a filehandle, this method returns the current autoflush setting for the underlying filehandle. If &quot;EXPR&quot; is present, and is non-zero, it will enable flushing after every write/print operation.</p>
<p>If $z is associated with a buffer, this method has no effect and always returns &quot;undef&quot;.</p>
<p><b>Note</b> that the special variable $| <b>cannot</b> be used to set or retrieve the autoflush setting.</p> <h3>input_line_number</h3>
<pre>    $z-&gt;input_line_number()
    $z-&gt;input_line_number(EXPR)
</pre>
<p>This method always returns &quot;undef&quot; when compressing.</p> <h3>fileno</h3>
<pre>    $z-&gt;fileno()
    fileno($z)
</pre>
<p>If the $z object is associated with a file or a filehandle, &quot;fileno&quot; will return the underlying file descriptor. Once the &quot;close&quot; method is called &quot;fileno&quot; will return &quot;undef&quot;.</p>
<p>If the $z object is associated with a buffer, this method will return &quot;undef&quot;.</p> <h3>close</h3>
<pre>    $z-&gt;close() ;
    close $z ;
</pre>
<p>Flushes any pending compressed data and then closes the output file/buffer.</p>
<p>For most versions of Perl this method will be automatically invoked if the IO::Compress::Zip object is destroyed (either explicitly or by the variable with the reference to the object going out of scope). The exceptions are Perl versions 5.005 through 5.00504 and 5.8.0. In these cases, the &quot;close&quot; method will be called automatically, but not until global destruction of all live objects when the program is terminating.</p>
<p>Therefore, if you want your scripts to be able to run on all versions of Perl, you should call &quot;close&quot; explicitly and not rely on automatic closing.</p>
<p>Returns true on success, otherwise 0.</p>
<p>If the &quot;AutoClose&quot; option has been enabled when the IO::Compress::Zip object was created, and the object is associated with a file, the underlying file will also be closed.</p> <h3>newStream([OPTS])</h3>
<p>Usage is</p>

<pre>    $z-&gt;newStream( [OPTS] )
</pre>
<p>Closes the current compressed data stream and starts a new one.</p>
<p>OPTS consists of any of the options that are available when creating the $z object.</p>
<p>See the &quot;Constructor Options&quot; section for more details.</p> <h3>deflateParams</h3>
<p>Usage is</p>

<pre>    $z-&gt;deflateParams
</pre>
<p>TODO</p> <h2>Importing</h2>
<p>A number of symbolic constants are required by some methods in &quot;IO::Compress::Zip&quot;. None are imported by default.</p>
<dl> 
<dt>:all</dt> 
<dd>Imports &quot;zip&quot;, $ZipError and all symbolic constants that can be used by &quot;IO::Compress::Zip&quot;. Same as doing this  <pre>    use IO::Compress::Zip qw(zip $ZipError :constants) ;
    </pre> </dd> 
<dt>:constants</dt> 
<dd>Import all symbolic constants. Same as doing this  <pre>    use IO::Compress::Zip qw(:flush :level :strategy :zip_method) ;
    </pre> </dd> 
<dt>:flush</dt> 
<dd>These symbolic constants are used by the &quot;flush&quot; method.  <pre>    Z_NO_FLUSH
    Z_PARTIAL_FLUSH
    Z_SYNC_FLUSH
    Z_FULL_FLUSH
    Z_FINISH
    Z_BLOCK
    </pre> </dd> 
<dt>:level</dt> 
<dd>These symbolic constants are used by the &quot;Level&quot; option in the constructor.  <pre>    Z_NO_COMPRESSION
    Z_BEST_SPEED
    Z_BEST_COMPRESSION
    Z_DEFAULT_COMPRESSION
    </pre> </dd> 
<dt>:strategy</dt> 
<dd>These symbolic constants are used by the &quot;Strategy&quot; option in the constructor.  <pre>    Z_FILTERED
    Z_HUFFMAN_ONLY
    Z_RLE
    Z_FIXED
    Z_DEFAULT_STRATEGY
    </pre> </dd> 
<dt>:zip_method</dt> 
<dd>These symbolic constants are used by the &quot;Method&quot; option in the constructor.  <pre>    ZIP_CM_STORE
    ZIP_CM_DEFLATE
    ZIP_CM_BZIP2
    </pre> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Apache::GZip Revisited</h3>
<p>See IO::Compress::FAQ</p> <h3>Working with Net::FTP</h3>
<p>See IO::Compress::FAQ</p> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/IO-Compress/issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=IO-Compress&gt;.</p> <h2>SEE ALSO</h2>
<p>Compress::Zlib, IO::Compress::Gzip, IO::Uncompress::Gunzip, IO::Compress::Deflate, IO::Uncompress::Inflate, IO::Compress::RawDeflate, IO::Uncompress::RawInflate, IO::Compress::Bzip2, IO::Uncompress::Bunzip2, IO::Compress::Lzma, IO::Uncompress::UnLzma, IO::Compress::Xz, IO::Uncompress::UnXz, IO::Compress::Lzip, IO::Uncompress::UnLzip, IO::Compress::Lzop, IO::Uncompress::UnLzop, IO::Compress::Lzf, IO::Uncompress::UnLzf, IO::Compress::Zstd, IO::Uncompress::UnZstd, IO::Uncompress::AnyInflate, IO::Uncompress::AnyUncompress</p>
<p>IO::Compress::FAQ</p>
<p>File::GlobMapper, Archive::Zip, Archive::Tar, IO::Zlib</p>
<p>For RFC 1950, 1951 and 1952 see &lt;https://datatracker.ietf.org/doc/html/rfc1950&gt;, &lt;https://datatracker.ietf.org/doc/html/rfc1951&gt; and &lt;https://datatracker.ietf.org/doc/html/rfc1952&gt;</p>
<p>The <i>zlib</i> compression library was written by Jean-loup Gailly &quot;gzip@prep.ai.mit.edu&quot; and Mark Adler &quot;madler@alumni.caltech.edu&quot;.</p>
<p>The primary site for the <i>zlib</i> compression library is &lt;http://www.zlib.org&gt;.</p>
<p>The primary site for the <i>zlib-ng</i> compression library is &lt;https://github.com/zlib-ng/zlib-ng&gt;.</p>
<p>The primary site for gzip is &lt;http://www.gzip.org&gt;.</p> <h2>AUTHOR</h2>
<p>This module was written by Paul Marquess, &quot;pmqs@cpan.org&quot;.</p> <h2>MODIFICATION HISTORY</h2>
<p>See the Changes file.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2005-2026 Paul Marquess. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
