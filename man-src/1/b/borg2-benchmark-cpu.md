---
title: "borg2-benchmark-cpu(1)"
name: "borg2-benchmark-cpu"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-benchmark-cpu/"
description: "borg-benchmark-cpu – Benchmark CPU-bound operations."
---

<p>borg-benchmark-cpu - Benchmark CPU-bound operations.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] benchmark cpu [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command benchmarks miscellaneous CPU-bound Borg operations.</p>
<p>It creates input data in memory, runs the operation and then displays throughput. To reduce outside influence on the timings, please make sure to run this with:</p> <ul> <li>an otherwise as idle as possible machine</li> <li>enough free memory so there will be no slow down due to paging activity</li>
</ul><p>By default all benchmarks run. Give one or more of --chunking, --hashing, --encrypting, --compressing, --msgpacking to run only those.</p>
<p>Some algorithms use multiple threads only above a size threshold, so the hashes and the compressors are measured at more than one buffer size: the hashes at 64MiB (roughly pack-sized) and 2MiB (a typical borg chunk), both above blake3's threshold, the compressors at 2MiB and 128kiB, which is below zstd's. Within a section every row processes the same total number of bytes - 1 GiB, or 10 MiB for the compressors (the complete given data when using --data) - so the throughput column is comparable between rows.</p>
<p>By default, the compressors work on synthetic text-like data that compresses about 4x at zstd,3. Random data would be the worst possible input: no codec can compress it, so all of them would take their incompressible fast path and the levels would barely differ.</p>
<p>Synthetic data can still behave differently from your real data, so the compression benchmarks can instead run on data you provide with <b>--data PATH</b>: PATH is a file or a directory (all files below it are read and concatenated, up to 1 GiB). The complete data is compressed: it is cut into consecutive buffers of the measured sizes (a partial buffer at the end is skipped), so ratios and throughput reflect all of it, and the runtime scales with its size. Public benchmark corpora, e.g. the Silesia corpus or the Canterbury corpus, make good reproducible inputs that resemble real-world data (download and unpack them first, then point <b>--data</b> at the result).</p>
<p>The compression rows also show the achieved compression ratio (uncompressed size / compressed size, higher is better).</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--json</b></dt> 
<dd>format output as JSON</dd> 
<dt><b>--chunking</b></dt> 
<dd>benchmark the chunkers</dd> 
<dt><b>--hashing</b></dt> 
<dd>benchmark the hashes / MACs</dd> 
<dt><b>--encrypting</b></dt> 
<dd>benchmark the encryption modes</dd> 
<dt><b>--compressing</b></dt> 
<dd>benchmark the compressors</dd> 
<dt><b>--data</b><i> PATH</i></dt> 
<dd>benchmark the compressors with the data from this file or directory (default: synthetic data)</dd> 
<dt><b>--msgpacking</b></dt> 
<dd>benchmark msgpack item packing</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
