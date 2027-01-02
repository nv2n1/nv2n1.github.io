---
title: "IO::Compress::Xz(3)"
name: "io-compress-xz"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-compress-xz/"
description: "IO::Compress::Xz – Write xz files/buffers"
---

<p>IO::Compress::Xz – Write xz files/buffers</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Compress::Xz qw(xz $XzError) ;
    my $status = xz $input =&gt; $output [,OPTS]
        or die "xz failed: $XzError\n";
    my $z = IO::Compress::Xz-&gt;new( $output [,OPTS] )
        or die "xz failed: $XzError\n";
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
    $z-&gt;close() ;
    $XzError ;
    # IO::File mode
    print $z $string;
    printf $z $format, $string;
    tell $z
    eof $z
    seek $z, $position, $whence
    binmode $z
    fileno $z
    close $z ;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perl interface that allows writing xz compressed data to files or buffer.</p>
<p>For reading xz files/buffers, see the companion module IO::Uncompress::UnXz.</p> <h2>Functional Interface</h2>
<p>A top-level function, &quot;xz&quot;, is provided to carry out &quot;one-shot&quot; compression between buffers and/or files. For finer control over the compression process, see the &quot;OO Interface&quot; section.</p>

<pre>    use IO::Compress::Xz qw(xz $XzError) ;
    xz $input_filename_or_reference =&gt; $output_filename_or_reference [,OPTS]
        or die &quot;xz failed: $XzError\n&quot;;
</pre>
<p>The functional interface needs Perl5.005 or better.</p> <h3>xz $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</h3>
<p>&quot;xz&quot; expects at least two parameters, $input_filename_or_reference and $output_filename_or_reference and zero or more optional parameters (see &quot;Optional Parameters&quot;)</p>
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
<dd>If $input_filename_or_reference is a string that is delimited by the characters &quot;&lt;&quot; and &quot;&gt;&quot; &quot;xz&quot; will assume that it is an <i>input fileglob string</i>. The input is the list of files that match the fileglob. <p>See File::GlobMapper for more details.</p> </dd>
</dl>
<p>If the $input_filename_or_reference parameter is any other type, &quot;undef&quot; will be returned.</p>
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
<dd>If $output_filename_or_reference is a string that is delimited by the characters &quot;&lt;&quot; and &quot;&gt;&quot; &quot;xz&quot; will assume that it is an <i>output fileglob string</i>. The output is the list of files that match the fileglob. <p>When $output_filename_or_reference is an fileglob string, $input_filename_or_reference must also be a fileglob string. Anything else is an error.</p> <p>See File::GlobMapper for more details.</p> </dd>
</dl>
<p>If the $output_filename_or_reference parameter is any other type, &quot;undef&quot; will be returned.</p> <h3>Notes</h3>
<p>When $input_filename_or_reference maps to multiple files/buffers and $output_filename_or_reference is a single file/buffer the input files/buffers will be stored in $output_filename_or_reference as a concatenated series of compressed data streams.</p> <h3>Optional Parameters</h3>
<p>The optional parameters for the one-shot function &quot;xz&quot; are (for the most part) identical to those used with the OO interface defined in the &quot;Constructor Options&quot; section. The exceptions are listed below</p>
<dl> 
<dt>&quot;AutoClose =&gt; 0|1&quot;</dt> 
<dd>This option applies to any input or output data streams to &quot;xz&quot; that are filehandles. <p>If &quot;AutoClose&quot; is specified, and the value is true, it will result in all input and/or output filehandles being closed once &quot;xz&quot; has completed.</p> <p>This parameter defaults to 0.</p> </dd> 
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

<pre>    $ echo hello world | perl -MIO::Compress::Xz=xz -e 'xz \*STDIN =&gt; \*STDOUT' &gt;output.xz
</pre>
<p>The special filename &quot;-&quot; can be used as a standin for both &quot;\*STDIN&quot; and &quot;\*STDOUT&quot;, so the above can be rewritten as</p>

<pre>    $ echo hello world | perl -MIO::Compress::Xz=xz -e 'xz &quot;-&quot; =&gt; &quot;-&quot;' &gt;output.xz
</pre>
<p><i>Compressing a file from the filesystem</i></p>
<p>To read the contents of the file &quot;file1.txt&quot; and write the compressed data to the file &quot;file1.txt.xz&quot;.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Xz qw(xz $XzError) ;
    my $input = &quot;file1.txt&quot;;
    xz $input =&gt; &quot;$input.xz&quot;
        or die &quot;xz failed: $XzError\n&quot;;
