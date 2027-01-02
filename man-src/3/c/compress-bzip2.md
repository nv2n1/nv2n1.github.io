---
title: "Compress::Bzip2(3)"
name: "compress-bzip2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compress-bzip2/"
description: "Compress::Bzip2 – Interface to Bzip2 compression library"
---

<p>Compress::Bzip2 – Interface to Bzip2 compression library</p> <h2>SYNOPSIS</h2>
<pre><code>    use Compress::Bzip2 qw(:all :constant :utilities :gzip);
    ($bz, $status) = bzdeflateInit( [PARAMS] );
    ($out, $status) = $bz-&gt;bzdeflate($buffer) ; # compress
    ($bz, $status) = bzinflateInit( [PARAMS] );
    ($out, $status) = $bz-&gt;bzinflate($buffer);  # uncompress
    ($out, $status) = $bz-&gt;bzflush() ;
    ($out, $status) = $bz-&gt;bzclose() ;
    $dest = memBzip($source);
        alias compress
    $dest = memBunzip($source);
        alias decompress
    $bz = Compress::Bzip2-&gt;new( [PARAMS] );
    $bz = bzopen($filename or filehandle, $mode);
        alternate, with $bz created by new():
    $bz-&gt;bzopen($filename or filehandle, $mode);
    $bytesread = $bz-&gt;bzread($buffer [,$size]) ;
    $bytesread = $bz-&gt;bzreadline($line);
    $byteswritten = $bz-&gt;bzwrite($buffer [,$limit]);
    $errstring = $bz-&gt;bzerror();
    $status = $bz-&gt;bzeof();
    $status = $bz-&gt;bzflush();
    $status = $bz-&gt;bzclose() ;
    $status = $bz-&gt;bzsetparams( $param =&gt; $setting );
    $bz-&gt;total_in() ;
    $bz-&gt;total_out() ;
    $verstring = $bz-&gt;bzversion();
    $Compress::Bzip2::bzerrno</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Compress::Bzip2</i> module provides a Perl interface to the <b>bzip2</b> compression library (see &quot;AUTHOR&quot; for details about where to get <i>Bzip2</i>). A relevant subset of the functionality provided by <i>bzip2</i> is available in <i>Compress::Bzip2</i>.</p>
