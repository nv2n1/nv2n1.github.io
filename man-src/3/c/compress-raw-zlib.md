---
title: "Compress::Raw::Zlib(3)"
name: "compress-raw-zlib"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compress-raw-zlib/"
description: "Compress::Raw::Zlib – Low-Level Interface to zlib or zlib-ng compression library"
---

<p>Compress::Raw::Zlib – Low-Level Interface to zlib or zlib-ng compression library</p> <h2>SYNOPSIS</h2>
<pre><code>    use Compress::Raw::Zlib ;
    ($d, $status) = new Compress::Raw::Zlib::Deflate( [OPT] ) ;
    $status = $d-&gt;deflate($input, $output) ;
    $status = $d-&gt;flush($output [, $flush_type]) ;
    $d-&gt;deflateReset() ;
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
    $d-&gt;get_Bufsize();
    ($i, $status) = new Compress::Raw::Zlib::Inflate( [OPT] ) ;
    $status = $i-&gt;inflate($input, $output [, $eof]) ;
    $status = $i-&gt;inflateSync($input) ;
    $i-&gt;inflateReset() ;
    $i-&gt;dict_adler() ;
    $d-&gt;crc32() ;
    $d-&gt;adler32() ;
    $i-&gt;total_in() ;
    $i-&gt;total_out() ;
    $i-&gt;msg() ;
    $d-&gt;get_Bufsize();
    $crc = adler32($buffer [,$crc]) ;
    $crc = crc32($buffer [,$crc]) ;
    $crc = crc32_combine($crc1, $crc2, $len2);
    $adler = adler32_combine($adler1, $adler2, $len2);
    my $version = Compress::Raw::Zlib::zlib_version();
    my $flags = Compress::Raw::Zlib::zlibCompileFlags();
    is_zlib_native();
    is_zlibng_native();
    is_zlibng_compat();
    is_zlibng();</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Compress::Raw::Zlib</i> module provides a Perl interface to the <i>zlib</i> or <i>zlib-ng</i> compression libraries (see &quot;SEE ALSO&quot; for details about where to get <i>zlib</i> or <i>zlib-ng</i>).</p>
