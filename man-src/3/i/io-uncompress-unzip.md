---
title: "IO::Uncompress::Unzip(3)"
name: "io-uncompress-unzip"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-uncompress-unzip/"
description: "IO::Uncompress::Unzip – Read zip files/buffers"
---

<p>IO::Uncompress::Unzip – Read zip files/buffers</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Uncompress::Unzip qw(unzip $UnzipError) ;
    my $status = unzip $input =&gt; $output [,OPTS]
        or die "unzip failed: $UnzipError\n";
    my $z = IO::Uncompress::Unzip-&gt;new( $input [OPTS] )
        or die "unzip failed: $UnzipError\n";
    $status = $z-&gt;read($buffer)
    $status = $z-&gt;read($buffer, $length)
    $status = $z-&gt;read($buffer, $length, $offset)
    $line = $z-&gt;getline()
    $char = $z-&gt;getc()
    $char = $z-&gt;ungetc()
    $char = $z-&gt;opened()
    $status = $z-&gt;inflateSync()
    $data = $z-&gt;trailingData()
    $status = $z-&gt;nextStream()
    $data = $z-&gt;getHeaderInfo()
    $z-&gt;tell()
    $z-&gt;seek($position, $whence)
    $z-&gt;binmode()
    $z-&gt;fileno()
    $z-&gt;eof()
    $z-&gt;close()
    $UnzipError ;
    # IO::File mode
    &lt;$z&gt;
    read($z, $buffer);
    read($z, $buffer, $length);
    read($z, $buffer, $length, $offset);
    tell($z)
    seek($z, $position, $whence)
    binmode($z)
    fileno($z)
    eof($z)
    close($z)</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perl interface that allows the reading of zlib files/buffers.</p>
<p>For writing zip files/buffers, see the companion module IO::Compress::Zip.</p>
<p>The primary purpose of this module is to provide <i>streaming</i> read access to zip files and buffers.</p>
<p>At present the following compression methods are supported by IO::Uncompress::Unzip</p>
<dl> 
<dt>Store (0)</dt> 
 
<dt>Deflate (8)</dt> 
 
<dt>Bzip2 (12)</dt> 
<dd>To read Bzip2 content, the module &quot;IO::Uncompress::Bunzip2&quot; must be installed.</dd> 
<dt>Lzma (14)</dt> 
<dd>To read LZMA content, the module &quot;IO::Uncompress::UnLzma&quot; must be installed.</dd> 
<dt>Xz (95)</dt> 
<dd>To read Xz content, the module &quot;IO::Uncompress::UnXz&quot; must be installed.</dd> 
<dt>Zstandard (93)</dt> 
<dd>To read Zstandard content, the module &quot;IO::Uncompress::UnZstd&quot; must be installed.</dd>
</dl> <h2>Functional Interface</h2>
<p>A top-level function, &quot;unzip&quot;, is provided to carry out &quot;one-shot&quot; uncompression between buffers and/or files. For finer control over the uncompression process, see the &quot;OO Interface&quot; section.</p>

<pre>    use IO::Uncompress::Unzip qw(unzip $UnzipError) ;
    unzip $input_filename_or_reference =&gt; $output_filename_or_reference [,OPTS]
        or die &quot;unzip failed: $UnzipError\n&quot;;
