---
title: "xxh128sum(1)"
name: "xxh128sum"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xxh128sum/"
description: "xxhsum – print or check xxHash non-cryptographic checksums"
---

<p><b>xxhsum</b> - print or check xxHash non-cryptographic checksums</p> <h2>SYNOPSIS</h2>
<p>xxhsum [OPTION]... [FILE]... xxhsum -b [OPTION]...</p><p>xxh32sum is equivalent to xxhsum -H0, xxh64sum is equivalent to xxhsum -H1, xxh128sum is equivalent to xxhsum -H2, xxh3sum is equivalent to xxhsum -H3.</p><h2>DESCRIPTION</h2>
<p>Print or check xxHash (32, 64 or 128 bits) checksums. When no <i>FILE</i>, read standard input, except if it´s the console. When <i>FILE</i> is <b>-</b>, read standard input even if it´s the console.</p>
<p><b>xxhsum</b> supports a command line syntax similar but not identical to <a href="/docs/linux/man/1-md5sum/">md5sum</a>(1). Differences are:</p>
<ul> <li><b>xxhsum</b> doesn´t have text mode switch (<b>-t</b>)</li> <li><b>xxhsum</b> doesn´t have short binary mode switch (<b>-b</b>)</li> <li><b>xxhsum</b> always treats files as binary file</li> <li><b>xxhsum</b> has a hash selection switch (<b>-H</b>)</li>
</ul>
<dl> 
 

</dl>
<p>As xxHash is a fast non-cryptographic checksum algorithm, <b>xxhsum</b> should not be used for security related purposes.</p>
<p><b>xxhsum -b</b> invokes benchmark mode. See OPTIONS and EXAMPLES for details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Displays xxhsum version and exits</dd> 
<dt><b>-H</b><i>HASHTYPE</i></dt> 
<dd>Hash selection. <i>HASHTYPE</i> means <b>0</b>=XXH32, <b>1</b>=XXH64, <b>2</b>=XXH128, <b>3</b>=XXH3. Alternatively, <i>HASHTYPE</i> <b>32</b>=XXH32, <b>64</b>=XXH64, <b>128</b>=XXH128. Default value is <b>1</b> (XXH64)</dd> 
<dt><b>--binary</b></dt> 
<dd>Read in binary mode.</dd> 
<dt><b>--tag</b></dt> 
<dd>Output in the BSD style.</dd> 
<dt><b>--little-endian</b></dt> 
<dd>Set output hexadecimal checksum value as little endian convention. By default, value is displayed as big endian.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help and exits</dd>
</dl> <h3>The following options are useful only when verifying checksums (-c):</h3>
<dl> 
<dt><b>-c</b>, <b>--check</b> <i>FILE</i></dt> 
<dd>Read xxHash sums from <i>FILE</i> and check them</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don´t print OK for each successfully verified file</dd> 
<dt><b>--strict</b></dt> 
<dd>Return an error code if any line in the file is invalid, not just if some checksums are wrong. This policy is disabled by default, though UI will prompt an informational message if any line in the file is detected invalid.</dd> 
<dt><b>--status</b></dt> 
<dd>Don´t output anything. Status code shows success.</dd> 
<dt><b>-w</b>, <b>--warn</b></dt> 
<dd>Emit a warning message about each improperly formatted checksum line.</dd>
</dl> <h3>The following options are useful only benchmark purpose:</h3>
<dl> 
<dt><b>-b</b></dt> 
<dd>Benchmark mode. See EXAMPLES for details.</dd> 
<dt><b>-b#</b></dt> 
<dd>Specify ID of variant to be tested. Multiple variants can be selected, separated by a ´,´ comma.</dd> 
<dt><b>-B</b><i>BLOCKSIZE</i></dt> 
<dd>Only useful for benchmark mode (<b>-b</b>). See <i>EXAMPLES</i> for details. <i>BLOCKSIZE</i> specifies benchmark mode´s test data block size in bytes. Default value is 102400</dd> 
<dt><b>-i</b><i>ITERATIONS</i></dt> 
<dd>Only useful for benchmark mode (<b>-b</b>). See <i>EXAMPLES</i> for details. <i>ITERATIONS</i> specifies number of iterations in benchmark. Single iteration lasts approximately 1000 milliseconds. Default value is 3</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>xxhsum</b> exit <b>0</b> on success, <b>1</b> if at least one file couldn´t be read or doesn´t have the same checksum as the <b>-c</b> option.</p> <h2>EXAMPLES</h2>
<p>Output xxHash (64bit) checksum values of specific files to standard output</p>
<dl> 
 
<dd> <pre>$ xxhsum -H1 foo bar baz</pre> </dd> 
 

</dl>
<p>Output xxHash (32bit and 64bit) checksum values of specific files to standard output, and redirect it to <b>xyz.xxh32</b> and <b>qux.xxh64</b></p>
<dl> 
 
<dd> <pre>$ xxhsum -H0 foo bar baz &gt; xyz.xxh32
$ xxhsum -H1 foo bar baz &gt; qux.xxh64</pre> </dd> 
 

</dl>
<p>Read xxHash sums from specific files and check them</p>
<dl> 
 
<dd> <pre>$ xxhsum -c xyz.xxh32 qux.xxh64</pre> </dd> 
 

</dl>
<p>Benchmark xxHash algorithm. By default, <b>xxhsum</b> benchmarks xxHash main variants on a synthetic sample of 100 KB, and print results into standard output. The first column is the algorithm, the second column is the source data size in bytes, the third column is the number of hashes generated per second (throughput), and finally the last column translates speed in megabytes per second.</p>
<dl> 
 
<dd> <pre>$ xxhsum -b</pre> </dd> 
 

</dl>
<p>In the following example, the sample to hash is set to 16384 bytes, the variants to be benched are selected by their IDs, and each benchmark test is repeated 10 times, for increased accuracy.</p>
<dl> 
 
<dd> <pre>$ xxhsum -b1,2,3 -i10 -B16384</pre> </dd> 
 

</dl> <h2>BUGS</h2>
<p>Report bugs at: https://github.com/Cyan4973/xxHash/issues/</p> <h2>AUTHOR</h2>
<p>Yann Collet</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-md5sum/">md5sum</a>(1)</p>