<p>In the text below all references to <i>zlib</i> are also applicable to <i>zlib-ng</i> unless otherwise stated.</p> <h2>Compress::Raw::Zlib::Deflate</h2>
<p>This section defines an interface that allows in-memory compression using the <i>deflate</i> interface provided by zlib.</p>
<p>Here is a definition of the interface available:</p> <h3><b>($d, </b><b>$status</b><b>) = new Compress::Raw::Zlib::Deflate( [OPT] ) </b></h3>
<p>Initialises a deflation object.</p>
<p>If you are familiar with the <i>zlib</i> library, it combines the features of the <i>zlib</i> functions &quot;deflateInit&quot;, &quot;deflateInit2&quot; and &quot;deflateSetDictionary&quot;.</p>
<p>If successful, it will return the initialised deflation object, $d and a $status of &quot;Z_OK&quot; in a list context. In scalar context it returns the deflation object, $d, only.</p>
<p>If not successful, the returned deflation object, $d, will be <i>undef</i> and $status will hold the a <i>zlib</i> error code.</p>
<p>The function optionally takes a number of named options specified as &quot;Name =&gt; value&quot; pairs. This allows individual options to be tailored without having to specify them all in the parameter list.</p>
<p>For backward compatibility, it is also possible to pass the parameters as a reference to a hash containing the name=&gt;value pairs.</p>
<p>Below is a list of the valid options:</p>
<dl> 
<dt><b>-Level</b></dt> 
<dd>Defines the compression level. Valid values are 0 through 9, &quot;Z_NO_COMPRESSION&quot;, &quot;Z_BEST_SPEED&quot;, &quot;Z_BEST_COMPRESSION&quot;, and &quot;Z_DEFAULT_COMPRESSION&quot;. <p>The default is &quot;Z_DEFAULT_COMPRESSION&quot;.</p> </dd> 
<dt><b>-Method</b></dt> 
<dd>Defines the compression method. The only valid value at present (and the default) is &quot;Z_DEFLATED&quot;.</dd> 
<dt><b>-WindowBits</b></dt> 
<dd>To compress an RFC 1950 data stream, set &quot;WindowBits&quot; to a positive number between 8 and 15. <p>To compress an RFC 1951 data stream, set &quot;WindowBits&quot; to &quot;-MAX_WBITS&quot;.</p> <p>To compress an RFC 1952 data stream (i.e. gzip), set &quot;WindowBits&quot; to &quot;WANT_GZIP&quot;.</p> <p>For a definition of the meaning and valid values for &quot;WindowBits&quot; refer to the <i>zlib</i> documentation for <i>deflateInit2</i>.</p> <p>Defaults to &quot;MAX_WBITS&quot;.</p> </dd> 
<dt><b>-MemLevel</b></dt> 
<dd>For a definition of the meaning and valid values for &quot;MemLevel&quot; refer to the <i>zlib</i> documentation for <i>deflateInit2</i>. <p>Defaults to MAX_MEM_LEVEL.</p> </dd> 
<dt><b>-Strategy</b></dt> 
<dd>Defines the strategy used to tune the compression. The valid values are &quot;Z_DEFAULT_STRATEGY&quot;, &quot;Z_FILTERED&quot;, &quot;Z_RLE&quot;, &quot;Z_FIXED&quot; and &quot;Z_HUFFMAN_ONLY&quot;. <p>The default is &quot;Z_DEFAULT_STRATEGY&quot;.</p> </dd> 
<dt><b>-Dictionary</b></dt> 
<dd>When a dictionary is specified <i>Compress::Raw::Zlib</i> will automatically call &quot;deflateSetDictionary&quot; directly after calling &quot;deflateInit&quot;. The Adler32 value for the dictionary can be obtained by calling the method &quot;$d-&gt;dict_adler()&quot;. <p>The default is no dictionary.</p> </dd> 
<dt><b>-Bufsize</b></dt> 
<dd>Sets the initial size for the output buffer used by the &quot;$d-&gt;deflate&quot; and &quot;$d-&gt;flush&quot; methods. If the buffer has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;. <p>The default buffer size is 4096.</p> </dd> 
<dt><b>-AppendOutput</b></dt> 
<dd>This option controls how data is written to the output buffer by the &quot;$d-&gt;deflate&quot; and &quot;$d-&gt;flush&quot; methods. <p>If the &quot;AppendOutput&quot; option is set to false, the output buffers in the &quot;$d-&gt;deflate&quot; and &quot;$d-&gt;flush&quot; methods will be truncated before uncompressed data is written to them.</p> <p>If the option is set to true, uncompressed data will be appended to the output buffer in the &quot;$d-&gt;deflate&quot; and &quot;$d-&gt;flush&quot; methods.</p> <p>This option defaults to false.</p> </dd> 
<dt><b>-CRC32</b></dt> 
<dd>If set to true, a crc32 checksum of the uncompressed data will be calculated. Use the &quot;$d-&gt;crc32&quot; method to retrieve this value. <p>This option defaults to false.</p> </dd> 
<dt><b>-ADLER32</b></dt> 
<dd>If set to true, an adler32 checksum of the uncompressed data will be calculated. Use the &quot;$d-&gt;adler32&quot; method to retrieve this value. <p>This option defaults to false.</p> </dd>
</dl>
<p>Here is an example of using the &quot;Compress::Raw::Zlib::Deflate&quot; optional parameter list to override the default buffer size and compression level. All other options will take their default values.</p>

<pre>    my $d = new Compress::Raw::Zlib::Deflate ( -Bufsize =&gt; 300,
                                               -Level   =&gt; Z_BEST_SPEED ) ;
