---
title: "Compress::Raw::Bzip2(3)"
name: "compress-raw-bzip2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compress-raw-bzip2/"
description: "Compress::Raw::Bzip2 – Low-Level Interface to bzip2 compression library"
---

<p>Compress::Raw::Bzip2 – Low-Level Interface to bzip2 compression library</p> <h2>SYNOPSIS</h2>
<pre><code>    use Compress::Raw::Bzip2 ;
    my ($bz, $status) = new Compress::Raw::Bzip2 [OPTS]
        or die "Cannot create bzip2 object: $bzerno\n";
    $status = $bz-&gt;bzdeflate($input, $output);
    $status = $bz-&gt;bzflush($output);
    $status = $bz-&gt;bzclose($output);
    my ($bz, $status) = new Compress::Raw::Bunzip2 [OPTS]
        or die "Cannot create bunzip2 object: $bzerno\n";
    $status = $bz-&gt;bzinflate($input, $output);
    my $version = Compress::Raw::Bzip2::bzlibversion();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Compress::Raw::Bzip2&quot; provides an interface to the in-memory compression/uncompression functions from the bzip2 compression library.</p>
<p>Although the primary purpose for the existence of &quot;Compress::Raw::Bzip2&quot; is for use by the &quot;IO::Compress::Bzip2&quot; and &quot;IO::Compress::Bunzip2&quot; modules, it can be used on its own for simple compression/uncompression tasks.</p> <h2>Compression</h2> <h3>($z, $status) = new Compress::Raw::Bzip2 $appendOutput, $blockSize100k, $workfactor;</h3>
<p>Creates a new compression object.</p>
<p>If successful, it will return the initialised compression object, $z and a $status of &quot;BZ_OK&quot; in a list context. In scalar context it returns the deflation object, $z, only.</p>
<p>If not successful, the returned compression object, $z, will be <i>undef</i> and $status will hold the a <i>bzip2</i> error code.</p>
<p>Below is a list of the valid options:</p>
<dl> 
<dt><b>$appendOutput</b><b></b></dt> 
<dd>Controls whether the compressed data is appended to the output buffer in the &quot;bzdeflate&quot;, &quot;bzflush&quot; and &quot;bzclose&quot; methods. <p>Defaults to 1.</p> </dd> 
<dt><b>$blockSize100k</b><b></b></dt> 
<dd>To quote the bzip2 documentation  <pre>    blockSize100k specifies the block size to be used for compression. It
    should be a value between 1 and 9 inclusive, and the actual block size
    used is 100000 x this figure. 9 gives the best compression but takes
    most memory.
    </pre> <p>Defaults to 1.</p> </dd> 
<dt><b>$workfactor</b><b></b></dt> 
<dd>To quote the bzip2 documentation  <pre>    This parameter controls how the compression phase behaves when
    presented with worst case, highly repetitive, input data. If
    compression runs into difficulties caused by repetitive data, the
    library switches from the standard sorting algorithm to a fallback
    algorithm. The fallback is slower than the standard algorithm by
    perhaps a factor of three, but always behaves reasonably, no matter how
    bad the input.
    Lower values of workFactor reduce the amount of effort the standard
    algorithm will expend before resorting to the fallback. You should set
    this parameter carefully; too low, and many inputs will be handled by
    the fallback algorithm and so compress rather slowly, too high, and
    your average-to-worst case compression times can become very large. The
    default value of 30 gives reasonable behaviour over a wide range of
    circumstances.
    Allowable values range from 0 to 250 inclusive. 0 is a special case,
    equivalent to using the default value of 30.
    </pre> <p>Defaults to 0.</p> </dd>
</dl> <h3>$status = $bz-&gt;bzdeflate($input, $output);</h3>
<p>Reads the contents of $input, compresses it and writes the compressed data to $output.</p>
<p>Returns &quot;BZ_RUN_OK&quot; on success and a &quot;bzip2&quot; error code on failure.</p>
<p>If &quot;appendOutput&quot; is enabled in the constructor for the bzip2 object, the compressed data will be appended to $output. If not enabled, $output will be truncated before the compressed data is written to it.</p> <h3>$status = $bz-&gt;bzflush($output);</h3>
<p>Flushes any pending compressed data to $output.</p>
<p>Returns &quot;BZ_RUN_OK&quot; on success and a &quot;bzip2&quot; error code on failure.</p> <h3>$status = $bz-&gt;bzclose($output);</h3>
<p>Terminates the compressed data stream and flushes any pending compressed data to $output.</p>
<p>Returns &quot;BZ_STREAM_END&quot; on success and a &quot;bzip2&quot; error code on failure.</p> <h3>Example</h3> <h2>Uncompression</h2> <h3>($z, $status) = new Compress::Raw::Bunzip2 $appendOutput, $consumeInput, $small, $verbosity, $limitOutput;</h3>
<p>If successful, it will return the initialised uncompression object, $z and a $status of &quot;BZ_OK&quot; in a list context. In scalar context it returns the deflation object, $z, only.</p>
<p>If not successful, the returned uncompression object, $z, will be <i>undef</i> and $status will hold the a <i>bzip2</i> error code.</p>
<p>Below is a list of the valid options:</p>
<dl> 
<dt><b>$appendOutput</b><b></b></dt> 
<dd>Controls whether the compressed data is appended to the output buffer in the &quot;bzinflate&quot;, &quot;bzflush&quot; and &quot;bzclose&quot; methods. <p>Defaults to 1.</p> </dd> 
<dt><b>$consumeInput</b><b></b></dt> 
 
