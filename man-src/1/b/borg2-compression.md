---
title: "borg2-compression(1)"
name: "borg2-compression"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-compression/"
description: "borg-compression – Details regarding compression"
---

<p>borg-compression - Details regarding compression</p> <h2>DESCRIPTION</h2>
<p>It is no problem to mix different compression methods in one repository, deduplication is done on the source data chunks (not on the compressed or encrypted data).</p>
<p>If some specific chunk was once compressed and stored into the repository, creating another backup that also uses this chunk will not change the stored chunk. So if you use different compression specs for the backups, whichever stores a chunk first determines its compression. See also <b>borg recreate</b>.</p>
<p>If you do not specify a compression via <b>--compression</b> (or the environment or the default config file), the repository's default compression is used, which can be set with <b>borg repo-create --compression</b>. Without a repository default, compression is lz4.</p>
<p>Valid compression specifiers are:</p> <dl> 
<dt><b>none</b></dt> 
<dd>Do not compress.</dd> 
<dt><b>lz4</b></dt> 
<dd>Use lz4 compression. Very high speed, very low compression. (built-in default)</dd> 
<dt><b>zstd[,L]</b></dt> 
<dd>Use zstd (&quot;zstandard&quot;) compression, a modern wide-range algorithm. If you do not explicitly give the compression level L (ranging from -128 to 22), it will use level 3. Negative levels are zstd's &quot;fast&quot; levels (level -N is what the zstd command line tool calls --fast=N): they give up compression ratio for speed. -1 to -10 is the useful range for general data; going lower only pays off for data with long repeats (disk/VM images, database files), where it stays fast while still finding the big matches. Level 0 selects zstd's default level (3) - for zstd it does not mean &quot;no compression&quot; (use &quot;none&quot; for that), unlike for zlib below.</dd> 
<dt><b>zlib[,L]</b></dt> 
<dd>Use zlib (&quot;gz&quot;) compression. Medium speed, medium compression. If you do not explicitly give the compression level L (ranging from 0 to 9), it will use level 6. Giving level 0 (means &quot;no compression&quot;, but still has zlib protocol overhead) is usually pointless, you better use &quot;none&quot; compression.</dd> 
<dt><b>lzma[,L]</b></dt> 
<dd>Use lzma (&quot;xz&quot;) compression. Low speed, high compression. If you do not explicitly give the compression level L (ranging from 0 to 9), it will use level 6. Giving levels above 6 is pointless and counterproductive because it does not compress better due to the buffer size used by borg - but it wastes lots of CPU cycles and RAM.</dd> 
<dt><b>auto,C[,L]</b></dt> 
<dd>Use a built-in heuristic to decide per chunk whether to compress or not. The heuristic tries with lz4 whether the data is compressible. For incompressible data, it will not use compression (uses &quot;none&quot;). For compressible data, it uses the given C[,L] compression - with C[,L] being any valid compression specifier. This can be helpful for media files which often cannot be compressed much more.</dd> 
<dt><b>obfuscate,SPEC,C[,L]</b></dt> 
<dd>Use compressed-size obfuscation to make fingerprinting attacks based on the observable stored chunk size more difficult. Note:</dd>
</dl> <ul> <li>You must combine this with encryption, or it won't make any sense.</li> <li>Your repo size will be bigger, of course.</li> <li>A chunk is limited by the constant <b>MAX_DATA_SIZE</b> (cur. ~20MiB).</li>
</ul>
<p>The SPEC value determines how the size obfuscation works:</p>
<p><i>Relative random reciprocal size variation</i> (multiplicative)</p>
<p>Size will increase by a factor, relative to the compressed data size. Smaller factors are used often, larger factors rarely.</p>
<p>Available factors:</p> 
<pre>1:     0.01 ..        100
2:     0.1  ..      1,000
3:     1    ..     10,000
4:    10    ..    100,000
5:   100    ..  1,000,000
6: 1,000    .. 10,000,000
</pre>
<p>Example probabilities for SPEC <b>1</b>:</p> 
<pre>90   %  0.01 ..   0.1
 9   %  0.1  ..   1
 0.9 %  1    ..  10
 0.09% 10    .. 100
</pre>
<p><i>Randomly sized padding up to the given size</i> (additive)</p> 
<pre>110: 1kiB (2 ^ (SPEC - 100))
...
120: 1MiB
...
123: 8MiB (max.)
</pre>
<p><i>Padmé padding</i> (deterministic)</p> 
<pre>250: pads to sums of powers of 2, max 12% overhead
</pre>
<p>Uses the Padmé algorithm to deterministically pad the compressed size to a sum of powers of 2, limiting overhead to 12%. See &lt;https://lbarman.ch/blog/padme/&gt; for details.</p><p>Examples:</p> 
<pre>borg create --compression lz4 --repo REPO ARCHIVE data
borg create --compression zstd --repo REPO ARCHIVE data
borg create --compression zstd,10 --repo REPO ARCHIVE data
borg create --compression zlib --repo REPO ARCHIVE data
borg create --compression zlib,1 --repo REPO ARCHIVE data
borg create --compression auto,lzma,6 --repo REPO ARCHIVE data
borg create --compression auto,lzma ...
borg create --compression obfuscate,110,none ...
borg create --compression obfuscate,3,auto,zstd,10 ...
borg create --compression obfuscate,2,zstd,6 ...
borg create --compression obfuscate,250,zstd,3 ...
</pre>
<h2>Author</h2>
<p>The Borg Collective</p>