</pre> <h3><b></b><b>$status</b><b> = </b><b>$d</b><b>-&gt;deflate($input, </b><b>$output</b><b>)</b></h3>
<p>Deflates the contents of $input and writes the compressed data to $output.</p>
<p>The $input and $output parameters can be either scalars or scalar references.</p>
<p>When finished, $input will be completely processed (assuming there were no errors). If the deflation was successful it writes the deflated data to $output and returns a status value of &quot;Z_OK&quot;.</p>
<p>On error, it returns a <i>zlib</i> error code.</p>
<p>If the &quot;AppendOutput&quot; option is set to true in the constructor for the $d object, the compressed data will be appended to $output. If it is false, $output will be truncated before any compressed data is written to it.</p>
<p><b>Note</b>: This method will not necessarily write compressed data to $output every time it is called. So do not assume that there has been an error if the contents of $output is empty on returning from this method. As long as the return code from the method is &quot;Z_OK&quot;, the deflate has succeeded.</p> <h3><b></b><b>$status</b><b> = </b><b>$d</b><b>-&gt;flush($output [, </b><b>$flush_type</b><b>]) </b></h3>
<p>Typically used to finish the deflation. Any pending output will be written to $output.</p>
<p>Returns &quot;Z_OK&quot; if successful.</p>
<p>Note that flushing can seriously degrade the compression ratio, so it should only be used to terminate a decompression (using &quot;Z_FINISH&quot;) or when you want to create a <i>full flush point</i> (using &quot;Z_FULL_FLUSH&quot;).</p>
<p>By default the &quot;flush_type&quot; used is &quot;Z_FINISH&quot;. Other valid values for &quot;flush_type&quot; are &quot;Z_NO_FLUSH&quot;, &quot;Z_PARTIAL_FLUSH&quot;, &quot;Z_SYNC_FLUSH&quot; and &quot;Z_FULL_FLUSH&quot;. It is strongly recommended that you only set the &quot;flush_type&quot; parameter if you fully understand the implications of what it does. See the &quot;zlib&quot; documentation for details.</p>
<p>If the &quot;AppendOutput&quot; option is set to true in the constructor for the $d object, the compressed data will be appended to $output. If it is false, $output will be truncated before any compressed data is written to it.</p> <h3><b></b><b>$status</b><b> = </b><b>$d</b><b>-&gt;deflateReset() </b></h3>
<p>This method will reset the deflation object $d. It can be used when you are compressing multiple data streams and want to use the same object to compress each of them. It should only be used once the previous data stream has been flushed successfully, i.e. a call to &quot;$d-&gt;flush(Z_FINISH)&quot; has returned &quot;Z_OK&quot;.</p>
<p>Returns &quot;Z_OK&quot; if successful.</p> <h3><b></b><b>$status</b><b> = </b><b>$d</b><b>-&gt;deflateParams([OPT])</b></h3>
<p>Change settings for the deflate object $d.</p>
<p>The list of the valid options is shown below. Options not specified will remain unchanged.</p>
<dl> 
<dt><b>-Level</b></dt> 
<dd>Defines the compression level. Valid values are 0 through 9, &quot;Z_NO_COMPRESSION&quot;, &quot;Z_BEST_SPEED&quot;, &quot;Z_BEST_COMPRESSION&quot;, and &quot;Z_DEFAULT_COMPRESSION&quot;.</dd> 
<dt><b>-Strategy</b></dt> 
<dd>Defines the strategy used to tune the compression. The valid values are &quot;Z_DEFAULT_STRATEGY&quot;, &quot;Z_FILTERED&quot; and &quot;Z_HUFFMAN_ONLY&quot;.</dd> 
<dt><b>-BufSize</b></dt> 
<dd>Sets the initial size for the output buffer used by the &quot;$d-&gt;deflate&quot; and &quot;$d-&gt;flush&quot; methods. If the buffer has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;.</dd>
</dl> <h3><b></b><b>$status</b><b> = </b><b>$d</b><b>-&gt;deflateTune($good_length, </b><b>$max_lazy</b><b>, </b><b>$nice_length</b><b>, </b><b>$max_chain</b><b>)</b></h3>
<p>Tune the internal settings for the deflate object $d. This option is only available if you are running zlib 1.2.2.3 or better.</p>
<p>Refer to the documentation in zlib.h for instructions on how to fly &quot;deflateTune&quot;.</p> <h3><b></b><b>$d</b><b>-&gt;dict_adler()</b></h3>
<p>Returns the adler32 value for the dictionary.</p> <h3><b></b><b>$d</b><b>-&gt;crc32()</b></h3>
<p>Returns the crc32 value for the uncompressed data to date.</p>
<p>If the &quot;CRC32&quot; option is not enabled in the constructor for this object, this method will always return 0;</p> <h3><b></b><b>$d</b><b>-&gt;adler32()</b></h3>
<p>Returns the adler32 value for the uncompressed data to date.</p> <h3><b></b><b>$d</b><b>-&gt;msg()</b></h3>
<p>Returns the last error message generated by zlib.</p> <h3><b></b><b>$d</b><b>-&gt;total_in()</b></h3>
<p>Returns the total number of bytes uncompressed bytes input to deflate.</p> <h3><b></b><b>$d</b><b>-&gt;total_out()</b></h3>
<p>Returns the total number of compressed bytes output from deflate.</p> <h3><b></b><b>$d</b><b>-&gt;get_Strategy()</b></h3>
<p>Returns the deflation strategy currently used. Valid values are &quot;Z_DEFAULT_STRATEGY&quot;, &quot;Z_FILTERED&quot; and &quot;Z_HUFFMAN_ONLY&quot;.</p> <h3><b></b><b>$d</b><b>-&gt;get_Level()</b></h3>
<p>Returns the compression level being used.</p> <h3><b></b><b>$d</b><b>-&gt;get_Bufsize()</b></h3>
<p>Returns the buffer size used to carry out the compression.</p> <h3>Example</h3>
<p>Here is a trivial example of using &quot;deflate&quot;. It simply reads standard input, deflates it and writes it to standard output.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Raw::Zlib ;
    binmode STDIN;
    binmode STDOUT;
    my $x = new Compress::Raw::Zlib::Deflate
       or die &quot;Cannot create a deflation stream\n&quot; ;
    my ($output, $status) ;
    while (&lt;&gt;)
    {
        $status = $x-&gt;deflate($_, $output) ;
        $status == Z_OK
            or die &quot;deflation failed\n&quot; ;
        print $output ;
    }
    $status = $x-&gt;flush($output) ;
    $status == Z_OK
        or die &quot;deflation failed\n&quot; ;
    print $output ;