<dt><b>$small</b><b></b></dt> 
<dd>To quote the bzip2 documentation  <pre>    If small is nonzero, the library will use an alternative decompression
    algorithm which uses less memory but at the cost of decompressing more
    slowly (roughly speaking, half the speed, but the maximum memory
    requirement drops to around 2300k).
    </pre> <p>Defaults to 0.</p> </dd> 
<dt><b>$limitOutput</b><b></b></dt> 
<dd>The &quot;LimitOutput&quot; option changes the behavior of the &quot;$i-&gt;bzinflate&quot; method so that the amount of memory used by the output buffer can be limited. <p>When &quot;LimitOutput&quot; is used the size of the output buffer used will either be the 16k or the amount of memory already allocated to $output, whichever is larger. Predicting the output size available is tricky, so don't rely on getting an exact output buffer size.</p> <p>When &quot;LimitOutout&quot; is not specified &quot;$i-&gt;bzinflate&quot; will use as much memory as it takes to write all the uncompressed data it creates by uncompressing the input buffer.</p> <p>If &quot;LimitOutput&quot; is enabled, the &quot;ConsumeInput&quot; option will also be enabled.</p> <p>This option defaults to false.</p> </dd> 
<dt><b>$verbosity</b><b></b></dt> 
<dd>This parameter is ignored. <p>Defaults to 0.</p> </dd>
</dl> <h3>$status = $z-&gt;bzinflate($input, $output);</h3>
<p>Uncompresses $input and writes the uncompressed data to $output.</p>
<p>Returns &quot;BZ_OK&quot; if the uncompression was successful, but the end of the compressed data stream has not been reached. Returns &quot;BZ_STREAM_END&quot; on successful uncompression and the end of the compression stream has been reached.</p>
<p>If &quot;consumeInput&quot; is enabled in the constructor for the bunzip2 object, $input will have all compressed data removed from it after uncompression. On &quot;BZ_OK&quot; return this will mean that $input will be an empty string; when &quot;BZ_STREAM_END&quot; $input will either be an empty string or will contain whatever data immediately followed the compressed data stream.</p>
<p>If &quot;appendOutput&quot; is enabled in the constructor for the bunzip2 object, the uncompressed data will be appended to $output. If not enabled, $output will be truncated before the uncompressed data is written to it.</p> <h2>Misc</h2> <h3>my $version = <b>Compress::Raw::Bzip2::bzlibversion()</b>;</h3>
<p>Returns the version of the underlying bzip2 library.</p> <h2>Constants</h2>
<p>The following bzip2 constants are exported by this module</p>

<pre>                BZ_RUN
                BZ_FLUSH
                BZ_FINISH
                BZ_OK
                BZ_RUN_OK
                BZ_FLUSH_OK
                BZ_FINISH_OK
                BZ_STREAM_END
                BZ_SEQUENCE_ERROR
                BZ_PARAM_ERROR
                BZ_MEM_ERROR
                BZ_DATA_ERROR
                BZ_DATA_ERROR_MAGIC
                BZ_IO_ERROR
                BZ_UNEXPECTED_EOF
                BZ_OUTBUFF_FULL
                BZ_CONFIG_ERROR
</pre> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/Compress-Raw-Bzip2/issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Compress-Raw-Bzip2&gt;.</p> <h2>SEE ALSO</h2>
<p>Compress::Zlib, IO::Compress::Gzip, IO::Uncompress::Gunzip, IO::Compress::Deflate, IO::Uncompress::Inflate, IO::Compress::RawDeflate, IO::Uncompress::RawInflate, IO::Compress::Bzip2, IO::Uncompress::Bunzip2, IO::Compress::Lzma, IO::Uncompress::UnLzma, IO::Compress::Xz, IO::Uncompress::UnXz, IO::Compress::Lzip, IO::Uncompress::UnLzip, IO::Compress::Lzop, IO::Uncompress::UnLzop, IO::Compress::Lzf, IO::Uncompress::UnLzf, IO::Compress::Zstd, IO::Uncompress::UnZstd, IO::Uncompress::AnyInflate, IO::Uncompress::AnyUncompress</p>
<p>IO::Compress::FAQ</p>
<p>File::GlobMapper, Archive::Zip, Archive::Tar, IO::Zlib</p>
<p>The primary site for the bzip2 program is &lt;https://sourceware.org/bzip2/&gt;.</p>
<p>See the module Compress::Bzip2</p> <h2>AUTHOR</h2>
<p>This module was written by Paul Marquess, &quot;pmqs@cpan.org&quot;.</p> <h2>MODIFICATION HISTORY</h2>
<p>See the Changes file.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2005-2026 Paul Marquess. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
