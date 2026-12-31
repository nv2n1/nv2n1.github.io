---

title: "wimlib-imagex-optimize(1)"
name: "wimlib-imagex-optimize"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-optimize/"
description: "wimoptimize – Optimize a WIM archive"
---

<p>wimoptimize – Optimize a WIM archive</p> <h2>SYNOPSIS</h2>
<pre><code>wimoptimize WIMFILE [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wimoptimize</b>, or equivalently <b>wimlib-imagex optimize</b>, rebuilds the standalone WIM archive <i>WIMFILE</i>. The new WIM is written to a temporary file, and it is renamed to the original file when it's ready. This will remove any holes that have been left in the WIM as a result of appending or deleting files or images, so the new WIM may be smaller than the old WIM.</p>
<p>By default, <b>wimoptimize</b> will reuse (not recompress) compressed data and will not change the solid or pipable status of the WIM. However, it can also perform recompression and/or convert between solid, non-solid, pipable, and non-pipable WIMs; see the options and examples below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--check</b></dt> 
<dd>Before optimizing the WIM, verify its integrity if it contains extra integrity information. Also include extra integrity information in the optimized WIM, even if it was not present before.</dd> 
<dt><b>--nocheck</b></dt> 
<dd>Do not include extra integrity information in the optimized WIM, even if it was present before.</dd> 
<dt><b>--include-integrity</b></dt> 
<dd>Include extra integrity information in the optimized WIM, i.e. like <b>--check</b> but don't also verify the WIM beforehand.</dd> 
<dt><b>--recompress</b></dt> 
<dd>Recompress all data in the WIM while optimizing it. This will significantly increase the time needed to optimize the WIM, but it may result in a better compression ratio if wimlib can do a better job than the program that created the WIM --- which is likely the case if the WIM was Microsoft-created, as wimlib's compressors are slightly stronger.</dd> 
<dt><b>--compress</b>=<i>TYPE</i>[:<i>LEVEL</i>]</dt> 
<dd>Recompress the WIM using the specified compression type, and optionally the specified compression level for that compression type. This implies <b>--recompress</b>. See the documentation for this option to <b>wimcapture</b>(1) for more details.</dd> 
<dt><b>--chunk-size</b>=<i>SIZE</i></dt> 
<dd>Set the WIM compression chunk size to <i>SIZE</i>. See the documentation for this option to <b>wimcapture</b>(1) for more details.</dd> 
<dt><b>--solid</b></dt> 
<dd>Create a &quot;solid&quot; archive that compresses multiple files together. This usually results in a significantly better compression ratio but has disadvantages such as reduced compatibility. See the documentation for this option to <b>wimcapture</b>(1) for more details.</dd> 
<dt><b>--solid-compress</b>=<i>TYPE</i>[:<i>LEVEL</i>]</dt> 
<dd>Like <b>--compress</b>, but set the compression type used in solid resources. See the documentation for this option to <b>wimcapture</b>(1) for more details.</dd> 
<dt><b>--solid-chunk-size</b>=<i>SIZE</i></dt> 
<dd>Like <b>--chunk-size</b>, but set the chunk size used in solid resources. See the documentation for this option to <b>wimcapture</b>(1) for more details.</dd> 
<dt><b>--threads</b>=<i>NUM_THREADS</i></dt> 
<dd>Number of threads to use for compressing data. Default: autodetect (number of processors).</dd> 
<dt><b>--pipable</b></dt> 
<dd>Rebuild the WIM so that it can be applied fully sequentially, including from a pipe. See <b>wimcapture</b>(1) for more details about creating pipable WIMs. By default, when neither <b>--pipable</b> or <b>--not-pipable</b> is specified, the optimized WIM will be pipable if and only if it was pipable before.</dd> 
<dt><b>--not-pipable</b></dt> 
<dd>Rebuild the WIM in the non-pipable format.</dd> 
<dt><b>--unsafe-compact</b></dt> 
<dd>Compact the WIM in-place, without using a temporary file. Existing resources are shifted down to fill holes and new resources are appended as needed. The WIM is truncated to its final size, which may shrink the on-disk file. This is more efficient than a full rebuild, but it is only supported when no recompression is being done. More importantly, AN UNSAFE COMPACTION OPERATION CANNOT BE SAFELY INTERRUPTED! If the operation is interrupted, then the WIM will be corrupted, and it may be impossible (or at least very difficult) to recover any data from it. Users of this option are expected to know what they are doing and assume responsibility for any data corruption that may result.</dd>
</dl> <h2>NOTES</h2>
<p><b>wimoptimize</b> does not support split WIMs or delta WIMs. For such files, consider using <b>wimexport</b>(1) instead. Note that <b>wimoptimize</b> is roughly equivalent to:</p> <p><b>wimexport</b> <i>WIMFILE</i> all tmp.wim &amp;&amp; mv tmp.wim <i>WIMFILE</i></p> <h2>EXAMPLES</h2>
<p>Rebuild 'install.wim':</p> <p>wimoptimize install.wim</p> <p>Rebuild and recompress 'install.wim':</p> <p>wimoptimize install.wim --recompress</p> <p>Rebuild and recompress 'install.wim' using LZX (&quot;maximum&quot;) compression at a higher-than-default compression level. The compression chunk size remains unchanged. This command will be slow, but it might be useful for optimizing files for distribution. See <i>https://wimlib.net/compression.html</i> for some benchmark results.</p> <p>wimoptimize install.wim --compress=LZX:100</p> <p>Recompress 'install.wim' using solid-mode compression, then rename it to ´install.esd´. This will decrease the archive size significantly. (Also consider using 'wimexport install.wim all install.esd --solid'.):</p> <p>wimoptimize install.wim --solid <br/> mv install.wim install.esd</p> <p>Turn 'install.esd' back into 'install.wim':</p> <p>wimoptimize install.esd --compress=LZX <br/> mv install.esd install.wim</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1) <b>wimexport</b>(1) <b>wimverify</b>(1)</p>
