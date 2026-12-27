---
title: "Compress::Zlib(3)"
name: "compress-zlib"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compress-zlib/"
description: "Compress::Zlib – Interface to zlib compression library"
---

<p>Compress::Zlib – Interface to zlib compression library</p> <h2>SYNOPSIS</h2>
<pre><code>    use Compress::Zlib ;
    ($d, $status) = deflateInit( [OPT] ) ;
    $status = $d-&gt;deflate($input, $output) ;
    $status = $d-&gt;flush([$flush_type]) ;
    $d-&gt;deflateParams(OPTS) ;
    $d-&gt;deflateTune(OPTS) ;
    $d-&gt;dict_adler() ;
    $d-&gt;crc32() ;
    $d-&gt;adler32() ;
    $d-&gt;total_in() ;
    $d-&gt;total_out() ;
    $d-&gt;msg() ;
    $d-&gt;get_Strategy();
    $d-&gt;get_Level();
    $d-&gt;get_BufSize();
    ($i, $status) = inflateInit( [OPT] ) ;
    $status = $i-&gt;inflate($input, $output [, $eof]) ;
    $status = $i-&gt;inflateSync($input) ;
    $i-&gt;dict_adler() ;
    $d-&gt;crc32() ;
    $d-&gt;adler32() ;
    $i-&gt;total_in() ;
    $i-&gt;total_out() ;
    $i-&gt;msg() ;
    $d-&gt;get_BufSize();
    $dest = compress($source) ;
    $dest = uncompress($source) ;
    $gz = gzopen($filename or filehandle, $mode) ;
    $bytesread = $gz-&gt;gzread($buffer [,$size]) ;
    $bytesread = $gz-&gt;gzreadline($line) ;
    $byteswritten = $gz-&gt;gzwrite($buffer) ;
    $status = $gz-&gt;gzflush($flush) ;
    $offset = $gz-&gt;gztell() ;
    $status = $gz-&gt;gzseek($offset, $whence) ;
    $status = $gz-&gt;gzclose() ;
    $status = $gz-&gt;gzeof() ;
    $status = $gz-&gt;gzsetparams($level, $strategy) ;
    $errstring = $gz-&gt;gzerror() ;
    $gzerrno
    $dest = Compress::Zlib::memGzip($buffer) ;
    $dest = Compress::Zlib::memGunzip($buffer) ;
    $crc = adler32($buffer [,$crc]) ;
    $crc = crc32($buffer [,$crc]) ;
    $crc = crc32_combine($crc1, $crc2, $len2);
    $adler = adler32_combine($adler1, $adler2, $len2);
    my $version = Compress::Raw::Zlib::zlib_version();</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Compress::Zlib</i> module provides a Perl interface to the <i>zlib</i> compression library (see &quot;AUTHOR&quot; for details about where to get <i>zlib</i>).</p>
