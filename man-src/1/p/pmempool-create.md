---

title: "pmempool-create(1)"
name: "pmempool-create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmempool-create/"
description: "pmempool-create – create a persistent memory pool"
---

<p><b>pmempool-create</b> - create a persistent memory pool</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>$ pmempool create [&lt;options&gt;] [&lt;type&gt;] [&lt;bsize&gt;] &lt;file&gt;
    </pre> </dd>
</dl><h2>NOTE</h2> <p>NOTICE: The <b>libpmemblk</b> and <b>libpmemlog</b> libraries are deprecated since PMDK 1.13.0 release.</p> <h2>DESCRIPTION</h2>
<p>The <b>pmempool</b> invoked with <i>create</i> command creates a pool file of specified type. Depending on a pool type it is possible to provide more properties of pool.</p>
<p>Valid pool types are: <b>blk</b>, <b>log</b> and <b>obj</b> which stands for <i>pmemblk</i>, <i>pmemlog</i> and <i>pmemobj</i> pools respectively. By default the pool file is created with <i>minimum</i> allowed size for specified pool type. The minimum sizes for <b>blk</b>, <b>log</b> and <b>obj</b> pool types are <b>PMEMBLK_MIN_POOL</b>, <b>PMEMLOG_MIN_POOL</b> and <b>PMEMOBJ_MIN_POOL</b> respectively. See <b>libpmemblk</b>(7), <b>libpmemlog</b>(7) and <b>libpmemobj</b>(7) for details.</p>
<p>For <i>pmemblk</i> pool type block size <i>&lt;bsize&gt;</i> is a required argument.</p>
<p>In order to set custom size of pool use <b>-s</b> option, or use <b>-M</b> option to create a pool of maximum available size on underlying file system.</p>
<p>The <i>size</i> argument may be passed in format that permits only the upper-case character for byte - B as specified in IEC 80000-13, IEEE 1541 and the Metric Interchange Format. Standards accept SI units with obligatory B - kB, MB, GB, ... which means multiplier by 1000 and IEC units with optional “iB” - KiB, MiB, GiB, ..., K, M, G, ... - which means multiplier by 1024.</p> <h3>Available options:</h3>
<p>-s, --size &lt;size&gt;</p>
<p>Size of pool file.</p>
<p>-M, --max-size</p>
<p>Set size of pool to available space of underlying file system.</p>
<p>-m, --mode &lt;octal&gt;</p>
<p>Set permissions to (the default is 0664) when creating the files. If the file already exist the permissions are not changed.</p>
<p>-i, --inherit &lt;file&gt;</p>
<p>Create a new pool of the same size and other properties as <i>&lt;file&gt;</i>.</p>
<p>-b, --clear-bad-blocks</p>
<p>Clear bad blocks in existing files.</p>
<p>-f, --force</p>
<p>Remove the pool before creating.</p>
<p>-v, --verbose</p>
<p>Increase verbosity level.</p>
<p>-h, --help</p>
<p>Display help message and exit.</p> <h3>Options for PMEMBLK:</h3>
<p>By default when creating a pmem <b>blk</b> pool, the <b>BTT</b> layout is <i>not</i> written until the first <i>write</i> <i>operation</i> of block entry is performed. Using <b>-w</b> option you can force writing the <b>BTT</b> layout by writing zero data to specified block number. By default the <i>write operation</i> is performed to block number 0. Please refer to <b>libpmemblk</b>(7) for details.</p>
<p>-w, --write-layout</p>
<p>Force writing the <b>BTT</b> layout by performing <i>write</i> <i>operation</i> to block number zero.</p> <h3>Options for PMEMOBJ:</h3>
<p>By default when creating a pmem <b>obj</b> pool, the layout name provided to the <b>libpmemobj</b> library is an empty string. Please refer to <b>libpmemobj</b>(7) for details.</p>
<p>-l, --layout &lt;layout&gt;</p>
<p>Layout name of the <b>pmemobj</b> pool.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>$ pmempool create blk 512 pool.blk
    </pre> </dd>
</dl>
<p>Create a blk pool file of minimum allowed size and block size 512 bytes</p>
<dl> 
 
<dd> <pre>$ pmempool create log -M pool.log
    </pre> </dd>
</dl>
<p>Create a log pool file of maximum allowed size</p>
<dl> 
 
<dd> <pre>$ pmempool create blk --size=4G --write-layout 1K pool.blk
    </pre> </dd>
</dl>
<p>Create a blk pool file of size 4G, block size 1K and write the BTT layout</p>
<dl> 
 
<dd> <pre>$ pmempool create --layout my_layout obj pool.obj
    </pre> </dd>
</dl>
<p>Create an obj pool file of minimum allowed size and layout “my_layout”</p>
<dl> 
 
<dd> <pre>$ pmempool create --inherit=pool.log new_pool.log
    </pre> </dd>
</dl>
<p>Create a pool file based on pool.log file</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmempool/">pmempool</a></b>(1), <b>libpmemblk</b>(7), <b>libpmemlog</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