</pre> <h2>Compress::Raw::Zlib::Inflate</h2>
<p>This section defines an interface that allows in-memory uncompression using the <i>inflate</i> interface provided by zlib.</p>
<p>Here is a definition of the interface:</p> <h3><b> ($i, </b><b>$status</b><b>) = new Compress::Raw::Zlib::Inflate( [OPT] ) </b></h3>
<p>Initialises an inflation object.</p>
<p>In a list context it returns the inflation object, $i, and the <i>zlib</i> status code ($status). In a scalar context it returns the inflation object only.</p>
<p>If successful, $i will hold the inflation object and $status will be &quot;Z_OK&quot;.</p>
<p>If not successful, $i will be <i>undef</i> and $status will hold the <i>zlib</i> error code.</p>
<p>The function optionally takes a number of named options specified as &quot;-Name =&gt; value&quot; pairs. This allows individual options to be tailored without having to specify them all in the parameter list.</p>
<p>For backward compatibility, it is also possible to pass the parameters as a reference to a hash containing the &quot;name=&gt;value&quot; pairs.</p>
<p>Here is a list of the valid options:</p>
<dl> 
<dt><b>-WindowBits</b></dt> 
<dd>To uncompress an RFC 1950 data stream, set &quot;WindowBits&quot; to a positive number between 8 and 15. <p>To uncompress an RFC 1951 data stream, set &quot;WindowBits&quot; to &quot;-MAX_WBITS&quot;.</p> <p>To uncompress an RFC 1952 data stream (i.e. gzip), set &quot;WindowBits&quot; to &quot;WANT_GZIP&quot;.</p> <p>To auto-detect and uncompress an RFC 1950 or RFC 1952 data stream (i.e. gzip), set &quot;WindowBits&quot; to &quot;WANT_GZIP_OR_ZLIB&quot;.</p> <p>For a full definition of the meaning and valid values for &quot;WindowBits&quot; refer to the <i>zlib</i> documentation for <i>inflateInit2</i>.</p> <p>Defaults to &quot;MAX_WBITS&quot;.</p> </dd> 
<dt><b>-Bufsize</b></dt> 
<dd>Sets the initial size for the output buffer used by the &quot;$i-&gt;inflate&quot; method. If the output buffer in this method has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;. <p>Default is 4096.</p> </dd> 
<dt><b>-Dictionary</b></dt> 
<dd>The default is no dictionary.</dd> 
<dt><b>-AppendOutput</b></dt> 
<dd>This option controls how data is written to the output buffer by the &quot;$i-&gt;inflate&quot; method. <p>If the option is set to false, the output buffer in the &quot;$i-&gt;inflate&quot; method will be truncated before uncompressed data is written to it.</p> <p>If the option is set to true, uncompressed data will be appended to the output buffer by the &quot;$i-&gt;inflate&quot; method.</p> <p>This option defaults to false.</p> </dd> 
<dt><b>-CRC32</b></dt> 
<dd>If set to true, a crc32 checksum of the uncompressed data will be calculated. Use the &quot;$i-&gt;crc32&quot; method to retrieve this value. <p>This option defaults to false.</p> </dd> 
<dt><b>-ADLER32</b></dt> 
<dd>If set to true, an adler32 checksum of the uncompressed data will be calculated. Use the &quot;$i-&gt;adler32&quot; method to retrieve this value. <p>This option defaults to false.</p> </dd> 
<dt><b>-ConsumeInput</b></dt> 
<dd>If set to true, this option will remove compressed data from the input buffer of the &quot;$i-&gt;inflate&quot; method as the inflate progresses. <p>This option can be useful when you are processing compressed data that is embedded in another file/buffer. In this case the data that immediately follows the compressed stream will be left in the input buffer.</p> <p>This option defaults to true.</p> </dd> 
<dt><b>-LimitOutput</b></dt> 
<dd>The &quot;LimitOutput&quot; option changes the behavior of the &quot;$i-&gt;inflate&quot; method so that the amount of memory used by the output buffer can be limited. <p>When &quot;LimitOutput&quot; is used the size of the output buffer used will either be the value of the &quot;Bufsize&quot; option or the amount of memory already allocated to $output, whichever is larger. Predicting the output size available is tricky, so don't rely on getting an exact output buffer size.</p> <p>When &quot;LimitOutout&quot; is not specified &quot;$i-&gt;inflate&quot; will use as much memory as it takes to write all the uncompressed data it creates by uncompressing the input buffer.</p> <p>If &quot;LimitOutput&quot; is enabled, the &quot;ConsumeInput&quot; option will also be enabled.</p> <p>This option defaults to false.</p> <p>See &quot;The LimitOutput option&quot; for a discussion on why &quot;LimitOutput&quot; is needed and how to use it.</p> </dd>
</dl>
<p>Here is an example of using an optional parameter to override the default buffer size.</p>

