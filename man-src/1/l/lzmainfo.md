---

title: "lzmainfo(1)"
name: "lzmainfo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lzmainfo/"
description: "lzmainfo – show information stored in the .lzma file header"
---

<p>lzmainfo – show information stored in the .lzma file header</p> <h2>SYNOPSIS</h2>
<pre><code>lzmainfo [--help] [--version]
    [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>lzmainfo</b> shows information stored in the <b>.lzma</b> file header. It reads the first 13 bytes from the specified <i>file</i>, decodes the header, and prints it to standard output in human readable format. If no <i>files</i> are given or <i>file</i> is <b>-</b>, standard input is read.</p>
<p>Usually the most interesting information is the uncompressed size and the dictionary size. Uncompressed size can be shown only if the file is in the non-streamed <b>.lzma</b> format variant. The amount of memory required to decompress the file is a few dozen kilobytes plus the dictionary size.</p>
<p><b>lzmainfo</b> is included in XZ Utils primarily for backward compatibility with LZMA Utils.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>All is good.</dd> 
<dt><b>1</b></dt> 
<dd>An error occurred.</dd>
</dl> <h2>BUGS</h2>
<p><b>lzmainfo</b> uses <b>MB</b> while the correct suffix would be <b>MiB</b> (2^20 bytes). This is to keep the output compatible with LZMA Utils.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xz/">xz</a></b>(1)</p>
