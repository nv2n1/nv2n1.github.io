---
title: "Compress::Raw::Lzma(3)"
name: "compress-raw-lzma"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compress-raw-lzma/"
description: "Compress::Raw::Lzma – Low-Level Perl Interface to lzma compression library"
---

<p>Compress::Raw::Lzma – Low-Level Perl Interface to lzma compression library</p> <h2>SYNOPSIS</h2>
<pre><code>    use Compress::Raw::Lzma ;
    # Encoders
    my ($lz, $status) = new Compress::Raw::Lzma::EasyEncoder [OPTS]
        or die "Cannot create lzma object: $status\n";
    my ($lz, $status) = new Compress::Raw::Lzma::AloneEncoder [OPTS]
        or die "Cannot create lzma object: $status\n";
    my ($lz, $status) = new Compress::Raw::Lzma::StreamEncoder [OPTS]
        or die "Cannot create lzma object: $status\n";
    my ($lz, $status) = new Compress::Raw::Lzma::RawEncoder [OPTS]
        or die "Cannot create lzma object: $status\n";
    $status = $lz-&gt;code($input, $output);
    $status = $lz-&gt;flush($output);
    # Decoders
    my ($lz, $status) = new Compress::Raw::Lzma::AloneDecoder [OPTS]
        or die "Cannot create lzma object: $status\n";
    my ($lz, $status) = new Compress::Raw::Lzma::AutoDecoder [OPTS]
        or die "Cannot create lzma object: $status\n";
    my ($lz, $status) = new Compress::Raw::Lzma::StreamDecoder [OPTS]
        or die "Cannot create lzma object: $status\n";
    my ($lz, $status) = new Compress::Raw::Lzma::RawDecoder [OPTS]
        or die "Cannot create lzma object: $status\n";
    $status = $lz-&gt;code($input, $output);
    my $version = Compress::Raw::Lzma::lzma_version_number();
    my $version = Compress::Raw::Lzma::lzma_version_string();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Compress::Raw::Lzma&quot; provides an interface to the in-memory compression/uncompression functions from the lzma compression library.</p>
<p>Although the primary purpose for the existence of &quot;Compress::Raw::Lzma&quot; is for use by the &quot;IO::Compress::Lzma&quot;, &quot;IO::Uncompress::UnLzma&quot;, &quot;IO::Compress::Xz&quot; and &quot;IO::Uncompress::UnXz&quot; modules, it can be used on its own for simple compression/uncompression tasks.</p>
<p>There are two functions, called &quot;code&quot; and &quot;flush&quot;, used in all the compression and uncompression interfaces defined in this module. By default both of these functions overwrites any data stored in its output buffer parameter. If you want to compress/uncompress to a single buffer, and have &quot;code&quot; and &quot;flush&quot; append to that buffer, enable the &quot;AppendOutput&quot; option when you create the compression/decompression object.</p> <h2>Compression</h2>
<p>There are four compression interfaces available in this module.</p>
<dl> 
<dt>Compress::Raw::Lzma::EasyEncoder</dt> 
 
<dt>Compress::Raw::Lzma::AloneEncoder</dt> 
 
<dt>Compress::Raw::Lzma::StreamEncoder</dt> 
 
<dt>Compress::Raw::Lzma::RawEncoder</dt> 

</dl> <h3>($z, $status) = new Compress::Raw::Lzma::EasyEncoder [OPTS];</h3>
<p>Creates a new <i>xz</i> compression object.</p>
<p>If successful, it will return the initialised compression object, $z and a $status of &quot;LZMA_OK&quot; in a list context. In scalar context it returns the deflation object, $z, only.</p>
<p>If not successful, the returned compression object, $z, will be <i>undef</i> and $status will hold the an <i>lzma</i> error code.</p>
<p>Below is a list of the valid options:</p>
<dl> 
<dt><b>Preset =&gt; </b><b>$preset</b></dt> 
<dd>Used to choose the compression preset. <p>Valid values are 0-9 and &quot;LZMA_PRESET_DEFAULT&quot;.</p> <p>0 is the fastest compression with the lowest memory usage and the lowest compression.</p> <p>9 is the slowest compression with the highest memory usage but with the best compression.</p> <p>Defaults to &quot;LZMA_PRESET_DEFAULT&quot;.</p> </dd> 
<dt><b>Extreme =&gt; 0|1</b></dt> 
<dd>Makes the compression a lot slower, but a small compression gain. <p>Defaults to 0.</p> </dd> 
<dt><b>Check =&gt; </b><b>$check</b></dt> 
<dd>Used to specify the integrity check used in the xz data stream. Valid values are &quot;LZMA_CHECK_NONE&quot;, &quot;LZMA_CHECK_CRC32&quot;, &quot;LZMA_CHECK_CRC64&quot;, &quot;LZMA_CHECK_SHA256&quot;. <p>Defaults to &quot;LZMA_CHECK_CRC32&quot;.</p> </dd> 
<dt><b>AppendOutput =&gt; 0|1</b></dt> 
<dd>Controls whether the compressed data is appended to the output buffer in the &quot;code&quot; and &quot;flush&quot; methods. <p>Defaults to 0. (Note in versions of this module prior to 2.072 the default value was incorrectly documented as 1).</p> </dd> 
<dt><b>BufSize =&gt; </b><b>$number</b></dt> 
<dd>Sets the initial size for the output buffer used by the &quot;$d-&gt;code&quot; method. If the buffer has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;. <p>Defaults to 16k.</p> </dd>
</dl> <h3>($z, $status) = new Compress::Raw::Lzma::AloneEncoder [OPTS];</h3>
<p>Creates a legacy <i>lzma</i> compression object. This format is also know as lzma_alone.</p>
<p>If successful, it will return the initialised compression object, $z and a $status of &quot;LZMA_OK&quot; in a list context. In scalar context it returns the deflation object, $z, only.</p>
<p>If not successful, the returned compression object, $z, will be <i>undef</i> and $status will hold the an <i>lzma</i> error code.</p>
<p>Below is a list of the valid options:</p>
<dl> 
<dt><b>Filter =&gt; </b><b>$filter</b></dt> 
<dd>The  $filter  option must be an object of type &quot;Lzma::Filter::Lzma1&quot;. See &quot;Lzma::Filter::Lzma&quot; in Compress::Raw::Lzma for a definition of &quot;Lzma::Filter::Lzma1&quot;. <p>If this option is not present an &quot;Lzma::Filter::Lzma1&quot; object with default values will be used.</p> </dd> 
<dt><b>AppendOutput =&gt; 0|1</b></dt> 
<dd>Controls whether the compressed data is appended to the output buffer in the &quot;code&quot; and &quot;flush&quot; methods. <p>Defaults to 0. (Note in versions of this module prior to 2.072 the default value was incorrectly documented as 1).</p> </dd> 
<dt><b>BufSize =&gt; </b><b>$number</b></dt> 
<dd>Sets the initial size for the output buffer used by the &quot;$d-&gt;code&quot; method. If the buffer has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;. <p>Defaults to 16k.</p> </dd>
</dl> <h3>($z, $status) = new Compress::Raw::Lzma::StreamEncoder [OPTS];</h3>
<p>Creates a <i>xz</i> compression object.</p>
<p>If successful, it will return the initialised compression object, $z and a $status of &quot;LZMA_OK&quot; in a list context. In scalar context it returns the deflation object, $z, only.</p>
<p>If not successful, the returned compression object, $z, will be <i>undef</i> and $status will hold the an <i>lzma</i> error code.</p>
<p>Below is a list of the valid options:</p>
<dl> 
<dt><b>Filter =&gt; </b><b>$filter</b></dt> 
 