<p>The &quot;Compress::Zlib&quot; module can be split into two general areas of functionality, namely a simple read/write interface to <i>gzip</i> files and a low-level in-memory compression/decompression interface.</p>
<p>Each of these areas will be discussed in the following sections.</p> <h3>Notes for users of Compress::Zlib version 1</h3>
<p>The main change in &quot;Compress::Zlib&quot; version 2.x is that it does not now interface directly to the zlib library. Instead it uses the &quot;IO::Compress::Gzip&quot; and &quot;IO::Uncompress::Gunzip&quot; modules for reading/writing gzip files, and the &quot;Compress::Raw::Zlib&quot; module for some low-level zlib access.</p>
<p>The interface provided by version 2 of this module should be 100% backward compatible with version 1. If you find a difference in the expected behaviour please contact the author (See &quot;AUTHOR&quot;). See &quot;GZIP INTERFACE&quot;</p>
<p>With the creation of the &quot;IO::Compress&quot; and &quot;IO::Uncompress&quot; modules no new features are planned for &quot;Compress::Zlib&quot; - the new modules do everything that &quot;Compress::Zlib&quot; does and then some. Development on &quot;Compress::Zlib&quot; will be limited to bug fixes only.</p>
<p>If you are writing new code, your first port of call should be one of the new &quot;IO::Compress&quot; or &quot;IO::Uncompress&quot; modules.</p> <h2>GZIP INTERFACE</h2>
<p>A number of functions are supplied in <i>zlib</i> for reading and writing <i>gzip</i> files that conform to RFC 1952. This module provides an interface to most of them.</p>
<p>If you have previously used &quot;Compress::Zlib&quot; 1.x, the following enhancements/changes have been made to the &quot;gzopen&quot; interface:</p>
<dl> 
<dt>1.</dt> 
<dd>If you want to open either STDIN or STDOUT with &quot;gzopen&quot;, you can now optionally use the special filename &quot;&quot;-&quot;&quot; as a synonym for &quot;\*STDIN&quot; and &quot;\*STDOUT&quot;.</dd> 
<dt>2.</dt> 
<dd>In &quot;Compress::Zlib&quot; version 1.x, &quot;gzopen&quot; used the zlib library to open the underlying file. This made things especially tricky when a Perl filehandle was passed to &quot;gzopen&quot;. Behind the scenes the numeric C file descriptor had to be extracted from the Perl filehandle and this passed to the zlib library. <p>Apart from being non-portable to some operating systems, this made it difficult to use &quot;gzopen&quot; in situations where you wanted to extract/create a gzip data stream that is embedded in a larger file, without having to resort to opening and closing the file multiple times.</p> <p>It also made it impossible to pass a perl filehandle that wasn't associated with a real filesystem file, like, say, an &quot;IO::String&quot;.</p> <p>In &quot;Compress::Zlib&quot; version 2.x, the &quot;gzopen&quot; interface has been completely rewritten to use the IO::Compress::Gzip for writing gzip files and IO::Uncompress::Gunzip for reading gzip files. None of the limitations mentioned above apply.</p> </dd> 
<dt>3.</dt> 
<dd>Addition of &quot;gzseek&quot; to provide a restricted &quot;seek&quot; interface.</dd> 
<dt>4.</dt> 
<dd>Added &quot;gztell&quot;.</dd>
</dl>
<p>A more complete and flexible interface for reading/writing gzip files/buffers is included with the module &quot;IO-Compress-Zlib&quot;. See IO::Compress::Gzip and IO::Uncompress::Gunzip for more details.</p>
<dl> 
<dt><b>$gz</b><b> = gzopen($filename, </b><b>$mode</b><b>)</b></dt> 
 