<p>All string parameters can either be a scalar or a scalar reference.</p>
<p>The module can be split into two general areas of functionality, namely in-memory compression/decompression and read/write access to <i>bzip2</i> files. Each of these areas will be discussed separately below.</p>
<p><b>NOTE</b></p>
<p><i>Compress::Bzip2</i> is just a simple <i>bzip2</i> binding, comparable to the old Compress::Zlib library. It is not well integrated into PerlIO, use the preferred IO::Compress::Bzip2 instead.</p> <h2>FILE READ/WRITE INTERFACE</h2>
<p>A number of functions are supplied in <i>bzlib</i> for reading and writing <i>bzip2</i> files. Unfortunately, most of them are not suitable. So, this module provides another interface, built over top of the low level bzlib methods.</p> <h3><b></b><b>$bz</b><b> = bzopen(filename or filehandle, mode)</b></h3>
<p>This function returns an object which is used to access the other <i>bzip2</i> methods.</p>
<p>The <b>mode</b> parameter is used to specify both whether the file is opened for reading or writing, with &quot;r&quot; or &quot;w&quot; respectively.</p>
<p>If a reference to an open filehandle is passed in place of the filename, it better be positioned to the start of a compression/decompression sequence.</p>
<p>WARNING: With Perl 5.6 you cannot use a filehandle because of SEGV in destruction with bzclose or an implicit close.</p> <h3><b></b><b>$bz</b><b> = Compress::Bzip2-&gt;new( [PARAMS] )</b></h3>
<p>Create a Compress::Bzip2 object. Optionally, provide compression/decompression parameters as a keyword =&gt; setting list. See <b><i>bzsetparams()</i></b><i></i> for a description of the parameters.</p> <h3><b></b><b>$bz</b><b>-&gt;bzopen(filename or filehandle, mode)</b></h3>
<p>This is bzopen, but it uses an object previously created by the new method. Other than that, it is identical to the above bzopen.</p> <h3><b></b><b>$bytesread</b><b> = </b><b>$bz</b><b>-&gt;bzread($buffer [, </b><b>$size</b><b>]) ;</b></h3>
<p>Reads <b>$size</b><b></b> bytes from the compressed file into <b></b><b>$buffer</b><b></b>. If <b></b><b>$size</b><b></b> is not specified, it will default to 4096. If the scalar <b></b><b>$buffer</b><b></b> is not large enough, it will be extended automatically.</p>
<p>Returns the number of bytes actually read. On EOF it returns 0 and in the case of an error, -1.</p> <h3><b></b><b>$bytesread</b><b> = </b><b>$bz</b><b>-&gt;bzreadline($line) ;</b></h3>
<p>Reads the next line from the compressed file into <b>$line</b><b></b>.</p>
<p>Returns the number of bytes actually read. On EOF it returns 0 and in the case of an error, -1.</p>
<p>It IS legal to intermix calls to <b>bzread</b> and <b>bzreadline</b>.</p>
<p>At this time <b>bzreadline</b> ignores the variable $/ ($INPUT_RECORD_SEPARATOR or $RS when &quot;English&quot; is in use). The end of a line is denoted by the C character '\n'.</p> <h3><b></b><b>$byteswritten</b><b> = </b><b>$bz</b><b>-&gt;bzwrite($buffer [, </b><b>$limit</b><b>]) ;</b></h3>
<p>Writes the contents of <b>$buffer</b><b></b> to the compressed file. Returns the number of bytes actually written, or 0 on error.</p>
<p>If $limit is given and non-zero, then only that many bytes from $buffer will be written.</p> <h3><b></b><b>$status</b><b> = </b><b>$bz</b><b>-&gt;bzflush($flush) ;</b></h3>
<p>Flushes all pending output to the compressed file. Works identically to the <i>zlib</i> function it interfaces to. Note that the use of <b>bzflush</b> can degrade compression.</p>
<p>Returns &quot;BZ_OK&quot; if <b>$flush</b><b></b> is &quot;BZ_FINISH&quot; and all output could be flushed. Otherwise the bzlib error code is returned.</p>
<p>Refer to the <i>bzlib</i> documentation for the valid values of <b>$flush</b><b></b>.</p> <h3><b></b><b>$status</b><b> = </b><b>$bz</b><b>-&gt;bzeof() ;</b></h3>
<p>Returns 1 if the end of file has been detected while reading the input file, otherwise returns 0.</p> <h3><b></b><b>$bz</b><b>-&gt;bzclose</b></h3>
<p>Closes the compressed file. Any pending data is flushed to the file before it is closed.</p> <h3><b></b><b>$bz</b><b>-&gt;bzsetparams( [PARAMS] );</b></h3>
<p>Change settings for the deflate stream $bz.</p>
<p>The list of the valid options is shown below. Options not specified will remain unchanged.</p>
<dl> 
<dt><b>-verbosity</b></dt> 
<dd>Defines the verbosity level. Valid values are 0 through 4, <p>The default is &quot;-verbosity =&gt; 0&quot;.</p> </dd> 
<dt><b>-blockSize100k</b></dt> 
<dd>For bzip object opened for stream deflation or write. <p>Defines the buffering factor of compression method. The algorithm buffers all data until the buffer is full, then it flushes all the data out. Use -blockSize100k to specify the size of the buffer.</p> <p>Valid settings are 1 through 9, representing a blocking in multiples of 100k.</p> <p>Note that each such block has an overhead of leading and trailing synchronization bytes. bzip2 recovery uses this information to pull useable data out of a corrupted file.</p> <p>A streaming application would probably want to set the blocking low.</p> </dd> 
<dt><b>-workFactor</b></dt> 
<dd>For bzip object opened for stream deflation or write. <p>The workFactor setting tells the deflation algorithm how much work to invest to compensate for repetitive data.</p> <p>workFactor may be a number from 0 to 250 inclusive. The default setting is 30.</p> <p>See the bzip documentation for more information.</p> </dd> 
<dt><b>-small</b></dt> 
<dd>For bzip object opened for stream inflation or read. <p><b>small</b> may be 0 or 1. Set &quot;small&quot; to one to use a slower, less memory intensive algorithm.</p> </dd>
</dl> <h3><b></b><b>$bz</b><b>-&gt;bzerror</b></h3>
<p>Returns the <i>bzlib</i> error message or number for the last operation associated with <b>$bz</b><b></b>. The return value will be the <i>bzlib</i> error number when used in a numeric context and the <i>bzlib</i> error message when used in a string context. The <i>bzlib</i> error number constants, shown below, are available for use.</p>