</pre>
<p>The functional interface needs Perl5.005 or better.</p> <h3>unzip $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</h3>
<p>&quot;unzip&quot; expects at least two parameters, $input_filename_or_reference and $output_filename_or_reference and zero or more optional parameters (see &quot;Optional Parameters&quot;)</p>
<p><i>The </i><i>$input_filename_or_reference</i><i> parameter</i></p>
<p>The parameter, $input_filename_or_reference, is used to define the source of the compressed data.</p>
<p>It can take one of the following forms:</p>
<dl> 
<dt>A filename</dt> 
<dd>If the $input_filename_or_reference parameter is a simple scalar, it is assumed to be a filename. This file will be opened for reading and the input data will be read from it.</dd> 
<dt>A filehandle</dt> 
<dd>If the $input_filename_or_reference parameter is a filehandle, the input data will be read from it. The string '-' can be used as an alias for standard input.</dd> 
<dt>A scalar reference</dt> 
<dd>If $input_filename_or_reference is a scalar reference, the input data will be read from $$input_filename_or_reference.</dd> 
<dt>An array reference</dt> 
<dd>If $input_filename_or_reference is an array reference, each element in the array must be a filename. <p>The input data will be read from each file in turn.</p> <p>The complete array will be walked to ensure that it only contains valid filenames before any data is uncompressed.</p> </dd> 
<dt>An Input FileGlob string</dt> 
<dd>If $input_filename_or_reference is a string that is delimited by the characters &quot;&lt;&quot; and &quot;&gt;&quot; &quot;unzip&quot; will assume that it is an <i>input fileglob string</i>. The input is the list of files that match the fileglob. <p>See File::GlobMapper for more details.</p> </dd>
</dl>
<p>If the $input_filename_or_reference parameter is any other type, &quot;undef&quot; will be returned.</p>
<p><i>The </i><i>$output_filename_or_reference</i><i> parameter</i></p>
<p>The parameter $output_filename_or_reference is used to control the destination of the uncompressed data. This parameter can take one of these forms.</p>
<dl> 
<dt>A filename</dt> 
<dd>If the $output_filename_or_reference parameter is a simple scalar, it is assumed to be a filename. This file will be opened for writing and the uncompressed data will be written to it.</dd> 
<dt>A filehandle</dt> 
<dd>If the $output_filename_or_reference parameter is a filehandle, the uncompressed data will be written to it. The string '-' can be used as an alias for standard output.</dd> 
<dt>A scalar reference</dt> 
<dd>If $output_filename_or_reference is a scalar reference, the uncompressed data will be stored in $$output_filename_or_reference.</dd> 
<dt>An Array Reference</dt> 
<dd>If $output_filename_or_reference is an array reference, the uncompressed data will be pushed onto the array.</dd> 
<dt>An Output FileGlob</dt> 
<dd>If $output_filename_or_reference is a string that is delimited by the characters &quot;&lt;&quot; and &quot;&gt;&quot; &quot;unzip&quot; will assume that it is an <i>output fileglob string</i>. The output is the list of files that match the fileglob. <p>When $output_filename_or_reference is an fileglob string, $input_filename_or_reference must also be a fileglob string. Anything else is an error.</p> <p>See File::GlobMapper for more details.</p> </dd>
</dl>
<p>If the $output_filename_or_reference parameter is any other type, &quot;undef&quot; will be returned.</p> <h3>Notes</h3>
<p>When $input_filename_or_reference maps to multiple compressed files/buffers and $output_filename_or_reference is a single file/buffer, after uncompression $output_filename_or_reference will contain a concatenation of all the uncompressed data from each of the input files/buffers.</p> <h3>Optional Parameters</h3>
<p>The optional parameters for the one-shot function &quot;unzip&quot; are (for the most part) identical to those used with the OO interface defined in the &quot;Constructor Options&quot; section. The exceptions are listed below</p>
<dl> 
<dt>&quot;AutoClose =&gt; 0|1&quot;</dt> 
<dd>This option applies to any input or output data streams to &quot;unzip&quot; that are filehandles. <p>If &quot;AutoClose&quot; is specified, and the value is true, it will result in all input and/or output filehandles being closed once &quot;unzip&quot; has completed.</p> <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;BinModeOut =&gt; 0|1&quot;</dt> 
<dd>This option is now a no-op. All files will be written in binmode.</dd> 
<dt>&quot;Append =&gt; 0|1&quot;</dt> 
<dd>The behaviour of this option is dependent on the type of output data stream.</dd>
</dl> <ul> <li>A Buffer <p>If &quot;Append&quot; is enabled, all uncompressed data will be append to the end of the output buffer. Otherwise the output buffer will be cleared before any uncompressed data is written to it.</p> </li> <li>A Filename <p>If &quot;Append&quot; is enabled, the file will be opened in append mode. Otherwise the contents of the file, if any, will be truncated before any uncompressed data is written to it.</p> </li> <li>A Filehandle <p>If &quot;Append&quot; is enabled, the filehandle will be positioned to the end of the file via a call to &quot;seek&quot; before any uncompressed data is written to it. Otherwise the file pointer will not be moved.</p> </li>
</ul> <p>When &quot;Append&quot; is specified, and set to true, it will <i>append</i> all uncompressed data to the output data stream.</p>
<p>So when the output is a filehandle it will carry out a seek to the eof before writing any uncompressed data. If the output is a filename, it will be opened for appending. If the output is a buffer, all uncompressed data will be appended to the existing buffer.</p>
<p>Conversely when &quot;Append&quot; is not specified, or it is present and is set to false, it will operate as follows.</p>
<p>When the output is a filename, it will truncate the contents of the file before writing any uncompressed data. If the output is a filehandle its position will not be changed. If the output is a buffer, it will be wiped before any uncompressed data is output.</p>
<p>Defaults to 0.</p> <dl> 
<dt>&quot;MultiStream =&gt; 0|1&quot;</dt> 
<dd>If the input file/buffer contains multiple compressed data streams, this option will uncompress the whole lot as a single data stream. <p>Defaults to 0.</p> </dd> 
<dt>&quot;TrailingData =&gt; $scalar&quot;</dt> 
<dd>Returns the data, if any, that is present immediately after the compressed data stream once uncompression is complete. <p>This option can be used when there is useful information immediately following the compressed data stream, and you don't know the length of the compressed data stream.</p> <p>If the input is a buffer, &quot;trailingData&quot; will return everything from the end of the compressed data stream to the end of the buffer.</p> <p>If the input is a filehandle, &quot;trailingData&quot; will return the data that is left in the filehandle input buffer once the end of the compressed data stream has been reached. You can then use the filehandle to read the rest of the input file.</p> <p>Don't bother using &quot;trailingData&quot; if the input is a filename.</p> <p>If you know the length of the compressed data stream before you start uncompressing, you can avoid having to use &quot;trailingData&quot; by setting the &quot;InputLength&quot; option.</p> </dd>
</dl> <h3>OneShot Examples</h3>
<p>Say you have a zip file, &quot;file1.zip&quot;, that only contains a single member, you can read it and write the uncompressed data to the file &quot;file1.txt&quot; like this.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Uncompress::Unzip qw(unzip $UnzipError) ;
    my $input = &quot;file1.zip&quot;;
    my $output = &quot;file1.txt&quot;;
    unzip $input =&gt; $output
        or die &quot;unzip failed: $UnzipError\n&quot;;