<dt><b>Filter =&gt; [$filter1, </b><b>$filter2</b><b>,...]</b></dt> 
<dd>This option is used to change the bahaviour of the StreamEncoder by applying between one and &quot;LZMA_FILTERS_MAX&quot; filters to the data stream during compression. See &quot;Filters&quot; for more details on the available filters. <p>If this option is present it must either contain a single &quot;Lzma::Filter::Lzma&quot; filter object or an array reference containing between one and &quot;LZMA_FILTERS_MAX&quot; filter objects.</p> <p>If this option is not present an &quot;Lzma::Filter::Lzma2&quot; object with default values will be used.</p> </dd> 
<dt><b>Check =&gt; </b><b>$check</b></dt> 
<dd>Used to specify the integrity check used in the xz data stream. Valid values are &quot;LZMA_CHECK_NONE&quot;, &quot;LZMA_CHECK_CRC32&quot;, &quot;LZMA_CHECK_CRC64&quot;, &quot;LZMA_CHECK_SHA256&quot;. <p>Defaults to &quot;LZMA_CHECK_CRC32&quot;.</p> </dd> 
<dt><b>AppendOutput =&gt; 0|1</b></dt> 
<dd>Controls whether the compressed data is appended to the output buffer in the &quot;code&quot; and &quot;flush&quot; methods. <p>Defaults to 0. (Note in versions of this module prior to 2.072 the default value was incorrectly documented as 1).</p> </dd> 
<dt><b>BufSize =&gt; </b><b>$number</b></dt> 
<dd>Sets the initial size for the output buffer used by the &quot;$d-&gt;code&quot; method. If the buffer has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;. <p>Defaults to 16k.</p> </dd>
</dl> <h3>($z, $status) = new Compress::Raw::Lzma::RawEncoder [OPTS];</h3>
<p>Low level access to lzma.</p>
<p>If successful, it will return the initialised compression object, $z and a $status of &quot;LZMA_OK&quot; in a list context. In scalar context it returns the deflation object, $z, only.</p>
<p>If not successful, the returned compression object, $z, will be <i>undef</i> and $status will hold the an <i>lzma</i> error code.</p>
<p>Below is a list of the valid options:</p>
<dl> 
<dt><b>Filter =&gt; </b><b>$filter</b></dt> 
 