<pre>  BZ_CONFIG_ERROR
  BZ_DATA_ERROR
  BZ_DATA_ERROR_MAGIC
  BZ_FINISH
  BZ_FINISH_OK
  BZ_FLUSH
  BZ_FLUSH_OK
  BZ_IO_ERROR
  BZ_MAX_UNUSED
  BZ_MEM_ERROR
  BZ_OK
  BZ_OUTBUFF_FULL
  BZ_PARAM_ERROR
  BZ_RUN
  BZ_RUN_OK
  BZ_SEQUENCE_ERROR
  BZ_STREAM_END
  BZ_UNEXPECTED_EOF
</pre> <h3><b></b><b>$bz</b><b>-&gt;bzclearerr</b></h3> <h3><b></b><b>$bzerrno</b><b></b></h3>
<p>The <b>$bzerrno</b><b></b> scalar holds the error code associated with the most recent <i>bzip2</i> routine. Note that unlike <b>bzerror()</b>, the error is <i>not</i> associated with a particular file.</p>
<p>As with <b>bzerror()</b> it returns an error number in numeric context and an error message in string context. Unlike <b>bzerror()</b> though, the error message will correspond to the <i>bzlib</i> message when the error is associated with <i>bzlib</i> itself, or the UNIX error message when it is not (i.e. <i>bzlib</i> returned &quot;Z_ERRORNO&quot;).</p>
<p>As there is an overlap between the error numbers used by <i>bzlib</i> and UNIX, <b>$bzerrno</b><b></b> should only be used to check for the presence of <i>an</i> error in numeric context. Use <b>bzerror()</b> to check for specific <i>bzlib</i> errors. The <i>bzcat</i> example below shows how the variable can be used safely.</p> <h3><b></b><b>$bz</b><b>-&gt;prefix</b></h3>
<p>Returns the additional 5 byte header which is prepended to the bzip2 header starting with &quot;BZh&quot; when using memBzip/compress.</p> <h2>Compress::Bzip2 Utilities</h2>
<p>Options: -d -c -z -f -v -k -s -1..9</p> <h3>bzip2( [OPTS], filename)</h3> <h3>bunzip2(filename)</h3> <h3>bzcat(filenames...)</h3> <h3><b>bzlibversion()</b></h3> <h3>bzinflateInit( opts... )</h3> <h2>Internal Utilties</h2> <h3>bz_seterror(errno, msg) =head2 $bz-&gt;<b>is_read()</b> =head2 $bz-&gt;<b>is_stream()</b> =head2 $bz-&gt;<b>is_write()</b> =head2 $bz-&gt;<b>total_in()</b> =head2 $bz-&gt;<b>total_out()</b> =head2 <b>version()</b></h3> <h2>Compress::Bzip2 1.03 COMPATIBILITY</h2>
<p>While the 2.x thread forked off of 1.00, another line of development came to a head at 1.03. The 1.03 version worked with bzlib 1.0.2, had improvements to the error handling, single buffer inflate/deflate, a streaming interface to inflate/deflate, and a cpan style test suite.</p> <h3><b></b><b>$dest</b><b> = compress( </b><b>$string</b><b>, [$level] )</b></h3>
<p>Alias to memBzip, this compresses string, using the optional compression level, 1 through 9, the default being 6. Returns a string containing the compressed data.</p>
<p>On error <i>undef</i> is returned.</p> <h3><b></b><b>$dest</b><b> = decompress($string, [$level])</b></h3>
<p>Alias to memBunzip, this decompresses the data in string, returning a string containing the decompressed data.</p>
<p>On error <i>undef</i> is returned.</p> <h3>uncompress($string, [$level])</h3>
<p>Another alias to memBunzip</p> <h3><b></b><b>$stream</b><b> = compress_init( [PARAMS] )</b></h3>
<p>Alias to bzdeflateInit. In addition to the named parameters documented for bzdeflateInit, the following are accepted:</p>

<pre>   -level, alias to -blockSize100k
   -buffer, to set the buffer size.