</pre>
<p>If you have a zip file that contains multiple members and want to read a specific member from the file, say &quot;data1&quot;, use the &quot;Name&quot; option</p>

<pre>    use strict ;
    use warnings ;
    use IO::Uncompress::Unzip qw(unzip $UnzipError) ;
    my $input = &quot;file1.zip&quot;;
    my $output = &quot;file1.txt&quot;;
    unzip $input =&gt; $output, Name =&gt; &quot;data1&quot;
        or die &quot;unzip failed: $UnzipError\n&quot;;
</pre>
<p>Alternatively, if you want to read the &quot;data1&quot; member into memory, use a scalar reference for the &quot;output&quot; parameter.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Uncompress::Unzip qw(unzip $UnzipError) ;
    my $input = &quot;file1.zip&quot;;
    my $output ;
    unzip $input =&gt; \$output, Name =&gt; &quot;data1&quot;
        or die &quot;unzip failed: $UnzipError\n&quot;;
    # $output now contains the uncompressed data
</pre>
<p>To read from an existing Perl filehandle, $input, and write the uncompressed data to a buffer, $buffer.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Uncompress::Unzip qw(unzip $UnzipError) ;
    use IO::File ;
    my $input = IO::File-&gt;new( &quot;&lt;file1.zip&quot; )
        or die &quot;Cannot open 'file1.zip': $!\n&quot; ;
    my $buffer ;
    unzip $input =&gt; \$buffer
        or die &quot;unzip failed: $UnzipError\n&quot;;
