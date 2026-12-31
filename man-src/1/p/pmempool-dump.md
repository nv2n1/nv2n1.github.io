---

title: "pmempool-dump(1)"
name: "pmempool-dump"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmempool-dump/"
description: "pmempool-dump – dump user data from persistent memory pool"
---

<p><b>pmempool-dump</b> - dump user data from persistent memory pool</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>$ pmempool dump [&lt;options&gt;] &lt;file&gt;
    </pre> </dd>
</dl><h2>NOTE</h2> <p>NOTICE: The <b>libpmemblk</b> and <b>libpmemlog</b> libraries are deprecated since PMDK 1.13.0 release.</p> <h2>DESCRIPTION</h2>
<p>The <b>pmempool</b> invoked with <i>dump</i> command dumps user data from specified pool file. The output format may be either binary or hexadecimal.</p>
<p>By default the output format is hexadecimal.</p>
<p>By default data is dumped to standard output. It is possible to dump data to other file by specifying <b>-o</b> option. In this case data will be appended to this file.</p>
<p>Using <b>-r</b> option you can specify number of blocks/bytes/data chunks using special text format. See <b>RANGE</b> section for details.</p> <h3>Available options:</h3>
<p>-b, --binary</p>
<p>Dump data in binary format.</p>
<p>-r, --range &lt;range&gt;</p>
<p>Range of pool file to dump. This may be number of blocks for <b>blk</b> pool type or either number of bytes or number of data chunks for <b>log</b> pool type.</p>
<p>-c, --chunk &lt;size&gt;</p>
<p>Size of chunk for <b>log</b> pool type. See <b>pmemlog_walk</b>(3) in <b>libpmemlog</b>(7) for details.</p>
<p>-o, --output &lt;file&gt;</p>
<p>Name of output file.</p>
<p>-h, --help</p>
<p>Display help message and exit.</p> <h2>RANGE</h2>
<p>Using <b>-r</b>, <b>–range</b> option it is possible to dump only a range of user data. This section describes valid format of <i>&lt;range&gt;</i> string.</p>
<p>You can specify multiple ranges separated by commas.</p>
<p>&lt;first&gt;-&lt;last&gt;</p>
<p>All blocks/bytes/data chunks from <i>&lt;first&gt;</i> to <i>&lt;last&gt;</i> will be dumped.</p>
<p>-&lt;last&gt;</p>
<p>All blocks/bytes/data chunks up to <i>&lt;last&gt;</i> will be dumped.</p>
<p>&lt;first&gt;-</p>
<p>All blocks/bytes/data chunks starting from <i>&lt;first&gt;</i> will be dumped.</p>
<p>&lt;number&gt;</p>
<p>Only <i>&lt;number&gt;</i> block/byte/data chunk will be dumped.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>$ pmempool dump pool.bin
    </pre> </dd>
</dl>
<p>Dump user data from pool.bin file to standard output</p>
<dl> 
 
<dd> <pre>$ pmempool dump -o output.bin -r1,10-100 pool_blk.bin
    </pre> </dd>
</dl>
<p>Dump block number 1 and blocks from 10 to 100 from pool_blk.bin containing pmem blk pool to output.bin file</p>
<dl> 
 
<dd> <pre>$ pmempool dump -r 1K-2K pool.bin
    </pre> </dd>
</dl>
<p>Dump data form 1K to 2K from pool.bin file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmempool/">pmempool</a></b>(1), <b>libpmemblk</b>(7), <b>libpmemlog</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
