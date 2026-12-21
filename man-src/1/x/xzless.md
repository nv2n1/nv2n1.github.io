---

title: "xzless(1)"
name: "xzless"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xzless/"
description: "xzless, lzless – view xz or lzma compressed (text) files"
---

<p>xzless, lzless – view xz or lzma compressed (text) files</p> <h2>SYNOPSIS</h2>
<pre><code>xzless [file...]
  
  lzless [file...] (DEPRECATED)</code></pre><h2>DESCRIPTION</h2>
<p><b>xzless</b> is a filter that displays text from compressed files to a terminal. Files supported by <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) are decompressed; other files are assumed to be in uncompressed form already. If no <i>files</i> are given, <b>xzless</b> reads from standard input.</p>
<p><b>xzless</b> uses <b><a href="/docs/linux/man/1-less/">less</a></b>(1) to present its output. Unlike <b>xzmore</b>, its choice of pager cannot be altered by setting an environment variable. Commands are based on both <b><a href="/docs/linux/man/1-more/">more</a></b>(1) and <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1) and allow back and forth movement and searching. See the <b><a href="/docs/linux/man/1-less/">less</a></b>(1) manual for more information.</p>
<p>The command named <b>lzless</b> is provided for backward compatibility with LZMA Utils. It is deprecated and will be removed in a future version.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LESSMETACHARS</b></dt> 
<dd>A list of characters special to the shell. Set by <b>xzless</b> unless it is already set in the environment.</dd> 
<dt><b>LESSOPEN</b></dt> 
<dd>Set to a command line to invoke the <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) decompressor for preprocessing the input files to <b><a href="/docs/linux/man/1-less/">less</a></b>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), <b><a href="/docs/linux/man/1-xzmore/">xzmore</a></b>(1), <b><a href="/docs/linux/man/1-zless/">zless</a></b>(1)</p>