</pre> <h2>OO Interface</h2> <h3>Constructor</h3>
<p>The format of the constructor for IO::Uncompress::Unzip is shown below</p>

<pre>    my $z = IO::Uncompress::Unzip-&gt;new( $input [OPTS] )
        or die &quot;IO::Uncompress::Unzip failed: $UnzipError\n&quot;;
</pre>
<p>The constructor takes one mandatory parameter, $input, defined below, and zero or more &quot;OPTS&quot;, defined in &quot;Constructor Options&quot;.</p>
<p>Returns an &quot;IO::Uncompress::Unzip&quot; object on success and undef on failure. The variable $UnzipError will contain an error message on failure.</p>
<p>If you are running Perl 5.005 or better the object, $z, returned from IO::Uncompress::Unzip can be used exactly like an IO::File filehandle. This means that all normal input file operations can be carried out with $z. For example, to read a line from a compressed file/buffer you can use either of these forms</p>

<pre>    $line = $z-&gt;getline();
    $line = &lt;$z&gt;;
</pre>
<p>Below is a simple exaple of using the OO interface to read the compressed file &quot;myfile.zip&quot; and write its contents to stdout.</p>

<pre>    my $filename = &quot;myfile.zip&quot;;
    my $z = IO::Uncompress::Unzip-&gt;new($filename)
        or die &quot;IO::Uncompress::Unzip failed: $UnzipError\n&quot;;
    while (&lt;$z&gt;) {
        print $_;
    }
    $z-&gt;close();
</pre>
<p>See &quot;EXAMPLES&quot; for further examples</p>
<p>The mandatory parameter $input is used to determine the source of the compressed data. This parameter can take one of three forms.</p>
<dl> 
<dt>A filename</dt> 
<dd>If the $input parameter is a scalar, it is assumed to be a filename. This file will be opened for reading and the compressed data will be read from it.</dd> 
<dt>A filehandle</dt> 
<dd>If the $input parameter is a filehandle, the compressed data will be read from it. The string '-' can be used as an alias for standard input.</dd> 
<dt>A scalar reference</dt> 
<dd>If $input is a scalar reference, the compressed data will be read from $$input.</dd>
</dl> <h3>Constructor Options</h3>
<p>The option names defined below are case insensitive and can be optionally prefixed by a '-'. So all of the following are valid</p>

<pre>    -AutoClose
    -autoclose
    AUTOCLOSE
    autoclose