<dt><b>$gz</b><b> = gzopen($filehandle, </b><b>$mode</b><b>)</b></dt> 
<dd>This function opens either the <i>gzip</i> file $filename for reading or writing or attaches to the opened filehandle, $filehandle. It returns an object on success and &quot;undef&quot; on failure. <p>When writing a gzip file this interface will <i>always</i> create the smallest possible gzip header (exactly 10 bytes). If you want greater control over what gets stored in the gzip header (like the original filename or a comment) use IO::Compress::Gzip instead. Similarly if you want to read the contents of the gzip header use IO::Uncompress::Gunzip.</p> <p>The second parameter, $mode, is used to specify whether the file is opened for reading or writing and to optionally specify a compression level and compression strategy when writing. The format of the $mode parameter is similar to the mode parameter to the 'C' function &quot;fopen&quot;, so &quot;rb&quot; is used to open for reading, &quot;wb&quot; for writing and &quot;ab&quot; for appending (writing at the end of the file).</p> <p>To specify a compression level when writing, append a digit between 0 and 9 to the mode string -- 0 means no compression and 9 means maximum compression. If no compression level is specified Z_DEFAULT_COMPRESSION is used.</p> <p>To specify the compression strategy when writing, append 'f' for filtered data, 'h' for Huffman only compression, or 'R' for run-length encoding. If no strategy is specified Z_DEFAULT_STRATEGY is used.</p> <p>So, for example, &quot;wb9&quot; means open for writing with the maximum compression using the default strategy and &quot;wb4R&quot; means open for writing with compression level 4 and run-length encoding.</p> <p>Refer to the <i>zlib</i> documentation for the exact format of the $mode parameter.</p> </dd> 
<dt><b>$bytesread</b><b> = </b><b>$gz</b><b>-&gt;gzread($buffer [, </b><b>$size</b><b>]) ;</b></dt> 
<dd>Reads $size bytes from the compressed file into $buffer. If $size is not specified, it will default to 4096. If the scalar $buffer is not large enough, it will be extended automatically. <p>Returns the number of bytes actually read. On EOF it returns 0 and in the case of an error, -1.</p> </dd> 
<dt><b>$bytesread</b><b> = </b><b>$gz</b><b>-&gt;gzreadline($line) ;</b></dt> 
<dd>Reads the next line from the compressed file into $line. <p>Returns the number of bytes actually read. On EOF it returns 0 and in the case of an error, -1.</p> <p>It is legal to intermix calls to &quot;gzread&quot; and &quot;gzreadline&quot;.</p> <p>To maintain backward compatibility with version 1.x of this module &quot;gzreadline&quot; ignores the $/ variable - it <i>always</i> uses the string &quot;\n&quot; as the line delimiter.</p> <p>If you want to read a gzip file a line at a time and have it respect the $/ variable (or $INPUT_RECORD_SEPARATOR, or $RS when &quot;English&quot; is in use) see IO::Uncompress::Gunzip.</p> </dd> 
<dt><b>$byteswritten</b><b> = </b><b>$gz</b><b>-&gt;gzwrite($buffer) ;</b></dt> 
<dd>Writes the contents of $buffer to the compressed file. Returns the number of bytes actually written, or 0 on error.</dd> 
<dt><b>$status</b><b> = </b><b>$gz</b><b>-&gt;gzflush($flush_type) ;</b></dt> 
<dd>Flushes all pending output into the compressed file. <p>This method takes an optional parameter, $flush_type, that controls how the flushing will be carried out. By default the $flush_type used is &quot;Z_FINISH&quot;. Other valid values for $flush_type are &quot;Z_NO_FLUSH&quot;, &quot;Z_SYNC_FLUSH&quot;, &quot;Z_FULL_FLUSH&quot; and &quot;Z_BLOCK&quot;. It is strongly recommended that you only set the &quot;flush_type&quot; parameter if you fully understand the implications of what it does - overuse of &quot;flush&quot; can seriously degrade the level of compression achieved. See the &quot;zlib&quot; documentation for details.</p> <p>Returns 0 on success.</p> </dd> 
<dt><b>$offset</b><b> = </b><b>$gz</b><b>-&gt;gztell() ;</b></dt> 
<dd>Returns the uncompressed file offset.</dd> 
<dt><b>$status</b><b> = </b><b>$gz</b><b>-&gt;gzseek($offset, </b><b>$whence</b><b>) ;</b></dt> 
<dd>Provides a sub-set of the &quot;seek&quot; functionality, with the restriction that it is only legal to seek forward in the compressed file. It is a fatal error to attempt to seek backward. <p>When opened for writing, empty parts of the file will have NULL (0x00) bytes written to them.</p> <p>The $whence parameter should be one of SEEK_SET, SEEK_CUR or SEEK_END.</p> <p>Returns 1 on success, 0 on failure.</p> </dd> 
<dt><b>$gz</b><b>-&gt;gzclose</b></dt> 
<dd>Closes the compressed file. Any pending data is flushed to the file before it is closed. <p>Returns 0 on success.</p> </dd> 
<dt><b>$gz</b><b>-&gt;gzsetparams($level, </b><b>$strategy</b><b></b></dt> 
<dd>Change settings for the deflate stream $gz. <p>The list of the valid options is shown below. Options not specified will remain unchanged.</p> <p>Note: This method is only available if you are running zlib 1.0.6 or better.</p> </dd>
</dl> <dl> 
<dt><b>$level</b><b></b></dt> 
<dd>Defines the compression level. Valid values are 0 through 9, &quot;Z_NO_COMPRESSION&quot;, &quot;Z_BEST_SPEED&quot;, &quot;Z_BEST_COMPRESSION&quot;, and &quot;Z_DEFAULT_COMPRESSION&quot;.</dd> 
<dt><b>$strategy</b><b></b></dt> 
<dd>Defines the strategy used to tune the compression. The valid values are &quot;Z_DEFAULT_STRATEGY&quot;, &quot;Z_FILTERED&quot; and &quot;Z_HUFFMAN_ONLY&quot;.</dd>
</dl> 
<dl> 
<dt><b>$gz</b><b>-&gt;gzerror</b></dt> 
<dd>Returns the <i>zlib</i> error message or number for the last operation associated with $gz. The return value will be the <i>zlib</i> error number when used in a numeric context and the <i>zlib</i> error message when used in a string context. The <i>zlib</i> error number constants, shown below, are available for use.  <pre>    Z_OK
    Z_STREAM_END
    Z_ERRNO
    Z_STREAM_ERROR
    Z_DATA_ERROR
    Z_MEM_ERROR
    Z_BUF_ERROR
    </pre> </dd> 
<dt><b>$gzerrno</b><b></b></dt> 
<dd>The $gzerrno scalar holds the error code associated with the most recent <i>gzip</i> routine. Note that unlike gzerror(), the error is <i>not</i> associated with a particular file. <p>As with gzerror() it returns an error number in numeric context and an error message in string context. Unlike gzerror() though, the error message will correspond to the <i>zlib</i> message when the error is associated with <i>zlib</i> itself, or the UNIX error message when it is not (i.e. <i>zlib</i> returned &quot;Z_ERRORNO&quot;).</p> <p>As there is an overlap between the error numbers used by <i>zlib</i> and UNIX, $gzerrno should only be used to check for the presence of <i>an</i> error in numeric context. Use gzerror() to check for specific <i>zlib</i> errors. The <i>gzcat</i> example below shows how the variable can be used safely.</p> </dd>
</dl> <h3>Examples</h3>
<p>Here is an example script which uses the interface. It implements a <i>gzcat</i> function.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Zlib ;
    # use stdin if no files supplied
    @ARGV = '-' unless @ARGV ;
    foreach my $file (@ARGV) {
        my $buffer ;
        my $gz = gzopen($file, &quot;rb&quot;)
             or die &quot;Cannot open $file: $gzerrno\n&quot; ;
        print $buffer while $gz-&gt;gzread($buffer) &gt; 0 ;
        die &quot;Error reading from $file: $gzerrno&quot; . ($gzerrno+0) . &quot;\n&quot;
            if $gzerrno != Z_STREAM_END ;
        $gz-&gt;gzclose() ;
    }
</pre>
<p>Below is a script which makes use of &quot;gzreadline&quot;. It implements a very simple <i>grep</i> like script.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Zlib ;
    die &quot;Usage: gzgrep pattern [file...]\n&quot;
        unless @ARGV &gt;= 1;
    my $pattern = shift ;
    # use stdin if no files supplied
    @ARGV = '-' unless @ARGV ;
    foreach my $file (@ARGV) {
        my $gz = gzopen($file, &quot;rb&quot;)
             or die &quot;Cannot open $file: $gzerrno\n&quot; ;
        while ($gz-&gt;gzreadline($_) &gt; 0) {
            print if /$pattern/ ;
        }
        die &quot;Error reading from $file: $gzerrno\n&quot;
            if $gzerrno != Z_STREAM_END ;
        $gz-&gt;gzclose() ;
    }
</pre>
<p>This script, <i>gzstream</i>, does the opposite of the <i>gzcat</i> script above. It reads from standard input and writes a gzip data stream to standard output.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Zlib ;
    binmode STDOUT;  # gzopen only sets it on the fd
    my $gz = gzopen(\*STDOUT, &quot;wb&quot;)
          or die &quot;Cannot open stdout: $gzerrno\n&quot; ;
    while (&lt;&gt;) {
        $gz-&gt;gzwrite($_)
          or die &quot;error writing: $gzerrno\n&quot; ;
    }
    $gz-&gt;gzclose ;
</pre> <h3>Compress::Zlib::memGzip</h3>
<p>This function is used to create an in-memory gzip file with the minimum possible gzip header (exactly 10 bytes).</p>

<pre>    $dest = Compress::Zlib::memGzip($buffer)
        or die &quot;Cannot compress: $gzerrno\n&quot;;
</pre>
<p>If successful, it returns the in-memory gzip file. Otherwise it returns &quot;undef&quot; and the $gzerrno variable will store the zlib error code.</p>
<p>The $buffer parameter can either be a scalar or a scalar reference.</p>
<p>See IO::Compress::Gzip for an alternative way to carry out in-memory gzip compression.</p> <h3>Compress::Zlib::memGunzip</h3>
<p>This function is used to uncompress an in-memory gzip file.</p>

<pre>    $dest = Compress::Zlib::memGunzip($buffer)
        or die &quot;Cannot uncompress: $gzerrno\n&quot;;
</pre>
<p>If successful, it returns the uncompressed gzip file. Otherwise it returns &quot;undef&quot; and the $gzerrno variable will store the zlib error code.</p>
<p>The $buffer parameter can either be a scalar or a scalar reference. The contents of the $buffer parameter are destroyed after calling this function.</p>
<p>If $buffer consists of multiple concatenated gzip data streams only the first will be uncompressed. Use &quot;gunzip&quot; with the &quot;MultiStream&quot; option in the &quot;IO::Uncompress::Gunzip&quot; module if you need to deal with concatenated data streams.</p>
<p>See IO::Uncompress::Gunzip for an alternative way to carry out in-memory gzip uncompression.</p> <h2>COMPRESS/UNCOMPRESS</h2>
<p>Two functions are provided to perform in-memory compression/uncompression of RFC 1950 data streams. They are called &quot;compress&quot; and &quot;uncompress&quot;.</p>
<dl> 
<dt><b>$dest</b><b> = compress($source [, </b><b>$level</b><b>] ) ;</b></dt> 
<dd>Compresses $source. If successful it returns the compressed data. Otherwise it returns <i>undef</i>. <p>The source buffer, $source, can either be a scalar or a scalar reference.</p> <p>The $level parameter defines the compression level. Valid values are 0 through 9, &quot;Z_NO_COMPRESSION&quot;, &quot;Z_BEST_SPEED&quot;, &quot;Z_BEST_COMPRESSION&quot;, and &quot;Z_DEFAULT_COMPRESSION&quot;. If $level is not specified &quot;Z_DEFAULT_COMPRESSION&quot; will be used.</p> </dd> 
<dt><b>$dest</b><b> = uncompress($source) ;</b></dt> 
<dd>Uncompresses $source. If successful it returns the uncompressed data. Otherwise it returns <i>undef</i>. <p>The source buffer can either be a scalar or a scalar reference.</p> </dd>
</dl>
<p>Please note: the two functions defined above are <i>not</i> compatible with the Unix commands of the same name.</p>
<p>See IO::Deflate and IO::Inflate included with this distribution for an alternative interface for reading/writing RFC 1950 files/buffers.</p> <h2>Deflate Interface</h2>
<p>This section defines an interface that allows in-memory compression using the <i>deflate</i> interface provided by zlib.</p>
<p>Here is a definition of the interface available:</p> <h3><b>($d, </b><b>$status</b><b>) = deflateInit( [OPT] )</b></h3>
<p>Initialises a deflation stream.</p>
<p>It combines the features of the <i>zlib</i> functions &quot;deflateInit&quot;, &quot;deflateInit2&quot; and &quot;deflateSetDictionary&quot;.</p>
<p>If successful, it will return the initialised deflation stream, $d and $status of &quot;Z_OK&quot; in a list context. In scalar context it returns the deflation stream, $d, only.</p>
<p>If not successful, the returned deflation stream ($d) will be <i>undef</i> and $status will hold the exact <i>zlib</i> error code.</p>
<p>The function optionally takes a number of named options specified as &quot;-Name=&gt;value&quot; pairs. This allows individual options to be tailored without having to specify them all in the parameter list.</p>
<p>For backward compatibility, it is also possible to pass the parameters as a reference to a hash containing the name=&gt;value pairs.</p>
<p>The function takes one optional parameter, a reference to a hash. The contents of the hash allow the deflation interface to be tailored.</p>
<p>Here is a list of the valid options:</p>
<dl> 
<dt><b>-Level</b></dt> 
<dd>Defines the compression level. Valid values are 0 through 9, &quot;Z_NO_COMPRESSION&quot;, &quot;Z_BEST_SPEED&quot;, &quot;Z_BEST_COMPRESSION&quot;, and &quot;Z_DEFAULT_COMPRESSION&quot;. <p>The default is Z_DEFAULT_COMPRESSION.</p> </dd> 
<dt><b>-Method</b></dt> 
<dd>Defines the compression method. The only valid value at present (and the default) is Z_DEFLATED.</dd> 
<dt><b>-WindowBits</b></dt> 
<dd>To create an RFC 1950 data stream, set &quot;WindowBits&quot; to a positive number. <p>To create an RFC 1951 data stream, set &quot;WindowBits&quot; to &quot;-MAX_WBITS&quot;.</p> <p>For a full definition of the meaning and valid values for &quot;WindowBits&quot; refer to the <i>zlib</i> documentation for <i>deflateInit2</i>.</p> <p>Defaults to MAX_WBITS.</p> </dd> 
<dt><b>-MemLevel</b></dt> 
<dd>For a definition of the meaning and valid values for &quot;MemLevel&quot; refer to the <i>zlib</i> documentation for <i>deflateInit2</i>. <p>Defaults to MAX_MEM_LEVEL.</p> </dd> 
<dt><b>-Strategy</b></dt> 
<dd>Defines the strategy used to tune the compression. The valid values are &quot;Z_DEFAULT_STRATEGY&quot;, &quot;Z_FILTERED&quot; and &quot;Z_HUFFMAN_ONLY&quot;. <p>The default is Z_DEFAULT_STRATEGY.</p> </dd> 
<dt><b>-Dictionary</b></dt> 
<dd>When a dictionary is specified <i>Compress::Zlib</i> will automatically call &quot;deflateSetDictionary&quot; directly after calling &quot;deflateInit&quot;. The Adler32 value for the dictionary can be obtained by calling the method &quot;$d-&gt;dict_adler()&quot;. <p>The default is no dictionary.</p> </dd> 
<dt><b>-Bufsize</b></dt> 
<dd>Sets the initial size for the deflation buffer. If the buffer has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;. <p>The default is 4096.</p> </dd>
</dl>
<p>Here is an example of using the &quot;deflateInit&quot; optional parameter list to override the default buffer size and compression level. All other options will take their default values.</p>

<pre>    deflateInit( -Bufsize =&gt; 300,
                 -Level =&gt; Z_BEST_SPEED  ) ;
</pre> <h3><b>($out, </b><b>$status</b><b>) = </b><b>$d</b><b>-&gt;deflate($buffer)</b></h3>
<p>Deflates the contents of $buffer. The buffer can either be a scalar or a scalar reference. When finished, $buffer will be completely processed (assuming there were no errors). If the deflation was successful it returns the deflated output, $out, and a status value, $status, of &quot;Z_OK&quot;.</p>
<p>On error, $out will be <i>undef</i> and $status will contain the <i>zlib</i> error code.</p>
<p>In a scalar context &quot;deflate&quot; will return $out only.</p>
<p>As with the <i>deflate</i> function in <i>zlib</i>, it is not necessarily the case that any output will be produced by this method. So don't rely on the fact that $out is empty for an error test.</p> <h3><b>($out, </b><b>$status</b><b>) = </b><b>$d</b><b>-&gt;flush()</b> =head2 <b>($out, </b><b>$status</b><b>) = </b><b>$d</b><b>-&gt;flush($flush_type)</b></h3>
<p>Typically used to finish the deflation. Any pending output will be returned via $out. $status will have a value &quot;Z_OK&quot; if successful.</p>
<p>In a scalar context &quot;flush&quot; will return $out only.</p>
<p>Note that flushing can seriously degrade the compression ratio, so it should only be used to terminate a decompression (using &quot;Z_FINISH&quot;) or when you want to create a <i>full flush point</i> (using &quot;Z_FULL_FLUSH&quot;).</p>
<p>By default the &quot;flush_type&quot; used is &quot;Z_FINISH&quot;. Other valid values for &quot;flush_type&quot; are &quot;Z_NO_FLUSH&quot;, &quot;Z_PARTIAL_FLUSH&quot;, &quot;Z_SYNC_FLUSH&quot; and &quot;Z_FULL_FLUSH&quot;. It is strongly recommended that you only set the &quot;flush_type&quot; parameter if you fully understand the implications of what it does. See the &quot;zlib&quot; documentation for details.</p> <h3><b></b><b>$status</b><b> = </b><b>$d</b><b>-&gt;deflateParams([OPT])</b></h3>
<p>Change settings for the deflate stream $d.</p>
<p>The list of the valid options is shown below. Options not specified will remain unchanged.</p>
<dl> 
<dt><b>-Level</b></dt> 
<dd>Defines the compression level. Valid values are 0 through 9, &quot;Z_NO_COMPRESSION&quot;, &quot;Z_BEST_SPEED&quot;, &quot;Z_BEST_COMPRESSION&quot;, and &quot;Z_DEFAULT_COMPRESSION&quot;.</dd> 
<dt><b>-Strategy</b></dt> 
<dd>Defines the strategy used to tune the compression. The valid values are &quot;Z_DEFAULT_STRATEGY&quot;, &quot;Z_FILTERED&quot; and &quot;Z_HUFFMAN_ONLY&quot;.</dd>
</dl> <h3><b></b><b>$d</b><b>-&gt;dict_adler()</b></h3>
<p>Returns the adler32 value for the dictionary.</p> <h3><b></b><b>$d</b><b>-&gt;msg()</b></h3>
<p>Returns the last error message generated by zlib.</p> <h3><b></b><b>$d</b><b>-&gt;total_in()</b></h3>
<p>Returns the total number of bytes uncompressed bytes input to deflate.</p> <h3><b></b><b>$d</b><b>-&gt;total_out()</b></h3>
<p>Returns the total number of compressed bytes output from deflate.</p> <h3>Example</h3>
<p>Here is a trivial example of using &quot;deflate&quot;. It simply reads standard input, deflates it and writes it to standard output.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Zlib ;
    binmode STDIN;
    binmode STDOUT;
    my $x = deflateInit()
       or die &quot;Cannot create a deflation stream\n&quot; ;
    my ($output, $status) ;
    while (&lt;&gt;)
    {
        ($output, $status) = $x-&gt;deflate($_) ;
        $status == Z_OK
            or die &quot;deflation failed\n&quot; ;
        print $output ;
    }
    ($output, $status) = $x-&gt;flush() ;
    $status == Z_OK
        or die &quot;deflation failed\n&quot; ;
    print $output ;
</pre> <h2>Inflate Interface</h2>
<p>This section defines the interface available that allows in-memory uncompression using the <i>deflate</i> interface provided by zlib.</p>
<p>Here is a definition of the interface:</p> <h3><b>($i, </b><b>$status</b><b>) = inflateInit()</b></h3>
<p>Initialises an inflation stream.</p>
<p>In a list context it returns the inflation stream, $i, and the <i>zlib</i> status code in $status. In a scalar context it returns the inflation stream only.</p>
<p>If successful, $i will hold the inflation stream and $status will be &quot;Z_OK&quot;.</p>
<p>If not successful, $i will be <i>undef</i> and $status will hold the <i>zlib</i> error code.</p>
<p>The function optionally takes a number of named options specified as &quot;-Name=&gt;value&quot; pairs. This allows individual options to be tailored without having to specify them all in the parameter list.</p>
<p>For backward compatibility, it is also possible to pass the parameters as a reference to a hash containing the name=&gt;value pairs.</p>
<p>The function takes one optional parameter, a reference to a hash. The contents of the hash allow the deflation interface to be tailored.</p>
<p>Here is a list of the valid options:</p>
<dl> 
<dt><b>-WindowBits</b></dt> 
<dd>To uncompress an RFC 1950 data stream, set &quot;WindowBits&quot; to a positive number. <p>To uncompress an RFC 1951 data stream, set &quot;WindowBits&quot; to &quot;-MAX_WBITS&quot;.</p> <p>For a full definition of the meaning and valid values for &quot;WindowBits&quot; refer to the <i>zlib</i> documentation for <i>inflateInit2</i>.</p> <p>Defaults to MAX_WBITS.</p> </dd> 
<dt><b>-Bufsize</b></dt> 
<dd>Sets the initial size for the inflation buffer. If the buffer has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;. <p>Default is 4096.</p> </dd> 
<dt><b>-Dictionary</b></dt> 
<dd>The default is no dictionary.</dd>
</dl>
<p>Here is an example of using the &quot;inflateInit&quot; optional parameter to override the default buffer size.</p>

<pre>    inflateInit( -Bufsize =&gt; 300 ) ;
</pre> <h3><b>($out, </b><b>$status</b><b>) = </b><b>$i</b><b>-&gt;inflate($buffer)</b></h3>
<p>Inflates the complete contents of $buffer. The buffer can either be a scalar or a scalar reference.</p>
<p>Returns &quot;Z_OK&quot; if successful and &quot;Z_STREAM_END&quot; if the end of the compressed data has been successfully reached. If not successful, $out will be <i>undef</i> and $status will hold the <i>zlib</i> error code.</p>
<p>The $buffer parameter is modified by &quot;inflate&quot;. On completion it will contain what remains of the input buffer after inflation. This means that $buffer will be an empty string when the return status is &quot;Z_OK&quot;. When the return status is &quot;Z_STREAM_END&quot; the $buffer parameter will contains what (if anything) was stored in the input buffer after the deflated data stream.</p>
<p>This feature is useful when processing a file format that encapsulates a compressed data stream (e.g. gzip, zip).</p> <h3><b></b><b>$status</b><b> = </b><b>$i</b><b>-&gt;inflateSync($buffer)</b></h3>
<p>Scans $buffer until it reaches either a <i>full flush point</i> or the end of the buffer.</p>
<p>If a <i>full flush point</i> is found, &quot;Z_OK&quot; is returned and $buffer will be have all data up to the flush point removed. This can then be passed to the &quot;deflate&quot; method.</p>
<p>Any other return code means that a flush point was not found. If more data is available, &quot;inflateSync&quot; can be called repeatedly with more compressed data until the flush point is found.</p> <h3><b></b><b>$i</b><b>-&gt;dict_adler()</b></h3>
<p>Returns the adler32 value for the dictionary.</p> <h3><b></b><b>$i</b><b>-&gt;msg()</b></h3>
<p>Returns the last error message generated by zlib.</p> <h3><b></b><b>$i</b><b>-&gt;total_in()</b></h3>
<p>Returns the total number of bytes compressed bytes input to inflate.</p> <h3><b></b><b>$i</b><b>-&gt;total_out()</b></h3>
<p>Returns the total number of uncompressed bytes output from inflate.</p> <h3>Example</h3>
<p>Here is an example of using &quot;inflate&quot;.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Zlib ;
    my $x = inflateInit()
       or die &quot;Cannot create a inflation stream\n&quot; ;
    my $input = '' ;
    binmode STDIN;
    binmode STDOUT;
    my ($output, $status) ;
    while (read(STDIN, $input, 4096))
    {
        ($output, $status) = $x-&gt;inflate(\$input) ;
        print $output
            if $status == Z_OK or $status == Z_STREAM_END ;
        last if $status != Z_OK ;
    }
    die &quot;inflation failed\n&quot;
        unless $status == Z_STREAM_END ;
</pre> <h2>CHECKSUM FUNCTIONS</h2>
<p>Two functions are provided by <i>zlib</i> to calculate checksums. For the Perl interface, the order of the two parameters in both functions has been reversed. This allows both running checksums and one off calculations to be done.</p>

<pre>    $crc = adler32($buffer [,$crc]) ;
    $crc = crc32($buffer [,$crc]) ;
</pre>
<p>The buffer parameters can either be a scalar or a scalar reference.</p>
<p>If the $crc parameters is &quot;undef&quot;, the crc value will be reset.</p>
<p>If you have built this module with zlib 1.2.3 or better, two more CRC-related functions are available.</p>

<pre>    $crc = crc32_combine($crc1, $crc2, $len2);
    $adler = adler32_combine($adler1, $adler2, $len2);
</pre>
<p>These functions allow checksums to be merged. Refer to the <i>zlib</i> documentation for more details.</p> <h2>Misc</h2> <h3>my $version = <b>Compress::Zlib::zlib_version()</b>;</h3>
<p>Returns the version of the zlib library.</p> <h2>CONSTANTS</h2>
<p>All the <i>zlib</i> constants are automatically imported when you make use of <i>Compress::Zlib</i>.</p> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/IO-Compress/issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=IO-Compress&gt;.</p> <h2>SEE ALSO</h2>
<p>IO::Compress::Gzip, IO::Uncompress::Gunzip, IO::Compress::Deflate, IO::Uncompress::Inflate, IO::Compress::RawDeflate, IO::Uncompress::RawInflate, IO::Compress::Bzip2, IO::Uncompress::Bunzip2, IO::Compress::Lzma, IO::Uncompress::UnLzma, IO::Compress::Xz, IO::Uncompress::UnXz, IO::Compress::Lzip, IO::Uncompress::UnLzip, IO::Compress::Lzop, IO::Uncompress::UnLzop, IO::Compress::Lzf, IO::Uncompress::UnLzf, IO::Compress::Zstd, IO::Uncompress::UnZstd, IO::Uncompress::AnyInflate, IO::Uncompress::AnyUncompress</p>
<p>IO::Compress::FAQ</p>
<p>File::GlobMapper, Archive::Zip, Archive::Tar, IO::Zlib</p>
<p>For RFC 1950, 1951 and 1952 see &lt;https://datatracker.ietf.org/doc/html/rfc1950&gt;, &lt;https://datatracker.ietf.org/doc/html/rfc1951&gt; and &lt;https://datatracker.ietf.org/doc/html/rfc1952&gt;</p>
<p>The <i>zlib</i> compression library was written by Jean-loup Gailly &quot;gzip@prep.ai.mit.edu&quot; and Mark Adler &quot;madler@alumni.caltech.edu&quot;.</p>
<p>The primary site for the <i>zlib</i> compression library is &lt;http://www.zlib.org&gt;.</p>
<p>The primary site for the <i>zlib-ng</i> compression library is &lt;https://github.com/zlib-ng/zlib-ng&gt;.</p>
<p>The primary site for gzip is &lt;http://www.gzip.org&gt;.</p> <h2>AUTHOR</h2>
<p>This module was written by Paul Marquess, &quot;pmqs@cpan.org&quot;.</p> <h2>MODIFICATION HISTORY</h2>
<p>See the Changes file.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 1995-2026 Paul Marquess. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
