---
title: "genwqe_gunzip(1)"
name: "genwqe_gunzip"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_gunzip/"
description: "genwqe_gunzip – IBM Hardware Accelerator Tool."
---

<p>genwqe_gunzip – IBM Hardware Accelerator Tool.</p> <h2>SYNOPSIS</h2>
<pre><code>genwqe_gunzip [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Compress or uncompress FILEs (by default, compress FILES in-place).</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-c</b>, <b>--stdout</b></dt> 
<dd>write on standard output, keep original files unchanged</dd> 
<dt><b>-d</b>, <b>--decompress</b></dt> 
<dd>decompress</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>force overwrite of output file and compress links</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>give this help</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>list compressed file contents</dd> 
<dt><b>-L</b>, <b>--license</b></dt> 
<dd>display software license</dd> 
<dt><b>-N</b>, <b>--name</b></dt> 
<dd>save or restore the original name and time stamp</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress all warnings</dd> 
<dt><b>-S</b>, <b>--suffix</b>=<i>SUF</i></dt> 
<dd>use suffix SUF on compressed files</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version number</dd> 
<dt><b>-1</b>, <b>--fast</b></dt> 
<dd>compress faster</dd> 
<dt><b>-9</b>, <b>--best</b></dt> 
<dd>compress better</dd>
</dl> <h3>Special options for testing and debugging:</h3>
<p><b>-A</b>, <b>--accelerator-type</b>=<i>GENWQE</i>|CAPI CAPI is only available for System p</p>
<p><b>-B</b>, <b>--card=</b>&lt;card_no&gt; <b>-1</b> is for automatic card selection</p>
<dl> 
<dt><b>-X</b>, <b>--cpu</b> &lt;cpu&gt;</dt> 
<dd>force to run on CPU &lt;cpu&gt;</dd> 
<dt><b>-s</b>, <b>--software</b></dt> 
<dd>force to use software compression/decompression</dd> 
<dt><b>-i</b>, <b>--i_bufsize</b></dt> 
<dd>input buffer size (128 KiB)</dd> 
<dt><b>-o</b>, <b>--o_bufsize</b></dt> 
<dd>output buffer size (512 KiB)</dd> 
<dt><b>-N</b>, <b>--name</b>=<i>NAME</i></dt> 
<dd>write NAME into gzip header</dd> 
<dt><b>-C</b>, <b>--comment</b>=<i>CM</i></dt> 
<dd>write CM into gzip header</dd>
</dl>
<p><b>-E</b>, <b>--extra</b>=<i>EXTRA</i> write EXTRA (file) into gzip header</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>NOTE: Not all options are supported in this limited version! Suggestions or patches are welcome!</p> <h2>REPORTING BUGS</h2>
<p>Report bugs via https://github.com/ibm-genwqe/genwqe-user.</p>
<p>Code: zlibVersion()=1.3.1 Header: ZLIB_VERSION=1.3.1 consistent</p> <h3>Called with:</h3>
<dl> 
 
<dd>ARGV[0]: &quot;./genwqe_gunzip&quot; <br/> ARGV[1]: &quot;-h&quot;</dd>
</dl>
