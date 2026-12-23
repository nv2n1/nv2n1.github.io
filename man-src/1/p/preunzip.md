---

title: "preunzip(1)"
name: "preunzip"
section: "1"
letter: "p"
url: "/docs/linux/man/1-preunzip/"
description: "prezip, preunzip, precat – prefix delta compressor for Aspell"
---

<p>prezip, preunzip, precat – prefix delta compressor for Aspell</p> <h2>SYNOPSIS</h2>
<pre><code>precat [-dzhLV] [-cfksSq] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>prezip</b> is a prefix delta compressor. It is <i>not</i> a general purpose compressor and should only be used on sorted word lists or other similar text files. It will likely <i>increase</i> the size of binary data.</p>
<p>If invoked as <b>prezip</b>, the default action is to compress. If invoked as <b>preunzip</b>, the default action is to decompress. If invoked as <b>precat</b>, the default action is to decompress to stdout.</p>
<p>If no file names are given then <b>prezip</b> will compress or decompress from the standard input to the standard output. Short flags can be combined so that &quot;-c <b>-s</b>&quot; is the same as &quot;-cs&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>display help</dd> 
<dt><b>-d</b> <b>--decompress</b></dt> 
<dd>force decompression</dd> 
<dt><b>-z</b> <b>--compress</b></dt> 
<dd>dorce compression</dd> 
<dt><b>-L</b> <b>--license</b></dt> 
<dd>display software license</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>display version</dd> 
<dt><b>-c</b> <b>--stdout</b></dt> 
<dd>decompress to standard output</dd> 
<dt><b>-f</b> <b>--force</b></dt> 
<dd>force</dd> 
<dt><b>-k</b> <b>--keep</b></dt> 
<dd>keep input files</dd> 
<dt><b>-s</b> <b>--sort</b></dt> 
<dd>sort and remove duplicates before compressing</dd> 
<dt><b>-S</b> <b>--nocwl</b></dt> 
<dd>do not rename .wl suffix to .cwl (use .wl.pz instead)</dd> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>suppress all warnings</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Brian Nelson &lt;pyro@debian.org&gt; based on the output of help2man. Aspell is Copyright © 2002–2025 Kevin Atkinson.</p>
