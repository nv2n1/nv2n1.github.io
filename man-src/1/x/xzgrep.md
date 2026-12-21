---

title: "xzgrep(1)"
name: "xzgrep"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xzgrep/"
description: "xzgrep – search possibly-compressed files for patterns"
---

<p>xzgrep – search possibly-compressed files for patterns</p> <h2>SYNOPSIS</h2>
<pre><code>xzgrep [option...] [pattern_list]
    [file...]
  
  xzegrep ...
  
  xzfgrep ...
  
  lzgrep ... (DEPRECATED)
  
  lzegrep ... (DEPRECATED)
  
  lzfgrep ... (DEPRECATED)</code></pre><h2>DESCRIPTION</h2>
<p><b>xzgrep</b> invokes <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) on uncompressed contents of files. The formats of the <i>files</i> are determined from the filename suffixes. Any <i>file</i> with a suffix supported by <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-lzop/">lzop</a></b>(1), <b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1), or <b><a href="/docs/linux/man/1-lz4/">lz4</a></b>(1) will be decompressed; all other files are assumed to be uncompressed.</p>
<p>If no <i>files</i> are specified or <i>file</i> is <b>-</b> then standard input is read. When reading from standard input, only files supported by <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) are decompressed. Other files are assumed to be in uncompressed form already.</p>
<p>Most <i>options</i> of <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) are supported. However, the following options are not supported:</p>
<dl> 
 
<dd><b>-r</b>, <b>--recursive</b></dd> 
 
<dd><b>-R</b>, <b>--dereference-recursive</b></dd> 
 
<dd><b>-d</b>, <b>--directories=</b><i>action</i></dd> 
 
<dd><b>-Z</b>, <b>--null</b></dd> 
 
<dd><b>-z</b>, <b>--null-data</b></dd> 
 
<dd><b>--include=</b><i>glob</i></dd> 
 
<dd><b>--exclude=</b><i>glob</i></dd> 
 
<dd><b>--exclude-from=</b><i>file</i></dd> 
 
<dd><b>--exclude-dir=</b><i>glob</i></dd>
</dl>
<p><b>xzegrep</b> is an alias for <b>xzgrep -E</b>. <b>xzfgrep</b> is an alias for <b>xzgrep -F</b>.</p>
<p>The commands <b>lzgrep</b>, <b>lzegrep</b>, and <b>lzfgrep</b> are provided for backward compatibility with LZMA Utils. They are deprecated and will be removed in a future version.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>At least one match was found from at least one of the input files. No errors occurred.</dd> 
<dt>1</dt> 
<dd>No matches were found from any of the input files. No errors occurred.</dd> 
<dt>&gt;1</dt> 
<dd>One or more errors occurred. It is unknown if matches were found.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GREP</b></dt> 
<dd>If <b>GREP</b> is set to a non-empty value, it is used instead of <b>grep</b>, <b>grep -E</b>, or <b>grep -F</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-lzop/">lzop</a></b>(1), <b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1), <b><a href="/docs/linux/man/1-lz4/">lz4</a></b>(1), <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1)</p>