</pre>
<p>OPTS is a combination of the following options:</p>
<dl> 
<dt>&quot;Name =&gt; &quot;membername&quot;&quot;</dt> 
<dd>Open &quot;membername&quot; from the zip file for reading.</dd> 
<dt>&quot;Efs =&gt; 0| 1&quot;</dt> 
<dd>When this option is set to true AND the zip archive being read has the &quot;Language Encoding Flag&quot; (EFS) set, the member name is assumed to be encoded in UTF-8. <p>If the member name in the zip archive is not valid UTF-8 when this optionn is true, the script will die with an error message.</p> <p>Note that this option only works with Perl 5.8.4 or better.</p> <p>This option defaults to <b>false</b>.</p> </dd> 
<dt>&quot;AutoClose =&gt; 0|1&quot;</dt> 
<dd>This option is only valid when the $input parameter is a filehandle. If specified, and the value is true, it will result in the file being closed once either the &quot;close&quot; method is called or the IO::Uncompress::Unzip object is destroyed. <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;MultiStream =&gt; 0|1&quot;</dt> 
<dd>Treats the complete zip file/buffer as a single compressed data stream. When reading in multi-stream mode each member of the zip file/buffer will be uncompressed in turn until the end of the file/buffer is encountered. <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;Prime =&gt; $string&quot;</dt> 
<dd>This option will uncompress the contents of $string before processing the input file/buffer. <p>This option can be useful when the compressed data is embedded in another file/data structure and it is not possible to work out where the compressed data begins without having to read the first few bytes. If this is the case, the uncompression can be <i>primed</i> with these bytes using this option.</p> </dd> 
<dt>&quot;Transparent =&gt; 0|1&quot;</dt> 
<dd>If this option is set and the input file/buffer is not compressed data, the module will allow reading of it anyway. <p>In addition, if the input file/buffer does contain compressed data and there is non-compressed data immediately following it, setting this option will make this module treat the whole file/buffer as a single data stream.</p> <p>This option defaults to 1.</p> </dd> 
<dt>&quot;BlockSize =&gt; $num&quot;</dt> 
<dd>When reading the compressed input data, IO::Uncompress::Unzip will read it in blocks of $num bytes. <p>This option defaults to 4096.</p> </dd> 
<dt>&quot;InputLength =&gt; $size&quot;</dt> 
<dd>When present this option will limit the number of compressed bytes read from the input file/buffer to $size. This option can be used in the situation where there is useful data directly after the compressed data stream and you know beforehand the exact length of the compressed data stream. <p>This option is mostly used when reading from a filehandle, in which case the file pointer will be left pointing to the first byte directly after the compressed data stream.</p> <p>This option defaults to off.</p> </dd> 
<dt>&quot;Append =&gt; 0|1&quot;</dt> 
<dd>This option controls what the &quot;read&quot; method does with uncompressed data. <p>If set to 1, all uncompressed data will be appended to the output parameter of the &quot;read&quot; method.</p> <p>If set to 0, the contents of the output parameter of the &quot;read&quot; method will be overwritten by the uncompressed data.</p> <p>Defaults to 0.</p> </dd> 
<dt>&quot;Strict =&gt; 0|1&quot;</dt> 
<dd>This option controls whether the extra checks defined below are used when carrying out the decompression. When Strict is on, the extra tests are carried out, when Strict is off they are not. <p>The default for this option is off.</p> </dd>
</dl> <h2>Methods</h2> <h3>read</h3>
<p>Usage is</p>

<pre>    $status = $z-&gt;read($buffer)
</pre>
<p>Reads a block of compressed data (the size of the compressed block is determined by the &quot;Buffer&quot; option in the constructor), uncompresses it and writes any uncompressed data into $buffer. If the &quot;Append&quot; parameter is set in the constructor, the uncompressed data will be appended to the $buffer parameter. Otherwise $buffer will be overwritten.</p>
<p>Returns the number of uncompressed bytes written to $buffer, zero if eof or a negative number on error.</p> <h3>read</h3>
<p>Usage is</p>

<pre>    $status = $z-&gt;read($buffer, $length)
    $status = $z-&gt;read($buffer, $length, $offset)
    $status = read($z, $buffer, $length)
    $status = read($z, $buffer, $length, $offset)
</pre>
<p>Attempt to read $length bytes of uncompressed data into $buffer.</p>
<p>The main difference between this form of the &quot;read&quot; method and the previous one, is that this one will attempt to return <i>exactly</i> $length bytes. The only circumstances that this function will not is if end-of-file or an IO error is encountered.</p>
<p>Returns the number of uncompressed bytes written to $buffer, zero if eof or a negative number on error.</p> <h3>getline</h3>
<p>Usage is</p>

<pre>    $line = $z-&gt;getline()
    $line = &lt;$z&gt;
</pre>
<p>Reads a single line.</p>
<p>This method fully supports the use of the variable $/ (or $INPUT_RECORD_SEPARATOR or $RS when &quot;English&quot; is in use) to determine what constitutes an end of line. Paragraph mode, record mode and file slurp mode are all supported.</p> <h3>getc</h3>
<p>Usage is</p>

<pre>    $char = $z-&gt;getc()
</pre>
<p>Read a single character.</p> <h3>ungetc</h3>
<p>Usage is</p>

