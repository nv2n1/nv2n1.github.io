---

title: "xzdiff(1)"
name: "xzdiff"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xzdiff/"
description: "xzcmp, xzdiff, lzcmp, lzdiff – compare compressed files"
---

<p>xzcmp, xzdiff, lzcmp, lzdiff – compare compressed files</p> <h2>SYNOPSIS</h2>
<pre><code>xzcmp [option...] file1 [file2]
  
  xzdiff ...
  
  lzcmp ... (DEPRECATED)
  
  lzdiff ... (DEPRECATED)</code></pre><h2>DESCRIPTION</h2>
<p><b>xzcmp</b> and <b>xzdiff</b> compare uncompressed contents of two files. Uncompressed data and options are passed to <b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1) or <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) unless <b>--help</b> or <b>--version</b> is specified.</p>
<p>If both <i>file1</i> and <i>file2</i> are specified, they can be uncompressed files or files in formats that <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-lzop/">lzop</a></b>(1), <b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1), or <b><a href="/docs/linux/man/1-lz4/">lz4</a></b>(1) can decompress. The required decompression commands are determined from the filename suffixes of <i>file1</i> and <i>file2</i>. A file with an unknown suffix is assumed to be either uncompressed or in a format that <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) can decompress.</p>
<p>If only one filename is provided, <i>file1</i> must have a suffix of a supported compression format and the name for <i>file2</i> is assumed to be <i>file1</i> with the compression format suffix removed.</p>
<p>The commands <b>lzcmp</b> and <b>lzdiff</b> are provided for backward compatibility with LZMA Utils. They are deprecated and will be removed in a future version.</p> <h2>EXIT STATUS</h2>
<p>If a decompression error occurs, the exit status is <b>2</b>. Otherwise the exit status of <b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1) or <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) is used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1), <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-lzop/">lzop</a></b>(1), <b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1), <b><a href="/docs/linux/man/1-lz4/">lz4</a></b>(1)</p>