</pre>
<p>The -buffer option is ignored. The intermediate buffer size is not changeable.</p> <h3><b></b><b>$stream</b><b> = decompress_init( [PARAMS] )</b></h3>
<p>Alias to bzinflateInit. See bzinflateInit for a description of the parameters. The option &quot;-buffer&quot; is accepted, but ignored.</p> <h3><b></b><b>$output</b><b> = </b><b>$stream</b><b>-&gt;add( </b><b>$string</b><b> )</b></h3>
<p>Add data to be compressed/decompressed. Returns whatever output is available (possibly none, if it's still buffering it), or undef on error.</p> <h3><b></b><b>$output</b><b> = </b><b>$stream</b><b>-&gt;finish( [$string] )</b></h3>
<p>Finish the operation; takes an optional final data string. Whatever is returned completes the output; returns undef on error.</p> <h3><b></b><b>$stream</b><b>-&gt;error</b></h3>
<p>Like the function, but applies to the current object only. Note that errors in a stream object are also returned by the function.</p> <h3><b></b><b>$stream</b><b>-&gt;input_size</b></h3>
<p>Alias to total_in. Total bytes passed to the stream.</p> <h3><b></b><b>$stream</b><b>-&gt;output_size</b></h3>
<p>Alias to total_out. Total bytes received from the stream.</p> <h2>GZIP COMPATIBILITY INTERFACE</h2>
<p>Except for the exact state and error numbers, this package presents an interface very much like that given by the Compress::Zlib package. Mostly, if you take the method name, state or error number from Compress::Zlib and replace the &quot;g&quot; with a &quot;b&quot;, your code should work.</p>
<p>To make the interoperability even easier, all the Compress::Zlib method names have been used as aliases or cover functions for the bzip2 methods.</p>
<p>Therefore, most code that uses Compress::Zlib should be able to use this package, with a one line change.</p>
<p>Simply change</p>

<pre>   $gz = Compress::Zlib::gzopen( &quot;filename&quot;, &quot;w&quot; );
</pre>
<p>to</p>

<pre>   $gz = Compress::Bzip2::gzopen( &quot;filename&quot;, &quot;w&quot; );
</pre>
<p>Some of the Compress::Zlib aliases don't return anything useful, like crc32 or adler32, cause bzip2 doesn't do that sort of thing.</p> <h3><b> </b><b>$gz</b><b> = gzopen( </b><b>$filename</b><b>, </b><b>$mode</b><b> ) </b></h3>
<p>Alias for bzopen.</p> <h3><b> </b><b>$gz</b><b>-&gt;gzread( </b><b>$buffer</b><b>, [ </b><b>$length</b><b> ] ) </b></h3>
<p>Alias for bzread.</p> <h3><b> </b><b>$gz</b><b>-&gt;gzreadline( </b><b>$buffer</b><b> ) </b></h3>
<p>Alias for bzreadline.</p> <h3><b> </b><b>$gz</b><b>-&gt;gzwrite( </b><b>$buffer</b><b> ) </b></h3>
<p>Alias for bzwrite.</p> <h3><b> </b><b>$gz</b><b>-&gt;gzflush( [$flushtype] ) </b></h3>
<p>Alias for bzflush, with return code translation.</p> <h3><b> </b><b>$gz</b><b>-&gt;gzclose( ) </b></h3>
<p>Alias for bzclose.</p> <h3><b> </b><b>$gz</b><b>-&gt;gzeof( ) </b></h3>
<p>Alias for bzeof.</p> <h3><b> </b><b>$gz</b><b>-&gt;gzerror( ) </b></h3>
<p>Alias for bzerror.</p> <h3><b> </b><b>$gz</b><b>-&gt;gzsetparams( </b><b>$level</b><b>, </b><b>$strategy</b><b> ) </b></h3>
<p>This is a no-op.</p> <h3><b> </b><b>$d</b><b> = deflateInit( [OPTS] ) </b></h3>
<p>Alias for bzdeflateInit, with return code translation.</p>
<p>All OPTS are ignored.</p> <h3><b> </b><b>$d</b><b>-&gt;deflate( </b><b>$buffer</b><b> ) </b></h3>
<p>Alias for bzdeflate, with return code translation.</p> <h3><b> </b><b>$d</b><b>-&gt;deflateParams( [OPTS] ) </b></h3>
<p>This is a no-op.</p> <h3><b> </b><b>$d</b><b>-&gt;flush( [$flushtype] ) </b></h3>
<p>Cover function for bzflush or bzclose, depending on $flushtype.</p>
<p>See the Compress::Zlib documentation for more information.</p> <h3><b> </b><b>$d</b><b>-&gt;dict_adler( ) </b></h3>
<p>This is a no-op.</p> <h3><b> </b><b>$d</b><b>-&gt;msg( ) </b></h3>
<p>This is a no-op.</p> <h3><b> </b><b>$d</b><b> = inflateInit( [OPTS] ) </b></h3>
<p>Alias for bzinflateInit, with return code translation.</p>
<p>All OPTS are ignored.</p> <h3><b> </b><b>$d</b><b>-&gt;inflate( ) </b></h3>
<p>Alias for bzinflate, with return code translation.</p> <h3><b> </b><b>$d</b><b>-&gt;inflateSync( ) </b></h3>
<p>This is a no-op.</p> <h3><b> </b><b>$d</b><b>-&gt;adler32( </b><b>$crc</b><b> ) </b></h3>
<p>This is a no-op.</p> <h3><b> </b><b>$d</b><b>-&gt;crc32( </b><b>$crc</b><b> ) </b></h3>
<p>This is a no-op.</p> <h3><b> </b><b>$buffer</b><b> = memGzip( </b><b>$buffer</b><b> ) </b></h3>
<p>Alias for memBzip.</p> <h3><b> </b><b>$buffer</b><b> = memGunzip( </b><b>$buffer</b><b> ) </b></h3>
<p>Alias for memBunzip.</p> <h2>IN-MEMORY COMPRESS/UNCOMPRESS</h2>
<p>Two high-level functions are provided by <i>bzlib</i> to perform in-memory compression. They are <b>memBzip</b> and <b>memBunzip</b>. Two Perl subs are provided which provide similar functionality.</p> <h3><b></b><b>$compressed</b><b> = memBzip($buffer);</b></h3>
<p>Compresses <b>$buffer</b><b></b>. If successful it returns the compressed data. Otherwise it returns <i>undef</i>.</p>
<p>The buffer parameter can either be a scalar or a scalar reference.</p>
<p>Essentially, an in-memory bzip file is created. It creates a minimal bzip header, which adds 5 bytes before the bzip2 specific BZh header.</p> <h3><b></b><b>$uncompressed</b><b> = memBunzip($buffer);</b></h3>
<p>Uncompresses <b>$buffer</b><b></b>. If successful it returns the uncompressed data. Otherwise it returns <i>undef</i>.</p>
<p>The source buffer can either be a scalar or a scalar reference.</p>
<p>The buffer parameter can either be a scalar or a scalar reference. The contents of the buffer parameter are destroyed after calling this function.</p> <h2>STREAM DEFLATE (= COMPRESS)</h2>
<p>The Perl interface will <i>always</i> consume the complete input buffer before returning. Also the output buffer returned will be automatically grown to fit the amount of output available.</p>
<p>Here is a definition of the interface available:</p> <h3><b>($d, </b><b>$status</b><b>) = bzdeflateInit( [PARAMS] )</b></h3>
<p>Initialises a deflation stream.</p>
<p>If successful, it will return the initialised deflation stream, <b>$d</b><b></b> and <b></b><b>$status</b><b></b> of &quot;BZ_OK&quot; in a list context. In scalar context it returns the deflation stream, <b></b><b>$d</b><b></b>, only.</p>
<p>If not successful, the returned deflation stream (<b>$d</b><b></b>) will be <i>undef</i> and <b></b><b>$status</b><b></b> will hold the exact <i>bzip2</i> error code.</p>
<p>The function optionally takes a number of named options specified as &quot;-Name=&gt;value&quot; pairs. This allows individual options to be tailored without having to specify them all in the parameter list.</p>
<p>Here is a list of the valid options:</p>
<dl> 
<dt><b>-verbosity</b></dt> 
<dd>Defines the verbosity level. Valid values are 0 through 4, <p>The default is &quot;-verbosity =&gt; 0&quot;.</p> </dd> 
<dt><b>-blockSize100k</b></dt> 
<dd>Defines the buffering factor of compression method. The algorithm buffers all data until the buffer is full, then it flushes all the data out. Use -blockSize100k to specify the size of the buffer. <p>Valid settings are 1 through 9, representing a blocking in multiples of 100k.</p> <p>Note that each such block has an overhead of leading and trailing synchronization bytes. bzip2 recovery uses this information to pull useable data out of a corrupted file.</p> <p>A streaming application would probably want to set the blocking low.</p> </dd> 
<dt><b>-workFactor</b></dt> 
<dd>The workFactor setting tells the deflation algorithm how much work to invest to compensate for repetitive data. <p>workFactor may be a number from 0 to 250 inclusive. The default setting is 30.</p> <p>See the bzip documentation for more information.</p> </dd>
</dl>
<p>Here is an example of using the <b>deflateInit</b> optional parameter list to override the default buffer size and compression level. All other options will take their default values.</p>

<pre>    bzdeflateInit( -blockSize100k =&gt; 1, -verbosity =&gt; 1 );
</pre> <h3><b>($out, </b><b>$status</b><b>) = </b><b>$d</b><b>-&gt;bzdeflate($buffer)</b></h3>
<p>Deflates the contents of <b>$buffer</b><b></b>. The buffer can either be a scalar or a scalar reference. When finished, <b></b><b>$buffer</b><b></b> will be completely processed (assuming there were no errors). If the deflation was successful it returns deflated output, <b></b><b>$out</b><b></b>, and a status value, <b></b><b>$status</b><b></b>, of &quot;Z_OK&quot;.</p>
<p>On error, <b>$out</b><b></b> will be <i>undef</i> and <b></b><b>$status</b><b></b> will contain the <i>zlib</i> error code.</p>
<p>In a scalar context <b>bzdeflate</b> will return <b>$out</b><b></b> only.</p>
<p>As with the internal buffering of the <i>deflate</i> function in <i>bzip2</i>, it is not necessarily the case that any output will be produced by this method. So don't rely on the fact that <b>$out</b><b></b> is empty for an error test. In fact, given the size of bzdeflates internal buffer, with most files it's likely you won't see any output at all until flush or close.</p> <h3><b>($out, </b><b>$status</b><b>) = </b><b>$d</b><b>-&gt;bzflush([flush_type])</b></h3>
<p>Typically used to finish the deflation. Any pending output will be returned via <b>$out</b><b></b>. <b></b><b>$status</b><b></b> will have a value &quot;BZ_OK&quot; if successful.</p>
<p>In a scalar context <b>bzflush</b> will return <b>$out</b><b></b> only.</p>
<p>Note that flushing can seriously degrade the compression ratio, so it should only be used to terminate a decompression (using &quot;BZ_FLUSH&quot;) or when you want to create a <i>full flush point</i> (using &quot;BZ_FINISH&quot;).</p>
<p>The allowable values for &quot;flush_type&quot; are &quot;BZ_FLUSH&quot; and &quot;BZ_FINISH&quot;.</p>
<p>For a handle opened for &quot;w&quot; (bzwrite), the default is &quot;BZ_FLUSH&quot;. For a stream, the default for &quot;flush_type&quot; is &quot;BZ_FINISH&quot; (which is essentially a close and reopen).</p>
<p>It is strongly recommended that you only set the &quot;flush_type&quot; parameter if you fully understand the implications of what it does. See the &quot;bzip2&quot; documentation for details.</p> <h3>Example</h3>
<p>Here is a trivial example of using <b>bzdeflate</b>. It simply reads standard input, deflates it and writes it to standard output.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Bzip2 ;
    binmode STDIN;
    binmode STDOUT;
    my $x = bzdeflateInit()
       or die &quot;Cannot create a deflation stream\n&quot; ;
    my ($output, $status) ;
    while (&lt;&gt;)
    {
        ($output, $status) = $x-&gt;bzdeflate($_) ;
        $status == BZ_OK
            or die &quot;deflation failed\n&quot; ;
        print $output ;
    }
    ($output, $status) = $x-&gt;bzclose() ;
    $status == BZ_OK
        or die &quot;deflation failed\n&quot; ;
    print $output ;
</pre> <h2>STREAM INFLATE</h2>
<p>Here is a definition of the interface:</p> <h3><b>($i, </b><b>$status</b><b>) = inflateInit()</b></h3>
<p>Initialises an inflation stream.</p>
<p>In a list context it returns the inflation stream, <b>$i</b><b></b>, and the <i>zlib</i> status code (<b></b><b>$status</b><b></b>). In a scalar context it returns the inflation stream only.</p>
<p>If successful, <b>$i</b><b></b> will hold the inflation stream and <b></b><b>$status</b><b></b> will be &quot;BZ_OK&quot;.</p>
<p>If not successful, <b>$i</b><b></b> will be <i>undef</i> and <b></b><b>$status</b><b></b> will hold the <i>bzlib.h</i> error code.</p>
<p>The function optionally takes a number of named options specified as &quot;-Name=&gt;value&quot; pairs. This allows individual options to be tailored without having to specify them all in the parameter list.</p>
<p>For backward compatibility, it is also possible to pass the parameters as a reference to a hash containing the name=&gt;value pairs.</p>
<p>The function takes one optional parameter, a reference to a hash. The contents of the hash allow the deflation interface to be tailored.</p>
<p>Here is a list of the valid options:</p>
<dl> 
<dt><b>-small</b></dt> 
<dd><b>small</b> may be 0 or 1. Set &quot;small&quot; to one to use a slower, less memory intensive algorithm.</dd> 
<dt><b>-verbosity</b></dt> 
<dd>Defines the verbosity level. Valid values are 0 through 4, <p>The default is &quot;-verbosity =&gt; 0&quot;.</p> </dd>
</dl>
<p>Here is an example of using the <b>bzinflateInit</b> optional parameter.</p>

<pre>    bzinflateInit( -small =&gt; 1, -verbosity =&gt; 1 );
</pre> <h3><b>($out, </b><b>$status</b><b>) = </b><b>$i</b><b>-&gt;bzinflate($buffer)</b></h3>
<p>Inflates the complete contents of <b>$buffer</b><b></b>. The buffer can either be a scalar or a scalar reference.</p>
<p>Returns &quot;BZ_OK&quot; if successful and &quot;BZ_STREAM_END&quot; if the end of the compressed data has been successfully reached. If not successful, <b>$out</b><b></b> will be <i>undef</i> and <b></b><b>$status</b><b></b> will hold the <i>bzlib</i> error code.</p>
<p>The $buffer parameter is modified by &quot;bzinflate&quot;. On completion it will contain what remains of the input buffer after inflation. This means that $buffer will be an empty string when the return status is &quot;BZ_OK&quot;. When the return status is &quot;BZ_STREAM_END&quot; the $buffer parameter will contains what (if anything) was stored in the input buffer after the deflated data stream.</p>
<p>This feature is useful when processing a file format that encapsulates a compressed data stream.</p> <h3>Example</h3>
<p>Here is an example of using <b>bzinflate</b>.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Bzip2;
    my $x = bzinflateInit()
       or die &quot;Cannot create a inflation stream\n&quot; ;
    my $input = '' ;
    binmode STDIN;
    binmode STDOUT;
    my ($output, $status) ;
    while (read(STDIN, $input, 4096))
    {
        ($output, $status) = $x-&gt;bzinflate(\$input) ;
        print $output
            if $status == BZ_OK or $status == BZ_STREAM_END ;
        last if $status != BZ_OK ;
    }
    die &quot;inflation failed\n&quot;
        unless $status == BZ_STREAM_END ;
</pre> <h2>EXAMPLES</h2>
<p>Here are some example scripts of using the interface.</p> <h3><b>A bzcat function</b></h3>
<pre>  use strict ;
  use warnings ;
  use Compress::Bzip2 ;
  die &quot;Usage: bzcat file...\n&quot; unless @ARGV ;
  my $file ;
  foreach $file (@ARGV) {
    my $buffer ;
    my $bz = bzopen($file, &quot;rb&quot;)
       or die &quot;Cannot open $file: $bzerrno\n&quot; ;
    print $buffer while $bz-&gt;bzread($buffer) &gt; 0 ;
    die &quot;Error reading from $file: $bzerrno&quot; . ($bzerrno+0) . &quot;\n&quot;
       if $bzerrno != BZ_STREAM_END ;
    $bz-&gt;bzclose() ;
  }
</pre> <h3><b>A grep using bzreadline</b></h3>
<pre>  use strict ;
  use warnings ;
  use Compress::Bzip2 ;
  die &quot;Usage: bzgrep pattern file...\n&quot; unless @ARGV &gt;= 2;
  my $pattern = shift ;
  my $file ;
  foreach $file (@ARGV) {
    my $bz = bzopen($file, &quot;rb&quot;)
       or die &quot;Cannot open $file: $bzerrno\n&quot; ;
    while ($bz-&gt;bzreadline($_) &gt; 0) {
      print if /$pattern/ ;
    }
    die &quot;Error reading from $file: $bzerrno\n&quot;
      if $bzerrno != Z_STREAM_END ;
    $bz-&gt;bzclose() ;
  }
</pre> <h3><b>Streaming Compression</b></h3>
<p>This script, <i>bzstream</i>, does the opposite of the <i>bzcat</i> script above. It reads from standard input and writes a bzip file to standard output.</p>

<pre>  use strict ;
  use warnings ;
  use Compress::Bzip2 ;
  binmode STDOUT;       # bzopen only sets it on the fd
  my $bz = bzopen(\*STDOUT, &quot;wb&quot;)
     or die &quot;Cannot open stdout: $bzerrno\n&quot; ;
  while (&lt;&gt;) {
    $bz-&gt;bzwrite($_) or die &quot;error writing: $bzerrno\n&quot; ;
  }
  $bz-&gt;bzclose ;
</pre> <h2>EXPORT</h2>
<p>Use the tags :all, :utilities, :constants, :bzip1 and :gzip.</p> <h3>Export tag :all</h3>
<p>This exports all the exportable methods.</p> <h3>Export tag :constants</h3>
<p>This exports only the BZ_* constants.</p> <h3>Export tag :bzip1</h3>
<p>This exports the Compress::Bzip2 1.x functions, for compatibility.</p>

<pre>   compress
   decompress
   compress_init
   decompress_init
   version
</pre>
<p>These are actually aliases to memBzip and memBunzip.</p> <h3>Export tag :utilities</h3>
<p>This gives an interface to the bzip2 methods.</p>

<pre>    bzopen
    bzinflateInit
    bzdeflateInit
    memBzip
    memBunzip
    bzip2
    bunzip2
    bzcat
    bzlibversion
    $bzerrno
</pre> <h3>Export tag :gzip</h3>
<p>This gives compatibility with Compress::Zlib.</p>

<pre>    gzopen
    gzinflateInit
    gzdeflateInit
    memGzip
    memGunzip
    $gzerrno
</pre> <h2>Exportable constants</h2>
<p>All the <i>bzlib</i> constants are automatically imported when you make use of <i>Compress::Bzip2</i>.</p>

<pre>  BZ_CONFIG_ERROR
  BZ_DATA_ERROR
  BZ_DATA_ERROR_MAGIC
  BZ_FINISH
  BZ_FINISH_OK
  BZ_FLUSH
  BZ_FLUSH_OK
  BZ_IO_ERROR
  BZ_MAX_UNUSED
  BZ_MEM_ERROR
  BZ_OK
  BZ_OUTBUFF_FULL
  BZ_PARAM_ERROR
  BZ_RUN
  BZ_RUN_OK
  BZ_SEQUENCE_ERROR
  BZ_STREAM_END
  BZ_UNEXPECTED_EOF
</pre> <h2>SEE ALSO</h2>
<p>The documentation for zlib, bzip2 and Compress::Zlib.</p> <h2>AUTHOR</h2>
<p>Rob Janes, &lt;arjay at cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Rob Janes</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.</p> <h2>AUTHOR</h2>
<p>The <i>Compress::Bzip2</i> module was originally written by Gawdi Azem <i>azemgi@rupert.informatik.uni-stuttgart.de</i>.</p>
<p>The first <i>Compress::Bzip2</i> module was written by Gawdi Azem <i>azemgi@rupert.informatik.uni-stuttgart.de</i>. It provided an interface to the in memory inflate and deflate routines.</p>
<p><i>Compress::Bzip2</i> was subsequently passed on to Marco Carnut <i>kiko@tempest.com.br</i> who shepherded it through to version 1.03, a set of changes which included upgrades to handle bzlib 1.0.2, and improvements to the in memory inflate and deflate routines. The streaming interface and error information were added by David Robins <i>dbrobins@davidrobins.net</i>.</p>
<p>Version 2 of <i>Compress::Bzip2</i> is due to Rob Janes, of arjay@cpan.org. This release is intended to give an interface close to that of Compress::Zlib. It's development forks from 1.00, not 1.03, so the streaming interface is not the same as that in 1.03, although apparently compatible as it passes the 1.03 test suite.</p>
<p>Minor subsequent fixes and releases were done by Reini Urban, rurban@cpan.org.</p> <h2>MODIFICATION HISTORY</h2>
<p>See the Changes file.</p>
<p>2.00 Second public release of <i>Compress::Bzip2</i>.</p>