<dt><b>Filter =&gt; [$filter1, </b><b>$filter2</b><b>,...]</b></dt> 
<dd>This option is used to change the bahaviour of the RawEncoder by applying between one and &quot;LZMA_FILTERS_MAX&quot; filters to the data stream during compression. See &quot;Filters&quot; for more details on the available filters. <p>If this option is present it must either contain a single &quot;Lzma::Filter::Lzma&quot; filter object or an array reference containing between one and &quot;LZMA_FILTERS_MAX&quot; filter objects.</p> <p>If this option is not present an &quot;Lzma::Filter::Lzma2&quot; object with default values will be used.</p> </dd> 
<dt><b>AppendOutput =&gt; 0|1</b></dt> 
<dd>Controls whether the compressed data is appended to the output buffer in the &quot;code&quot; and &quot;flush&quot; methods. <p>Defaults to 0. (Note in versions of this module prior to 2.072 the default value was incorrectly documented as 1).</p> </dd> 
<dt><b>BufSize =&gt; </b><b>$number</b></dt> 
<dd>Sets the initial size for the output buffer used by the &quot;$d-&gt;code&quot; method. If the buffer has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;. <p>Defaults to 16k.</p> </dd> 
<dt><b>ForZip =&gt; 1/0</b></dt> 
<dd>This boolean option is used to enable prefixing the compressed data stream with an encoded copy of the filter properties. <p>Defaults to 0.</p> </dd>
</dl> <h3>$status = $lz-&gt;code($input, $output)</h3>
<p>Reads the contents of $input, compresses it and writes the compressed data to $output.</p>
<p>Returns &quot;LZMA_OK&quot; on success and an &quot;lzma&quot; error code on failure.</p>
<p>If &quot;appendOutput&quot; is enabled in the constructor for the lzma object, the compressed data will be appended to $output. If not enabled, $output will be truncated before the compressed data is written to it.</p> <h3>$status = $lz-&gt;flush($output, LZMA_FINISH);</h3>
<p>Flushes any pending compressed data to $output. By default it terminates the compressed data stream.</p>
<p>Returns &quot;LZMA_STREAM_END&quot; on success and an &quot;lzma&quot; error code on failure.</p> <h2>Compression examples</h2> <h3>Simple compression with EasyEncoder</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    my ($lz, $status) = Compress::Raw::Lzma::EasyEncoder-&gt;new(
        Preset =&gt; 6,
        Extreme =&gt; 0,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
    my $input = &quot;This is the data to compress &quot; x 100;
    my $compressed = '';
    $status = $lz-&gt;code($input, $compressed);
    die &quot;Compression failed: $status\n&quot; unless $status == LZMA_OK;
    $status = $lz-&gt;flush($compressed);
    die &quot;Flush failed: $status\n&quot; unless $status == LZMA_STREAM_END;
    print &quot;Original size: &quot;, length($input), &quot;\n&quot;;
    print &quot;Compressed size: &quot;, length($compressed), &quot;\n&quot;;
</pre> <h3>Streaming compression with AppendOutput</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    my ($lz, $status) = Compress::Raw::Lzma::EasyEncoder-&gt;new(
        AppendOutput =&gt; 1,
        Preset =&gt; LZMA_PRESET_DEFAULT,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
    my $compressed = '';
    # Compress data in chunks
    for my $chunk (&quot;Hello &quot;, &quot;world&quot;, &quot;!&quot;) {
        $status = $lz-&gt;code($chunk, $compressed);
        die &quot;Compression failed\n&quot; unless $status == LZMA_OK;
    }
    # Finish compression
    $status = $lz-&gt;flush($compressed);
    die &quot;Flush failed\n&quot; unless $status == LZMA_STREAM_END;
    print &quot;Compressed: &quot;, length($compressed), &quot; bytes\n&quot;;
</pre> <h3>Using custom filters with StreamEncoder</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # Create a custom LZMA2 filter
    my $filter = Lzma::Filter::Lzma2(
        DictSize =&gt; 1024 * 1024 * 8,  # 8MB dictionary
        Lc =&gt; 3,
        Lp =&gt; 0,
        Pb =&gt; 2,
        Mode =&gt; LZMA_MODE_NORMAL,
        Nice =&gt; 128,
        Mf =&gt; LZMA_MF_BT4,
        Depth =&gt; 512,
    );
    my ($lz, $status) = Compress::Raw::Lzma::StreamEncoder-&gt;new(
        Filter =&gt; $filter,
        Check =&gt; LZMA_CHECK_SHA256,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
    my $input = &quot;Custom filter example data&quot;;
    my $compressed = '';
    $status = $lz-&gt;code($input, $compressed);
    $status = $lz-&gt;flush(compressed);
</pre> <h3>Using multiple filters (BCJ + LZMA2)</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # Combine BCJ filter for x86 binaries with LZMA2 compression
    my @filters = (
        Lzma::Filter::X86(),      # BCJ filter for x86 code
        Lzma::Filter::Lzma2(),    # LZMA2 compression
    );
    my ($lz, $status) = Compress::Raw::Lzma::StreamEncoder-&gt;new(
        Filter =&gt; \@filters,
        Check =&gt; LZMA_CHECK_CRC64,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
    # ... compress binary data ...
</pre> <h2>Uncompression</h2>
<p>There are four uncompression interfaces available in this module.</p>
<dl> 
<dt>Compress::Raw::Lzma::AutoDecoder</dt> 
 
<dt>Compress::Raw::Lzma::AloneDecoder</dt> 
 
<dt>Compress::Raw::Lzma::StreamDecoder</dt> 
 
<dt>Compress::Raw::Lzma::RawDecoder</dt> 

</dl> <h3>($z, $status) = new Compress::Raw::Lzma::AutoDecoder [OPTS] ;</h3>
<p>Create an object that can uncompress any of the compressed data streams that can be created by this module.</p>
<p>If successful, it will return the initialised uncompression object, $z and a $status of &quot;LZMA_OK&quot; in a list context. In scalar context it returns the deflation object, $z, only.</p>
<p>If not successful, the returned uncompression object, $z, will be <i>undef</i> and $status will hold the an <i>lzma</i> error code.</p>
<p>Below is a list of the valid options:</p>
<dl> 
<dt><b>-MemLimit</b></dt> 
<dd>The number of bytes to use when uncompressing. <p>Default is unlimited.</p> </dd> 
<dt><b>-Bufsize</b></dt> 
<dd>Sets the initial size for the output buffer used by the &quot;$i-&gt;code&quot; method. If the output buffer in this method has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;. <p>Default is 16k.</p> </dd> 
<dt><b>-AppendOutput</b></dt> 
<dd>This option controls how data is written to the output buffer by the &quot;$i-&gt;code&quot; method. <p>If the option is set to false, the output buffer in the &quot;$i-&gt;code&quot; method will be truncated before uncompressed data is written to it.</p> <p>If the option is set to true, uncompressed data will be appended to the output buffer by the &quot;$i-&gt;code&quot; method.</p> <p>This option defaults to false.</p> </dd> 
<dt><b>-ConsumeInput</b></dt> 
<dd>If set to true, this option will remove compressed data from the input buffer of the &quot;$i-&gt;code&quot; method as the uncompression progresses. <p>This option can be useful when you are processing compressed data that is embedded in another file/buffer. In this case the data that immediately follows the compressed stream will be left in the input buffer.</p> <p>This option defaults to true.</p> </dd> 
<dt><b>-LimitOutput</b></dt> 
<dd>The &quot;LimitOutput&quot; option changes the behavior of the &quot;$i-&gt;code&quot; method so that the amount of memory used by the output buffer can be limited. <p>When &quot;LimitOutput&quot; is used the size of the output buffer used will either be the value of the &quot;Bufsize&quot; option or the amount of memory already allocated to $output, whichever is larger. Predicting the output size available is tricky, so don't rely on getting an exact output buffer size.</p> <p>When &quot;LimitOutout&quot; is not specified &quot;$i-&gt;code&quot; will use as much memory as it takes to write all the uncompressed data it creates by uncompressing the input buffer.</p> <p>If &quot;LimitOutput&quot; is enabled, the &quot;ConsumeInput&quot; option will also be enabled.</p> <p>This option defaults to false.</p> </dd>
</dl> <h3>($z, $status) = new Compress::Raw::Lzma::AloneDecoder [OPTS] ;</h3>
<p>Create an object that can uncompress an lzma_alone data stream.</p>
<p>If successful, it will return the initialised uncompression object, $z and a $status of &quot;LZMA_OK&quot; in a list context. In scalar context it returns the deflation object, $z, only.</p>
<p>If not successful, the returned uncompression object, $z, will be <i>undef</i> and $status will hold the an <i>lzma</i> error code.</p>
<p>Below is a list of the valid options:</p>
<dl> 
<dt><b>-MemLimit</b></dt> 
<dd>The number of bytes to use when uncompressing. <p>Default is unlimited.</p> </dd> 
<dt><b>-Bufsize</b></dt> 
<dd>Sets the initial size for the output buffer used by the &quot;$i-&gt;code&quot; method. If the output buffer in this method has to be reallocated to increase the size, it will grow in increments of &quot;Bufsize&quot;. <p>Default is 16k.</p> </dd> 
<dt><b>-AppendOutput</b></dt> 
<dd>This option controls how data is written to the output buffer by the &quot;$i-&gt;code&quot; method. <p>If the option is set to false, the output buffer in the &quot;$i-&gt;code&quot; method will be truncated before uncompressed data is written to it.</p> <p>If the option is set to true, uncompressed data will be appended to the output buffer by the &quot;$i-&gt;code&quot; method.</p> <p>This option defaults to false.</p> </dd> 
<dt><b>-ConsumeInput</b></dt> 
<dd>If set to true, this option will remove compressed data from the input buffer of the &quot;$i-&gt;code&quot; method as the uncompression progresses. <p>This option can be useful when you are processing compressed data that is embedded in another file/buffer. In this case the data that immediately follows the compressed stream will be left in the input buffer.</p> <p>This option defaults to true.</p> </dd> 
<dt><b>-LimitOutput</b></dt> 
<dd>The &quot;LimitOutput&quot; option changes the behavior of the &quot;$i-&gt;code&quot; method so that the amount of memory used by the output buffer can be limited. <p>When &quot;LimitOutput&quot; is used the size of the output buffer used will either be the value of the &quot;Bufsize&quot; option or the amount of memory already allocated to $output, whichever is larger. Predicting the output size available is tricky, so don't rely on getting an exact output buffer size.</p> <p>When &quot;LimitOutout&quot; is not specified &quot;$i-&gt;code&quot; will use as much memory as it takes to write all the uncompressed data it creates by uncompressing the input buffer.</p> <p>If &quot;LimitOutput&quot; is enabled, the &quot;ConsumeInput&quot; option will also be enabled.</p> <p>This option defaults to false.</p> </dd>
</dl> <h3>$status = $z-&gt;code($input, $output);</h3>
<p>Uncompresses $input and writes the uncompressed data to $output.</p>
<p>Returns &quot;LZMA_OK&quot; if the uncompression was successful, but the end of the compressed data stream has not been reached. Returns &quot;LZMA_STREAM_END&quot; on successful uncompression and the end of the compression stream has been reached.</p>
<p>If &quot;consumeInput&quot; is enabled in the constructor for the lzma object, $input will have all compressed data removed from it after uncompression. On &quot;LZMA_OK&quot; return this will mean that $input will be an empty string; when &quot;LZMA_STREAM_END&quot; $input will either be an empty string or will contain whatever data immediately followed the compressed data stream.</p>
<p>If &quot;appendOutput&quot; is enabled in the constructor for the lzma object, the uncompressed data will be appended to $output. If not enabled, $output will be truncated before the uncompressed data is written to it.</p> <h2>Uncompression examples</h2> <h3>Simple uncompression with AutoDecoder</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # $compressed contains xz/lzma compressed data
    my $compressed = ...;
    my ($lz, $status) = Compress::Raw::Lzma::AutoDecoder-&gt;new(
        AppendOutput =&gt; 1,
        ConsumeInput =&gt; 1,
    );
    die &quot;Cannot create decoder: $status\n&quot; unless $lz;
    my $uncompressed = '';
    $status = $lz-&gt;code($compressed, $uncompressed);
    die &quot;Decompression failed: $status\n&quot;
        unless $status == LZMA_STREAM_END;
    print &quot;Uncompressed size: &quot;, length($uncompressed), &quot;\n&quot;;
</pre> <h3>Streaming uncompression with LimitOutput</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    my ($lz, $status) = Compress::Raw::Lzma::AutoDecoder-&gt;new(
        LimitOutput =&gt; 1,
        ConsumeInput =&gt; 1,
        Bufsize =&gt; 4096,
    );
    die &quot;Cannot create decoder: $status\n&quot; unless $lz;
    # Process compressed data in chunks
    my $compressed = ...;  # your compressed data
    my $uncompressed = '';
    while (length($compressed) &gt; 0) {
        my $output = '';
        $status = $lz-&gt;code($compressed, $output);
        $uncompressed .= $output;
        last if $status == LZMA_STREAM_END;
        die &quot;Decompression error: $status\n&quot; unless $status == LZMA_OK;
    }
    print &quot;Total uncompressed: &quot;, length($uncompressed), &quot; bytes\n&quot;;
</pre> <h3>Uncompressing specific format with AloneDecoder</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # For legacy .lzma format (lzma_alone)
    my ($lz, $status) = Compress::Raw::Lzma::AloneDecoder-&gt;new(
        MemLimit =&gt; 128 * 1024 * 1024,  # 128 MB limit
        AppendOutput =&gt; 0,
    );
    die &quot;Cannot create decoder: $status\n&quot; unless $lz;
    my $compressed = ...;  # .lzma format data
    my $output = '';
    $status = $lz-&gt;code($compressed, $output);
    die &quot;Decompression failed: $status\n&quot;
        unless $status == LZMA_STREAM_END;
</pre> <h2>Filters</h2>
<p>A number of the Lzma compression interfaces (namely &quot;Compress::Raw::Lzma::StreamEncoder&quot; &amp; &quot;Compress::Raw::Lzma::AloneEncoder&quot;) and the raw lzma uncompression interface make use of filters. These filters are used to change the behaviour of compression (and raw uncompression).</p>
<p>All Lzma Filters are sub-classed from the &quot;Lzma::Filter&quot; base-class.</p> <h3>Lzma::Filter::Lzma</h3>
<p>The &quot;Lzma::Filter::Lzma&quot; class is the primary compression filter for LZMA algorithms. It provides fine-grained control over compression parameters.</p>
<p>There are two subclasses of &quot;Lzma::Filter::Lzma&quot;, namely &quot;Lzma::Filter::Lzma1&quot; and &quot;Lzma::Filter::Lzma2&quot;.</p>
<p>The former is typically used with &quot;Compress::Raw::Lzma::AloneEncoder&quot;. The latter with &quot;Compress::Raw::Lzma::StreamEncoder&quot;.</p>
<p>When using Lzma filters an &quot;Lzma::Filter::Lzma&quot; <i>must</i> be included and it <i>must</i> be the last filter in the chain. There can only be one &quot;Lzma::Filter::Lzma&quot; filter in any filter chain.</p>
<p>The &quot;Lzma::Filter::Lzma&quot; construction takes the following options.</p>
<dl> 
<dt>DictSize =&gt; $value</dt> 
<dd>Dictionary size in bytes. This controls how many bytes of the recently processed uncompressed data is kept in memory. The size of the dictionary must be at least &quot;LZMA_DICT_SIZE_MIN&quot;. <p>Defaults to &quot;LZMA_DICT_SIZE_DEFAULT&quot;.</p> </dd> 
<dt>PresetDict =&gt; $dict</dt> 
<dd>Provide an initial dictionary. This value is used to initialize the LZ77 history window. <p>This feature only works correctly with raw encoding and decoding. You may not be able to decode other formats that have been encoded with a preset dictionary.</p> <p>$dict should contain typical strings that occur in the files being compressed, with the most probably strings near the end fo the preset dictionary.</p> <p>If $dict is larger than &quot;DictSize&quot;, only the last &quot;DictSize&quot; bytes are processed.</p> </dd> 
<dt>Lc =&gt; $value</dt> 
<dd>Number of literal context bits. <p>How many of the highest bits of the previous uncompressed eight-bit byte (also known as `literal') are taken into account when predicting the bits of the next literal.</p> <p>$value must be a number between &quot;LZMA_LCLP_MIN&quot; and &quot;LZMA_LCLP_MAX&quot;.</p> <p>Note the sum of the &quot;Lc&quot; and &quot;Lp&quot; options cannot exceed 4.</p> <p>Defaults to &quot;LZMA_LC_DEFAULT&quot;.</p> </dd> 
<dt>Lp =&gt; $value</dt> 
<dd>Number of literal position bits. <p>How many of the lowest bits of the current position (number of bytes from the beginning of the uncompressed data) in the uncompressed data is taken into account when predicting the bits of the next literal (a single eight-bit byte).</p> <p>Defaults to &quot;LZMA_LP_DEFAULT&quot;.</p> </dd> 
<dt>Pb =&gt; $value</dt> 
<dd>Number of position bits <p>How many of the lowest bits of the current position in the uncompressed data is taken into account when estimating probabilities of matches. A match is a sequence of bytes for which a matching sequence is found from the dictionary and thus can be stored as distance-length pair.</p> <p>$value must be a number between &quot;LZMA_PB_MIN&quot; and &quot;LZMA_PB_MAX&quot;.</p> <p>Defaults to &quot;LZMA_PB_DEFAULT&quot;.</p> </dd> 
<dt>Mode =&gt; $value</dt> 
<dd>The Compression Mode. Valid values are &quot;LZMA_MODE_FAST&quot; and &quot;LZMA_MODE_NORMAL&quot;. <p>Defaults to &quot;LZMA_MODE_NORMAL&quot;.</p> </dd> 
<dt>Nice =&gt; $value</dt> 
<dd>Nice length of a match <p>Defaults to 64.</p> </dd> 
<dt>Mf =&gt; $value</dt> 
<dd>Defines which Match Finder to use. Valid values are &quot;LZMA_MF_HC3&quot; &quot;LZMA_MF_HC4&quot;, &quot;LZMA_MF_BT2&quot; &quot;LZMA_MF_BT3&quot; and &quot;LZMA_MF_BT4&quot;. <p>Defaults to &quot;LZMA_MF_BT4&quot;.</p> </dd> 
<dt>Depth =&gt; $value</dt> 
<dd>Maximum search depth in the match finder. <p>Defaults to 0.</p> </dd>
</dl> <h3>Lzma::Filter::BCJ</h3>
<p>The sub-classes of &quot;Lzma::Filter::BCJ&quot; are the Branch/Call/Jump conversion filters. These filters are used to rewrite executable binary code for a number of processor architectures. None of these classes take any options.</p>
<dl> 
<dt>Lzma::Filter::X86</dt> 
<dd>Filter for x86 binaries.</dd> 
<dt>Lzma::Filter::PowerPC</dt> 
<dd>Filter for Big endian PowerPC binaries.</dd> 
<dt>Lzma::Filter::IA64</dt> 
<dd>Filter for IA64 (Itanium) binaries.</dd> 
<dt>Lzma::Filter::ARM</dt> 
<dd>Filter for ARM binaries.</dd> 
<dt>Lzma::Filter::ARMThumb</dt> 
<dd>Filter for ARMThumb binaries.</dd> 
<dt>Lzma::Filter::Sparc</dt> 
<dd>Filter for Sparc binaries.</dd>
</dl> <h3>Lzma::Filter::Delta</h3>
<p>Usage is</p>

<pre>    Lzma::Filter::Delta [OPTS]
</pre>
<dl> 
<dt>Type =&gt; $type</dt> 
<dd>Defines the type of Delta calculation. The only available type (and therefore the default) is &quot;LZMA_DELTA_TYPE_BYTE&quot;,</dd> 
<dt>Distance =&gt; $value</dt> 
<dd>Defines the Delta Distance. $value must be a number between &quot;LZMA_DELTA_DIST_MIN&quot; and &quot;LZMA_DELTA_DIST_MAX&quot;. <p>Default is &quot;LZMA_DELTA_DIST_MIN&quot;.</p> </dd>
</dl> <h2>Filter examples</h2> <h3>Using LZMA2 filter with custom dictionary size</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # Create LZMA2 filter with large dictionary for better compression
    my $filter = Lzma::Filter::Lzma2(
        DictSize =&gt; 16 * 1024 * 1024,  # 16 MB dictionary
        Lc =&gt; 3,
        Lp =&gt; 0,
        Pb =&gt; 2,
    );
    my ($lz, $status) = Compress::Raw::Lzma::StreamEncoder-&gt;new(
        Filter =&gt; $filter,
        Check =&gt; LZMA_CHECK_CRC64,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
    my $input = &quot;Data to compress...&quot;;
    my $output = '';
    $lz-&gt;code($input, $output);
    $lz-&gt;flush($output);
</pre> <h3>Using LZMA1 filter for legacy .lzma format</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # LZMA1 is used for the legacy .lzma format
    my $filter = Lzma::Filter::Lzma1(
        DictSize =&gt; 8 * 1024 * 1024,
        Mode =&gt; LZMA_MODE_NORMAL,
        Mf =&gt; LZMA_MF_BT4,
        Nice =&gt; 273,
    );
    my ($lz, $status) = Compress::Raw::Lzma::AloneEncoder-&gt;new(
        Filter =&gt; $filter,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
</pre> <h3>Using preset-based LZMA2 filter</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # Use preset instead of manually configuring parameters
    # Preset 9 = maximum compression
    my $filter = Lzma::Filter::Lzma2::Preset(9 | LZMA_PRESET_EXTREME);
    my ($lz, $status) = Compress::Raw::Lzma::StreamEncoder-&gt;new(
        Filter =&gt; $filter,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
</pre> <h3>Combining Delta filter with LZMA2</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # Delta filter is useful for data with small changes between bytes
    # (e.g., uncompressed images, audio samples)
    my @filters = (
        Lzma::Filter::Delta(
            Type =&gt; LZMA_DELTA_TYPE_BYTE,
            Distance =&gt; 1,
        ),
        Lzma::Filter::Lzma2(
            DictSize =&gt; 8 * 1024 * 1024,
        ),
    );
    my ($lz, $status) = Compress::Raw::Lzma::StreamEncoder-&gt;new(
        Filter =&gt; \@filters,
        Check =&gt; LZMA_CHECK_CRC32,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
    # Compress image or audio data
    my $raw_data = ...;
    my $compressed = '';
    $lz-&gt;code($raw_data, $compressed);
    $lz-&gt;flush($compressed);
</pre> <h3>Using BCJ filter for x86 executable compression</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # BCJ (Branch/Call/Jump) filter optimizes compression of x86 binaries
    my @filters = (
        Lzma::Filter::X86(Offset =&gt; 0),
        Lzma::Filter::Lzma2(),
    );
    my ($lz, $status) = Compress::Raw::Lzma::StreamEncoder-&gt;new(
        Filter =&gt; \@filters,
        Check =&gt; LZMA_CHECK_SHA256,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
    # Read and compress x86 binary
    open my $fh, '&lt;', 'program.exe' or die $!;
    binmode $fh;
    my $binary = do { local $/; &lt;$fh&gt; };
    close $fh;
    my $compressed = '';
    $lz-&gt;code($binary, $compressed);
    $lz-&gt;flush($compressed);
    print &quot;Original: &quot;, length($binary), &quot; bytes\n&quot;;
    print &quot;Compressed: &quot;, length($compressed), &quot; bytes\n&quot;;
</pre> <h3>Using ARM filter for ARM binaries</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # For ARM executables
    my @filters = (
        Lzma::Filter::ARM(),
        Lzma::Filter::Lzma2(
            DictSize =&gt; 4 * 1024 * 1024,
        ),
    );
    my ($lz, $status) = Compress::Raw::Lzma::StreamEncoder-&gt;new(
        Filter =&gt; \@filters,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
</pre> <h3>Maximum compression with multiple filters</h3>
<pre>    use strict;
    use warnings;
    use Compress::Raw::Lzma;
    # Combine filters for maximum compression
    my @filters = (
        Lzma::Filter::Delta(Distance =&gt; 1),
        Lzma::Filter::Lzma2(
            DictSize =&gt; 64 * 1024 * 1024,  # 64 MB
            Lc =&gt; 4,
            Lp =&gt; 0,
            Pb =&gt; 2,
            Mode =&gt; LZMA_MODE_NORMAL,
            Nice =&gt; 273,
            Mf =&gt; LZMA_MF_BT4,
            Depth =&gt; 1024,
        ),
    );
    my ($lz, $status) = Compress::Raw::Lzma::StreamEncoder-&gt;new(
        Filter =&gt; \@filters,
        Check =&gt; LZMA_CHECK_SHA256,
    );
    die &quot;Cannot create encoder: $status\n&quot; unless $lz;
</pre> <h2>Misc</h2> <h3>my $version = <b>Compress::Raw::Lzma::lzma_version_number()</b>;</h3>
<p>Returns the version of the underlying lzma library this module is using at run-time as a number.</p> <h3>my $version = <b>Compress::Raw::Lzma::lzma_version_string()</b>;</h3>
<p>Returns the version of the underlying lzma library this module is using at run-time as a string.</p> <h3>my $version = <b>Compress::Raw::Lzma::LZMA_VERSION()</b>;</h3>
<p>Returns the version of the underlying lzma library this module was using at compile-time as a number.</p> <h3>my $version = <b>Compress::Raw::Lzma::LZMA_VERSION_STRING()</b>;</h3>
<p>Returns the version of the underlying lzma library this module was using at compile-time as a string.</p> <h2>Constants</h2>
<p>The following lzma constants are exported by this module.</p> <h3>Return/Status Codes</h3>
<dl> 
<dt>LZMA_OK</dt> 
<dd>Operation completed successfully.</dd> 
<dt>LZMA_STREAM_END</dt> 
<dd>End of stream was reached. The complete compressed data has been decoded/encoded.</dd> 
<dt>LZMA_NO_CHECK</dt> 
<dd>Input stream has no integrity check.</dd> 
<dt>LZMA_UNSUPPORTED_CHECK</dt> 
<dd>Cannot calculate the integrity check (not supported by this build).</dd> 
<dt>LZMA_GET_CHECK</dt> 
<dd>Integrity check type is now available.</dd> 
<dt>LZMA_MEM_ERROR</dt> 
<dd>Cannot allocate memory.</dd> 
<dt>LZMA_MEMLIMIT_ERROR</dt> 
<dd>Memory usage limit was reached.</dd> 
<dt>LZMA_FORMAT_ERROR</dt> 
<dd>File format not recognized.</dd> 
<dt>LZMA_OPTIONS_ERROR</dt> 
<dd>Invalid or unsupported options.</dd> 
<dt>LZMA_DATA_ERROR</dt> 
<dd>Data is corrupt.</dd> 
<dt>LZMA_BUF_ERROR</dt> 
<dd>No progress is possible (stream is truncated or corrupt).</dd> 
<dt>LZMA_PROG_ERROR</dt> 
<dd>Programming error (should never happen in correct usage).</dd>
</dl> <h3>Flush Modes</h3>
<dl> 
<dt>LZMA_RUN</dt> 
<dd>Continue coding. Used for normal operation.</dd> 
<dt>LZMA_SYNC_FLUSH</dt> 
<dd>Make all the input available at output. Not commonly used with LZMA.</dd> 
<dt>LZMA_FULL_FLUSH</dt> 
<dd>Finish encoding of the current Block. Not commonly used.</dd> 
<dt>LZMA_FINISH</dt> 
<dd>Finish the coding operation. All input must have been given to the encoder.</dd>
</dl> <h3>Integrity Check Types</h3>
<dl> 
<dt>LZMA_CHECK_NONE</dt> 
<dd>No Check is calculated.</dd> 
<dt>LZMA_CHECK_CRC32</dt> 
<dd>CRC32 using the polynomial from IEEE-802.3.</dd> 
<dt>LZMA_CHECK_CRC64</dt> 
<dd>CRC64 using the polynomial from ECMA-182.</dd> 
<dt>LZMA_CHECK_SHA256</dt> 
<dd>SHA-256 checksum.</dd> 
<dt>LZMA_CHECK_ID_MAX</dt> 
<dd>Maximum valid Check ID.</dd> 
<dt>LZMA_CHECK_SIZE_MAX</dt> 
<dd>Maximum size of any Check algorithm.</dd>
</dl> <h3>Preset and Compression Level</h3>
<dl> 
<dt>LZMA_PRESET_DEFAULT</dt> 
<dd>Default compression preset (currently 6).</dd> 
<dt>LZMA_PRESET_LEVEL_MASK</dt> 
<dd>Mask for preset level (0-9).</dd> 
<dt>LZMA_PRESET_EXTREME</dt> 
<dd>Extreme compression preset flag. Can be combined with preset level using bitwise OR (e.g., &quot;6 | LZMA_PRESET_EXTREME&quot;).</dd>
</dl> <h3>Stream Flags</h3>
<dl> 
<dt>LZMA_TELL_NO_CHECK</dt> 
<dd>Accept streams with no integrity check.</dd> 
<dt>LZMA_TELL_UNSUPPORTED_CHECK</dt> 
<dd>Accept streams with unsupported integrity check.</dd> 
<dt>LZMA_TELL_ANY_CHECK</dt> 
<dd>Accept any type of integrity check.</dd> 
<dt>LZMA_CONCATENATED</dt> 
<dd>Enable support for concatenated streams.</dd>
</dl> <h3>Match Finder Types</h3>
<dl> 
<dt>LZMA_MF_HC3</dt> 
<dd>Hash Chain with 3 byte hashing.</dd> 
<dt>LZMA_MF_HC4</dt> 
<dd>Hash Chain with 4 byte hashing.</dd> 
<dt>LZMA_MF_BT2</dt> 
<dd>Binary Tree with 2 byte hashing.</dd> 
<dt>LZMA_MF_BT3</dt> 
<dd>Binary Tree with 3 byte hashing.</dd> 
<dt>LZMA_MF_BT4</dt> 
<dd>Binary Tree with 4 byte hashing (default and recommended).</dd>
</dl> <h3>Compression Mode</h3>
<dl> 
<dt>LZMA_MODE_FAST</dt> 
<dd>Fast compression mode.</dd> 
<dt>LZMA_MODE_NORMAL</dt> 
<dd>Normal compression mode (default).</dd>
</dl> <h3>Dictionary and Parameter Limits</h3>
<dl> 
<dt>LZMA_DICT_SIZE_MIN</dt> 
<dd>Minimum dictionary size (4 KiB).</dd> 
<dt>LZMA_DICT_SIZE_DEFAULT</dt> 
<dd>Default dictionary size.</dd> 
<dt>LZMA_LCLP_MIN</dt> 
<dd>Minimum for lc and lp (0).</dd> 
<dt>LZMA_LCLP_MAX</dt> 
<dd>Maximum for lc and lp (4).</dd> 
<dt>LZMA_LC_DEFAULT</dt> 
<dd>Default number of literal context bits (3).</dd> 
<dt>LZMA_LP_DEFAULT</dt> 
<dd>Default number of literal position bits (0).</dd> 
<dt>LZMA_PB_MIN</dt> 
<dd>Minimum number of position bits (0).</dd> 
<dt>LZMA_PB_MAX</dt> 
<dd>Maximum number of position bits (4).</dd> 
<dt>LZMA_PB_DEFAULT</dt> 
<dd>Default number of position bits (2).</dd>
</dl> <h3>BCJ (Branch/Call/Jump) Filters</h3>
<p>Architecture-specific filters for executable code:</p>
<dl> 
<dt>LZMA_FILTER_X86</dt> 
<dd>Filter for x86 (32-bit and 64-bit) binaries.</dd> 
<dt>LZMA_FILTER_POWERPC</dt> 
<dd>Filter for Big endian PowerPC binaries.</dd> 
<dt>LZMA_FILTER_IA64</dt> 
<dd>Filter for IA-64 (Itanium) binaries.</dd> 
<dt>LZMA_FILTER_ARM</dt> 
<dd>Filter for ARM binaries.</dd> 
<dt>LZMA_FILTER_ARMTHUMB</dt> 
<dd>Filter for ARM-Thumb binaries.</dd> 
<dt>LZMA_FILTER_SPARC</dt> 
<dd>Filter for SPARC binaries.</dd>
</dl> <h3>Delta Filter</h3>
<dl> 
<dt>LZMA_FILTER_DELTA</dt> 
<dd>Delta filter ID.</dd> 
<dt>LZMA_DELTA_TYPE_BYTE</dt> 
<dd>Byte-wise delta calculation.</dd> 
<dt>LZMA_DELTA_DIST_MIN</dt> 
<dd>Minimum delta distance (1).</dd> 
<dt>LZMA_DELTA_DIST_MAX</dt> 
<dd>Maximum delta distance (256).</dd>
</dl> <h3>LZMA Filters</h3>
<dl> 
<dt>LZMA_FILTER_LZMA2</dt> 
<dd>LZMA2 filter (used in .xz format).</dd> 
<dt>LZMA_FILTERS_MAX</dt> 
<dd>Maximum number of filters in a chain (4).</dd>
</dl> <h3>Stream Header and Block</h3>
<dl> 
<dt>LZMA_STREAM_HEADER_SIZE</dt> 
<dd>Size of Stream Header (12 bytes).</dd> 
<dt>LZMA_BLOCK_HEADER_SIZE_MIN</dt> 
<dd>Minimum size of Block Header.</dd> 
<dt>LZMA_BLOCK_HEADER_SIZE_MAX</dt> 
<dd>Maximum size of Block Header.</dd> 
<dt>LZMA_BACKWARD_SIZE_MIN</dt> 
<dd>Minimum Backward Size.</dd>
</dl> <h3>Version Information</h3>
<dl> 
<dt>LZMA_VERSION</dt> 
<dd>Encoded version number of liblzma.</dd> 
<dt>LZMA_VERSION_MAJOR</dt> 
<dd>Major version number.</dd> 
<dt>LZMA_VERSION_MINOR</dt> 
<dd>Minor version number.</dd> 
<dt>LZMA_VERSION_PATCH</dt> 
<dd>Patch version number.</dd> 
<dt>LZMA_VERSION_STABILITY</dt> 
<dd>Stability indicator.</dd> 
<dt>LZMA_VERSION_STABILITY_STRING</dt> 
<dd>Stability as string (e.g., &quot;alpha&quot;, &quot;beta&quot;, &quot;stable&quot;).</dd> 
<dt>LZMA_VERSION_STRING</dt> 
<dd>Full version string.</dd>
</dl> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/Compress-Raw-Lzma/issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Compress-Raw-Lzma&gt;.</p> <h2>SEE ALSO</h2>
<p>Compress::Zlib, IO::Compress::Gzip, IO::Uncompress::Gunzip, IO::Compress::Deflate, IO::Uncompress::Inflate, IO::Compress::RawDeflate, IO::Uncompress::RawInflate, IO::Compress::Bzip2, IO::Uncompress::Bunzip2, IO::Compress::Lzma, IO::Uncompress::UnLzma, IO::Compress::Xz, IO::Uncompress::UnXz, IO::Compress::Lzip, IO::Uncompress::UnLzip, IO::Compress::Lzop, IO::Uncompress::UnLzop, IO::Compress::Lzf, IO::Uncompress::UnLzf, IO::Compress::Zstd, IO::Uncompress::UnZstd, IO::Uncompress::AnyInflate, IO::Uncompress::AnyUncompress</p>
<p>IO::Compress::FAQ</p>
<p>File::GlobMapper, Archive::Zip, Archive::Tar, IO::Zlib</p> <h2>AUTHOR</h2>
<p>This module was written by Paul Marquess, &quot;pmqs@cpan.org&quot;.</p> <h2>MODIFICATION HISTORY</h2>
<p>See the Changes file.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2005-2026 Paul Marquess. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