<pre>    $char = $z-&gt;ungetc($string)
</pre> <h3>inflateSync</h3>
<p>Usage is</p>

<pre>    $status = $z-&gt;inflateSync()
</pre>
<p>TODO</p> <h3>getHeaderInfo</h3>
<p>Usage is</p>

<pre>    $hdr  = $z-&gt;getHeaderInfo();
    @hdrs = $z-&gt;getHeaderInfo();
</pre>
<p>This method returns either a hash reference (in scalar context) or a list or hash references (in array context) that contains information about each of the header fields in the compressed data stream(s).</p> <h3>tell</h3>
<p>Usage is</p>

<pre>    $z-&gt;tell()
    tell $z
</pre>
<p>Returns the uncompressed file offset.</p> <h3>eof</h3>
<p>Usage is</p>

<pre>    $z-&gt;eof();
    eof($z);
</pre>
<p>Returns true if the end of the compressed input stream has been reached.</p> <h3>seek</h3>
<pre>    $z-&gt;seek($position, $whence);
    seek($z, $position, $whence);
</pre>
<p>Provides a sub-set of the &quot;seek&quot; functionality, with the restriction that it is only legal to seek forward in the input file/buffer. It is a fatal error to attempt to seek backward.</p>
<p>Note that the implementation of &quot;seek&quot; in this module does not provide true random access to a compressed file/buffer. It works by uncompressing data from the current offset in the file/buffer until it reaches the uncompressed offset specified in the parameters to &quot;seek&quot;. For very small files this may be acceptable behaviour. For large files it may cause an unacceptable delay.</p>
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
<p>Returns the current uncompressed line number. If &quot;EXPR&quot; is present it has the effect of setting the line number. Note that setting the line number does not change the current position within the file/buffer being read.</p>
<p>The contents of $/ are used to determine what constitutes a line terminator.</p> <h3>fileno</h3>
<pre>    $z-&gt;fileno()
    fileno($z)
</pre>
<p>If the $z object is associated with a file or a filehandle, &quot;fileno&quot; will return the underlying file descriptor. Once the &quot;close&quot; method is called &quot;fileno&quot; will return &quot;undef&quot;.</p>
<p>If the $z object is associated with a buffer, this method will return &quot;undef&quot;.</p> <h3>close</h3>
<pre>    $z-&gt;close() ;
    close $z ;
</pre>
<p>Closes the output file/buffer.</p>
<p>For most versions of Perl this method will be automatically invoked if the IO::Uncompress::Unzip object is destroyed (either explicitly or by the variable with the reference to the object going out of scope). The exceptions are Perl versions 5.005 through 5.00504 and 5.8.0. In these cases, the &quot;close&quot; method will be called automatically, but not until global destruction of all live objects when the program is terminating.</p>
<p>Therefore, if you want your scripts to be able to run on all versions of Perl, you should call &quot;close&quot; explicitly and not rely on automatic closing.</p>
<p>Returns true on success, otherwise 0.</p>
<p>If the &quot;AutoClose&quot; option has been enabled when the IO::Uncompress::Unzip object was created, and the object is associated with a file, the underlying file will also be closed.</p> <h3>nextStream</h3>
<p>Usage is</p>

<pre>    my $status = $z-&gt;nextStream();
</pre>
<p>Skips to the next compressed data stream in the input file/buffer. If a new compressed data stream is found, the eof marker will be cleared and $. will be reset to 0.</p>
<p>If trailing data is present immediately after the zip archive and the &quot;Transparent&quot; option is enabled, this method will consider that trailing data to be another member of the zip archive.</p>
<p>Returns 1 if a new stream was found, 0 if none was found, and -1 if an error was encountered.</p> <h3>trailingData</h3>
<p>Usage is</p>