</pre>
<p><i>Reading from a Filehandle and writing to an in-memory buffer</i></p>
<p>To read from an existing Perl filehandle, $input, and write the compressed data to a buffer, $buffer.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Xz qw(xz $XzError) ;
    use IO::File ;
    my $input = IO::File-&gt;new( &quot;&lt;file1.txt&quot; )
        or die &quot;Cannot open 'file1.txt': $!\n&quot; ;
    my $buffer ;
    xz $input =&gt; \$buffer
        or die &quot;xz failed: $XzError\n&quot;;
</pre>
<p><i>Compressing multiple files</i></p>
<p>To compress all files in the directory &quot;/my/home&quot; that match &quot;*.txt&quot; and store the compressed data in the same directory</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Xz qw(xz $XzError) ;
    xz '&lt;/my/home/*.txt&gt;' =&gt; '&lt;*.xz&gt;'
        or die &quot;xz failed: $XzError\n&quot;;
</pre>
<p>and if you want to compress each file one at a time, this will do the trick</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Xz qw(xz $XzError) ;
    for my $input ( glob &quot;/my/home/*.txt&quot; )
    {
        my $output = &quot;$input.xz&quot; ;
        xz $input =&gt; $output
            or die &quot;Error compressing '$input': $XzError\n&quot;;
    }
</pre> <h2>OO Interface</h2> <h3>Constructor</h3>
<p>The format of the constructor for &quot;IO::Compress::Xz&quot; is shown below</p>

<pre>    my $z = IO::Compress::Xz-&gt;new( $output [,OPTS] )
        or die &quot;IO::Compress::Xz failed: $XzError\n&quot;;
</pre>
<p>The constructor takes one mandatory parameter, $output, defined below and zero or more &quot;OPTS&quot;, defined in &quot;Constructor Options&quot;.</p>
<p>It returns an &quot;IO::Compress::Xz&quot; object on success and &quot;undef&quot; on failure. The variable $XzError will contain an error message on failure.</p>
<p>If you are running Perl 5.005 or better the object, $z, returned from IO::Compress::Xz can be used exactly like an IO::File filehandle. This means that all normal output file operations can be carried out with $z. For example, to write to a compressed file/buffer you can use either of these forms</p>

<pre>    $z-&gt;print(&quot;hello world\n&quot;);
    print $z &quot;hello world\n&quot;;
</pre>
<p>Below is a simple exaple of using the OO interface to create an output file &quot;myfile.xz&quot; and write some data to it.</p>

<pre>    my $filename = &quot;myfile.xz&quot;;
    my $z = IO::Compress::Xz-&gt;new($filename)
        or die &quot;IO::Compress::Xz failed: $XzError\n&quot;;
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
<p>If the $output parameter is any other type, &quot;IO::Compress::Xz&quot;::new will return undef.</p> <h3>Constructor Options</h3>
<p>&quot;OPTS&quot; is any combination of zero or more the following options:</p>
<dl> 
<dt>&quot;AutoClose =&gt; 0|1&quot;</dt> 
<dd>This option is only valid when the $output parameter is a filehandle. If specified, and the value is true, it will result in the $output being closed once either the &quot;close&quot; method is called or the &quot;IO::Compress::Xz&quot; object is destroyed. <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;Append =&gt; 0|1&quot;</dt> 
<dd>Opens $output in append mode. <p>The behaviour of this option is dependent on the type of $output.</p> </dd>
</dl> <ul> <li>A Buffer <p>If $output is a buffer and &quot;Append&quot; is enabled, all compressed data will be append to the end of $output. Otherwise $output will be cleared before any data is written to it.</p> </li> <li>A Filename <p>If $output is a filename and &quot;Append&quot; is enabled, the file will be opened in append mode. Otherwise the contents of the file, if any, will be truncated before any compressed data is written to it.</p> </li> <li>A Filehandle <p>If $output is a filehandle, the file pointer will be positioned to the end of the file via a call to &quot;seek&quot; before any compressed data is written to it. Otherwise the file pointer will not be moved.</p> </li>
</ul> <p>This parameter defaults to 0.</p> <dl> 
<dt>&quot;Preset =&gt; $preset&quot;</dt> 
<dd>Used to choose the compression preset. <p>Valid values are 0-9 and &quot;LZMA_PRESET_DEFAULT&quot;.</p> <p>0 is the fastest compression with the lowest memory usage and the lowest compression.</p> <p>9 is the slowest compression with the highest memory usage but with the best compression.</p> <p>Defaults to &quot;LZMA_PRESET_DEFAULT&quot; (6).</p> </dd> 
<dt>&quot;Extreme =&gt; 0|1&quot;</dt> 
<dd>Makes the compression a lot slower, but a small compression gain. <p>Defaults to 0.</p> </dd> 
<dt>&quot;Check =&gt; $check&quot;</dt> 
<dd>Used to specify the integrrity check used in the xz data stream. Valid values are &quot;LZMA_CHECK_NONE&quot;, &quot;LZMA_CHECK_CRC32&quot;, &quot;LZMA_CHECK_CRC64&quot;, &quot;LZMA_CHECK_SHA256&quot;. <p>Defaults to &quot;LZMA_CHECK_CRC32&quot;.</p> </dd> 
<dt>&quot;Strict =&gt; 0|1&quot;</dt> 
<dd>This is a placeholder option.</dd>
</dl> <h3>Examples</h3>
<p><i>Streaming</i></p>
<p>This very simple command line example demonstrates the streaming capabilities of the module. The code reads data from STDIN or all the files given on the commandline, compresses it, and writes the compressed data to STDOUT.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Xz qw(xz $XzError) ;
    my $z = IO::Compress::Xz-&gt;new(&quot;-&quot;, Stream =&gt; 1)
        or die &quot;IO::Compress::Xz failed: $XzError\n&quot;;
    while (&lt;&gt;) {
        $z-&gt;print(&quot;abcde&quot;);
    }
    $z-&gt;close();
</pre>
<p>Note the use of &quot;-&quot; to means &quot;STDOUT&quot;. Alternatively you can use &quot;\*STDOUT&quot;.</p>
<p><i>Compressing a file from the filesystem</i></p>
<p>To read the contents of the file &quot;file1.txt&quot; and write the compressed data to the file &quot;file1.txt.xz&quot; there are a few options</p>
<p>Start by creating the compression object and opening the input file</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Xz qw(xz $XzError) ;
    my $input = &quot;file1.txt&quot;;
    my $z = IO::Compress::Xz-&gt;new(&quot;file1.txt.xz&quot;)
        or die &quot;IO::Compress::Xz failed: $XzError\n&quot;;
    # open the input file
    open my $fh, &quot;&lt;&quot;, &quot;file1.txt&quot;
        or die &quot;Cannot open file1.txt: $!\n&quot;;
    # loop through the input file &amp; write to the compressed file
    while (&lt;$fh&gt;) {
        $z-&gt;print($_);
    }
    # not forgetting to close the compressed file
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
</pre>
<p>Flushes any pending compressed data to the output file/buffer.</p>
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
<p>For most versions of Perl this method will be automatically invoked if the IO::Compress::Xz object is destroyed (either explicitly or by the variable with the reference to the object going out of scope). The exceptions are Perl versions 5.005 through 5.00504 and 5.8.0. In these cases, the &quot;close&quot; method will be called automatically, but not until global destruction of all live objects when the program is terminating.</p>
<p>Therefore, if you want your scripts to be able to run on all versions of Perl, you should call &quot;close&quot; explicitly and not rely on automatic closing.</p>
<p>Returns true on success, otherwise 0.</p>
<p>If the &quot;AutoClose&quot; option has been enabled when the IO::Compress::Xz object was created, and the object is associated with a file, the underlying file will also be closed.</p> <h3>newStream([OPTS])</h3>
<p>Usage is</p>

<pre>    $z-&gt;newStream( [OPTS] )
</pre>
<p>Closes the current compressed data stream and starts a new one.</p>
<p>OPTS consists of any of the options that are available when creating the $z object.</p>
<p>See the &quot;Constructor Options&quot; section for more details.</p> <h2>Importing</h2>
<p>No symbolic constants are required by IO::Compress::Xz at present.</p>
<dl> 
<dt>:all</dt> 
<dd>Imports &quot;xz&quot; and $XzError. Same as doing this  <pre>    use IO::Compress::Xz qw(xz $XzError) ;
    </pre> </dd>
</dl>  <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/IO-Compress-Lzma/issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=IO-Compress-Lzma&gt;.</p> <h2>SEE ALSO</h2>
<p>Compress::Zlib, IO::Compress::Gzip, IO::Uncompress::Gunzip, IO::Compress::Deflate, IO::Uncompress::Inflate, IO::Compress::RawDeflate, IO::Uncompress::RawInflate, IO::Compress::Bzip2, IO::Uncompress::Bunzip2, IO::Compress::Lzma, IO::Uncompress::UnLzma, IO::Uncompress::UnXz, IO::Compress::Lzip, IO::Uncompress::UnLzip, IO::Compress::Lzop, IO::Uncompress::UnLzop, IO::Compress::Lzf, IO::Uncompress::UnLzf, IO::Compress::Zstd, IO::Uncompress::UnZstd, IO::Uncompress::AnyInflate, IO::Uncompress::AnyUncompress</p>
<p>IO::Compress::FAQ</p>
<p>File::GlobMapper, Archive::Zip, Archive::Tar, IO::Zlib</p> <h2>AUTHOR</h2>
<p>This module was written by Paul Marquess, &quot;pmqs@cpan.org&quot;.</p> <h2>MODIFICATION HISTORY</h2>
<p>See the Changes file.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2005-2026 Paul Marquess. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