<pre>    my ($i, $status) = new Compress::Raw::Zlib::Inflate( -Bufsize =&gt; 300 ) ;
</pre> <h3><b> </b><b>$status</b><b> = </b><b>$i</b><b>-&gt;inflate($input, </b><b>$output</b><b> [,$eof]) </b></h3>
<p>Inflates the complete contents of $input and writes the uncompressed data to $output. The $input and $output parameters can either be scalars or scalar references.</p>
<p>Returns &quot;Z_OK&quot; if successful and &quot;Z_STREAM_END&quot; if the end of the compressed data has been successfully reached.</p>
<p>If not successful $status will hold the <i>zlib</i> error code.</p>
<p>If the &quot;ConsumeInput&quot; option has been set to true when the &quot;Compress::Raw::Zlib::Inflate&quot; object is created, the $input parameter is modified by &quot;inflate&quot;. On completion it will contain what remains of the input buffer after inflation. In practice, this means that when the return status is &quot;Z_OK&quot; the $input parameter will contain an empty string, and when the return status is &quot;Z_STREAM_END&quot; the $input parameter will contains what (if anything) was stored in the input buffer after the deflated data stream.</p>
<p>This feature is useful when processing a file format that encapsulates a compressed data stream (e.g. gzip, zip) and there is useful data immediately after the deflation stream.</p>
<p>If the &quot;AppendOutput&quot; option is set to true in the constructor for this object, the uncompressed data will be appended to $output. If it is false, $output will be truncated before any uncompressed data is written to it.</p>
<p>The $eof parameter needs a bit of explanation.</p>
<p>Prior to version 1.2.0, zlib assumed that there was at least one trailing byte immediately after the compressed data stream when it was carrying out decompression. This normally isn't a problem because the majority of zlib applications guarantee that there will be data directly after the compressed data stream. For example, both gzip (RFC 1950) and zip both define trailing data that follows the compressed data stream.</p>
<p>The $eof parameter only needs to be used if <b>all</b> of the following conditions apply</p>
<dl> 
<dt>1.</dt> 
<dd>You are either using a copy of zlib that is older than version 1.2.0 or you want your application code to be able to run with as many different versions of zlib as possible.</dd> 
<dt>2.</dt> 
<dd>You have set the &quot;WindowBits&quot; parameter to &quot;-MAX_WBITS&quot; in the constructor for this object, i.e. you are uncompressing a raw deflated data stream (RFC 1951).</dd> 
<dt>3.</dt> 
<dd>There is no data immediately after the compressed data stream.</dd>
</dl>
<p>If <b>all</b> of these are the case, then you need to set the $eof parameter to true on the final call (and only the final call) to &quot;$i-&gt;inflate&quot;.</p>
<p>If you have built this module with zlib &gt;= 1.2.0, the $eof parameter is ignored. You can still set it if you want, but it won't be used behind the scenes.</p> <h3><b></b><b>$status</b><b> = </b><b>$i</b><b>-&gt;inflateSync($input)</b></h3>
<p>This method can be used to attempt to recover good data from a compressed data stream that is partially corrupt. It scans $input until it reaches either a <i>full flush point</i> or the end of the buffer.</p>
<p>If a <i>full flush point</i> is found, &quot;Z_OK&quot; is returned and $input will be have all data up to the flush point removed. This data can then be passed to the &quot;$i-&gt;inflate&quot; method to be uncompressed.</p>
<p>Any other return code means that a flush point was not found. If more data is available, &quot;inflateSync&quot; can be called repeatedly with more compressed data until the flush point is found.</p>
<p>Note <i>full flush points</i> are not present by default in compressed data streams. They must have been added explicitly when the data stream was created by calling &quot;Compress::Deflate::flush&quot; with &quot;Z_FULL_FLUSH&quot;.</p> <h3><b></b><b>$status</b><b> = </b><b>$i</b><b>-&gt;inflateReset() </b></h3>
<p>This method will reset the inflation object $i. It can be used when you are uncompressing multiple data streams and want to use the same object to uncompress each of them.</p>
<p>Returns &quot;Z_OK&quot; if successful.</p> <h3><b></b><b>$i</b><b>-&gt;dict_adler()</b></h3>
<p>Returns the adler32 value for the dictionary.</p> <h3><b></b><b>$i</b><b>-&gt;crc32()</b></h3>
<p>Returns the crc32 value for the uncompressed data to date.</p>
<p>If the &quot;CRC32&quot; option is not enabled in the constructor for this object, this method will always return 0;</p> <h3><b></b><b>$i</b><b>-&gt;adler32()</b></h3>
<p>Returns the adler32 value for the uncompressed data to date.</p>
<p>If the &quot;ADLER32&quot; option is not enabled in the constructor for this object, this method will always return 0;</p> <h3><b></b><b>$i</b><b>-&gt;msg()</b></h3>
<p>Returns the last error message generated by zlib.</p> <h3><b></b><b>$i</b><b>-&gt;total_in()</b></h3>
<p>Returns the total number of bytes compressed bytes input to inflate.</p> <h3><b></b><b>$i</b><b>-&gt;total_out()</b></h3>
<p>Returns the total number of uncompressed bytes output from inflate.</p> <h3><b></b><b>$d</b><b>-&gt;get_Bufsize()</b></h3>
<p>Returns the buffer size used to carry out the decompression.</p> <h3>Examples</h3>
<p>Here is an example of using &quot;inflate&quot;.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Raw::Zlib;
    my $x = new Compress::Raw::Zlib::Inflate()
       or die &quot;Cannot create a inflation stream\n&quot; ;
    my $input = '' ;
    binmode STDIN;
    binmode STDOUT;
    my ($output, $status) ;
    while (read(STDIN, $input, 4096))
    {
        $status = $x-&gt;inflate($input, $output) ;
        print $output ;
        last if $status != Z_OK ;
    }
    die &quot;inflation failed\n&quot;
        unless $status == Z_STREAM_END ;