<pre>    my $data = $z-&gt;trailingData();
</pre>
<p>Returns the data, if any, that is present immediately after the compressed data stream once uncompression is complete. It only makes sense to call this method once the end of the compressed data stream has been encountered.</p>
<p>This option can be used when there is useful information immediately following the compressed data stream, and you don't know the length of the compressed data stream.</p>
<p>If the input is a buffer, &quot;trailingData&quot; will return everything from the end of the compressed data stream to the end of the buffer.</p>
<p>If the input is a filehandle, &quot;trailingData&quot; will return the data that is left in the filehandle input buffer once the end of the compressed data stream has been reached. You can then use the filehandle to read the rest of the input file.</p>
<p>Don't bother using &quot;trailingData&quot; if the input is a filename.</p>
<p>If you know the length of the compressed data stream before you start uncompressing, you can avoid having to use &quot;trailingData&quot; by setting the &quot;InputLength&quot; option in the constructor.</p> <h2>Importing</h2>
<p>No symbolic constants are required by IO::Uncompress::Unzip at present.</p>
<dl> 
<dt>:all</dt> 
<dd>Imports &quot;unzip&quot; and $UnzipError. Same as doing this  <pre>    use IO::Uncompress::Unzip qw(unzip $UnzipError) ;
    </pre> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Simple Read</h3>
<p>Say you have a zip file, &quot;file1.zip&quot;, that only contains a single member, you can read it and write the uncompressed data to the file &quot;file1.txt&quot; like this.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Uncompress::Unzip qw(unzip $UnzipError) ;
    my $filename = &quot;file1.zip&quot;;
    my $z = IO::Uncompress::Unzip-&gt;new($filename)
        or die &quot;IO::Uncompress::Unzip failed: $UnzipError\n&quot;;
    open my $out, &quot;&gt;&quot;, &quot;file1.txt&quot;;
    while (&lt;$z&gt;) {
        print $out $_;
    }
    $z-&gt;close();
</pre>
<p>If you have a zip file that contains multiple members and want to read a specific member from the file, say &quot;data1&quot;, use the &quot;Name&quot; option when constructing the</p>

<pre>    use strict ;
    use warnings ;
    use IO::Uncompress::Unzip qw(unzip $UnzipError) ;
    my $filename = &quot;file1.zip&quot;;
    my $z = IO::Uncompress::Unzip-&gt;new($filename, Name =&gt; &quot;data1&quot;)
        or die &quot;IO::Uncompress::Unzip failed: $UnzipError\n&quot;;
</pre> <h3>Walking through a zip file</h3>
<p>The code below can be used to traverse a zip file, one compressed data stream at a time.</p>

<pre>    use IO::Uncompress::Unzip qw($UnzipError);
    my $zipfile = &quot;somefile.zip&quot;;
    my $u = IO::Uncompress::Unzip-&gt;new( $zipfile )
        or die &quot;Cannot open $zipfile: $UnzipError&quot;;
    my $status;
    for ($status = 1; $status &gt; 0; $status = $u-&gt;nextStream())
    {
        my $name = $u-&gt;getHeaderInfo()-&gt;{Name};
        warn &quot;Processing member $name\n&quot; ;
        my $buff;
        while (($status = $u-&gt;read($buff)) &gt; 0) {
            # Do something here
        }
        last if $status &lt; 0;
    }
    die &quot;Error processing $zipfile: $!\n&quot;
        if $status &lt; 0 ;
</pre>
<p>Each individual compressed data stream is read until the logical end-of-file is reached. Then &quot;nextStream&quot; is called. This will skip to the start of the next compressed data stream and clear the end-of-file flag.</p>
<p>It is also worth noting that &quot;nextStream&quot; can be called at any time -- you don't have to wait until you have exhausted a compressed data stream before skipping to the next one.</p> <h3>Unzipping a complete zip file to disk</h3>
<p>Daniel S. Sterling has written a script that uses &quot;IO::Uncompress::UnZip&quot; to read a zip file and unzip its contents to disk.</p>
<p>The script is available from &lt;https://gist.github.com/eqhmcow/5389877&gt;</p> <h3>Working with Net::FTP</h3>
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