</pre>
<p>The next example show how to use the &quot;LimitOutput&quot; option. Notice the use of two nested loops in this case. The outer loop reads the data from the input source - STDIN and the inner loop repeatedly calls &quot;inflate&quot; until $input is exhausted, we get an error, or the end of the stream is reached. One point worth remembering is by using the &quot;LimitOutput&quot; option you also get &quot;ConsumeInput&quot; set as well - this makes the code below much simpler.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Raw::Zlib;
    my $x = new Compress::Raw::Zlib::Inflate(LimitOutput =&gt; 1)
       or die &quot;Cannot create a inflation stream\n&quot; ;
    my $input = '' ;
    binmode STDIN;
    binmode STDOUT;
    my ($output, $status) ;
  OUTER:
    while (read(STDIN, $input, 4096))
    {
        do
        {
            $status = $x-&gt;inflate($input, $output) ;
            print $output ;
            last OUTER
                unless $status == Z_OK || $status == Z_BUF_ERROR ;
        }
        while length $input;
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
<p>These functions allow checksums to be merged. Refer to the <i>zlib</i> documentation for more details.</p> <h2>Misc</h2> <h3>my $version = <b>Compress::Raw::Zlib::zlib_version()</b>;</h3>
<p>Returns the version of the <i>zlib</i> library if this module has been built with the <i>zlib</i> library. If this module has been built with <i>zlib-ng</i> in native mode, this function will return a empty string. If this module has been built with <i>zlib-ng</i> in compat mode, this function will return the Izlib&gt; API version that <i>zlib-ng</i> is supporting.</p> <h3>my $version = <b>Compress::Raw::Zlib::zlibng_version()</b>;</h3>
<p>Returns the version of the zlib-ng library if this module has been built with the <i>zlib-ng</i> library. If this module has been built with <i>zlib</i>, this function will return a empty string.</p> <h3>my $flags = <b>Compress::Raw::Zlib::zlibCompileFlags()</b>;</h3>
<p>Returns the flags indicating compile-time options that were used to build the zlib or zlib-ng library. See the zlib documentation for a description of the flags returned by &quot;zlibCompileFlags&quot;.</p>
<p>Note that when the zlib sources are built along with this module the &quot;sprintf&quot; flags (bits 24, 25 and 26) should be ignored.</p>
<p>If you are using zlib 1.2.0 or older, &quot;zlibCompileFlags&quot; will return 0.</p> <h3><b>is_zlib_native()</b>; =head2 <b>is_zlibng_native()</b>; =head2 <b>is_zlibng_compat()</b>; =head2 <b>is_zlibng()</b>;</h3>
<p>These function can use used to check if &quot;Compress::Raw::Zlib&quot; was been built with <i>zlib</i> or <i>zlib-ng</i>.</p>
<p>The function &quot;is_zlib_native&quot; returns true if &quot;Compress::Raw::Zlib&quot; was built with <i>zlib</i>. The function &quot;is_zlibng&quot; returns true if &quot;Compress::Raw::Zlib&quot; was built with <i>zlib-ng</i>.</p>
<p>The <i>zlib-ng</i> library has an option to build with a zlib-compataible API. The c&lt;is_zlibng_compat&gt; function retuens true if zlib-ng has ben built with this API.</p>
<p>Finally, &quot;is_zlibng_native&quot; returns true if <i>zlib-ng</i> was built with its native API.</p> <h2>The LimitOutput option.</h2>
<p>By default &quot;$i-&gt;inflate($input, $output)&quot; will uncompress <i>all</i> data in $input and write <i>all</i> of the uncompressed data it has generated to $output. This makes the interface to &quot;inflate&quot; much simpler - if the method has uncompressed $input successfully <i>all</i> compressed data in $input will have been dealt with. So if you are reading from an input source and uncompressing as you go the code will look something like this</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Raw::Zlib;
    my $x = new Compress::Raw::Zlib::Inflate()
       or die &quot;Cannot create a inflation stream\n&quot; ;
    my $input = '' ;
    my ($output, $status) ;
    while (read(STDIN, $input, 4096))
    {
        $status = $x-&gt;inflate($input, $output) ;
        print $output ;
        last if $status != Z_OK ;
    }
    die &quot;inflation failed\n&quot;
        unless $status == Z_STREAM_END ;
</pre>
<p>The points to note are</p>
<ul> <li>The main processing loop in the code handles reading of compressed data from STDIN.</li> <li>The status code returned from &quot;inflate&quot; will only trigger termination of the main processing loop if it isn't &quot;Z_OK&quot;. When &quot;LimitOutput&quot; has not been used the &quot;Z_OK&quot; status means that the end of the compressed data stream has been reached or there has been an error in uncompression.</li> <li>After the call to &quot;inflate&quot; <i>all</i> of the uncompressed data in $input will have been processed. This means the subsequent call to &quot;read&quot; can overwrite it's contents without any problem.</li>
</ul>
<p>For most use-cases the behavior described above is acceptable (this module and it's predecessor, &quot;Compress::Zlib&quot;, have used it for over 10 years without an issue), but in a few very specific use-cases the amount of memory required for $output can prohibitively large. For example, if the compressed data stream contains the same pattern repeated thousands of times, a relatively small compressed data stream can uncompress into hundreds of megabytes. Remember &quot;inflate&quot; will keep allocating memory until <i>all</i> the uncompressed data has been written to the output buffer - the size of $output is unbounded.</p>
<p>The &quot;LimitOutput&quot; option is designed to help with this use-case.</p>
<p>The main difference in your code when using &quot;LimitOutput&quot; is having to deal with cases where the $input parameter still contains some uncompressed data that &quot;inflate&quot; hasn't processed yet. The status code returned from &quot;inflate&quot; will be &quot;Z_OK&quot; if uncompression took place and &quot;Z_BUF_ERROR&quot; if the output buffer is full.</p>
<p>Below is typical code that shows how to use &quot;LimitOutput&quot;.</p>

<pre>    use strict ;
    use warnings ;
    use Compress::Raw::Zlib;
    my $x = new Compress::Raw::Zlib::Inflate(LimitOutput =&gt; 1)
       or die &quot;Cannot create a inflation stream\n&quot; ;
    my $input = '' ;
    binmode STDIN;
    binmode STDOUT;
    my ($output, $status) ;
  OUTER:
    while (read(STDIN, $input, 4096))
    {
        do
        {
            $status = $x-&gt;inflate($input, $output) ;
            print $output ;
            last OUTER
                unless $status == Z_OK || $status == Z_BUF_ERROR ;
        }
        while length $input;
    }
    die &quot;inflation failed\n&quot;
        unless $status == Z_STREAM_END ;
</pre>
<p>Points to note this time:</p>
<ul> <li>There are now two nested loops in the code: the outer loop for reading the compressed data from STDIN, as before; and the inner loop to carry out the uncompression.</li> <li>There are two exit points from the inner uncompression loop. <p>Firstly when &quot;inflate&quot; has returned a status other than &quot;Z_OK&quot; or &quot;Z_BUF_ERROR&quot;. This means that either the end of the compressed data stream has been reached (&quot;Z_STREAM_END&quot;) or there is an error in the compressed data. In either of these cases there is no point in continuing with reading the compressed data, so both loops are terminated.</p> <p>The second exit point tests if there is any data left in the input buffer, $input - remember that the &quot;ConsumeInput&quot; option is automatically enabled when &quot;LimitOutput&quot; is used. When the input buffer has been exhausted, the outer loop can run again and overwrite a now empty $input.</p> </li>
</ul> <h2>ACCESSING ZIP FILES</h2>
<p>Although it is possible (with some effort on your part) to use this module to access .zip files, there are other perl modules available that will do all the hard work for you. Check out &quot;Archive::Zip&quot;, &quot;Archive::Zip::SimpleZip&quot;, &quot;IO::Compress::Zip&quot; and &quot;IO::Uncompress::Unzip&quot;.</p> <h2>FAQ</h2> <h3>Compatibility with Unix compress/uncompress.</h3>
<p>This module is not compatible with Unix &quot;compress&quot;.</p>
<p>If you have the &quot;uncompress&quot; program available, you can use this to read compressed files</p>

<pre>    open F, &quot;uncompress -c $filename |&quot;;
    while (&lt;F&gt;)
    {
        ...
</pre>
<p>Alternatively, if you have the &quot;gunzip&quot; program available, you can use this to read compressed files</p>

<pre>    open F, &quot;gunzip -c $filename |&quot;;
    while (&lt;F&gt;)
    {
        ...
</pre>
<p>and this to write compress files, if you have the &quot;compress&quot; program available</p>

<pre>    open F, &quot;| compress -c $filename &quot;;
    print F &quot;data&quot;;
    ...
    close F ;
</pre> <h3>Accessing .tar.Z files</h3>
<p>See previous FAQ item.</p>
<p>If the &quot;Archive::Tar&quot; module is installed and either the &quot;uncompress&quot; or &quot;gunzip&quot; programs are available, you can use one of these workarounds to read &quot;.tar.Z&quot; files.</p>
<p>Firstly with &quot;uncompress&quot;</p>

<pre>    use strict;
    use warnings;
    use Archive::Tar;
    open F, &quot;uncompress -c $filename |&quot;;
    my $tar = Archive::Tar-&gt;new(*F);
    ...
</pre>
<p>and this with &quot;gunzip&quot;</p>

<pre>    use strict;
    use warnings;
    use Archive::Tar;
    open F, &quot;gunzip -c $filename |&quot;;
    my $tar = Archive::Tar-&gt;new(*F);
    ...
</pre>
<p>Similarly, if the &quot;compress&quot; program is available, you can use this to write a &quot;.tar.Z&quot; file</p>

<pre>    use strict;
    use warnings;
    use Archive::Tar;
    use IO::File;
    my $fh = new IO::File &quot;| compress -c &gt;$filename&quot;;
    my $tar = Archive::Tar-&gt;new();
    ...
    $tar-&gt;write($fh);
    $fh-&gt;close ;
</pre> <h3>Zlib Library Version Support</h3>
<p>By default &quot;Compress::Raw::Zlib&quot; will build with a private copy of version 1.2.5 of the zlib library. (See the <i>README</i> file for details of how to override this behaviour)</p>
<p>If you decide to use a different version of the zlib library, you need to be aware of the following issues</p>
<ul> <li>First off, you must have zlib 1.0.5 or better.</li> <li>You need to have zlib 1.2.1 or better if you want to use the &quot;-Merge&quot; option with &quot;IO::Compress::Gzip&quot;, &quot;IO::Compress::Deflate&quot; and &quot;IO::Compress::RawDeflate&quot;.</li>
</ul> <h2>CONSTANTS</h2>
<p>All the <i>zlib</i> constants are automatically imported when you make use of <i>Compress::Raw::Zlib</i>.</p> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/Compress-Raw-Zlib/issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Compress-Raw-Zlib&gt;.</p> <h2>SEE ALSO</h2>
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
