---
title: "copyfilerange(1)"
name: "copyfilerange"
section: "1"
letter: "c"
url: "/docs/linux/man/1-copyfilerange/"
description: "copyfilerange – copy range(s) from source to destination file"
---

<p>copyfilerange – copy range(s) from source to destination file</p> <h2>SYNOPSIS</h2>
<pre><code>copyfilerange [options] source destination
    range...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>copyfilerange</b> command copies byte ranges from source to destination file. It is a wrapper around the <b><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a></b>(2) system call.</p>
<p>The command can be used to create files with unallocated gaps (sparse files) and/or with shared blocks between multiple files (reflinks).</p>
<p>Each <i>range</i> is of the form <i>source_offset</i><b>:</b><i>destination_offset</i><b>:</b><i>length</i>, with all values in bytes. If <i>length</i> is 0, then as much data as is available is copied. Multiple ranges may be supplied.</p>
<p>When one or both of the offsets are omitted, the operation uses the last-used file location, starting with 0.</p> <h2>OPTIONS</h2>
<p><b>-r</b>, <b>--ranges</b> <i>file</i></p>
<p>Read range(s) separated by newlines from this <i>file</i>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Verbose output of the copied ranges.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>unspecified failure</p> <h2>NOTES</h2>
<p>The <b><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a></b>(2) system call has some serious caveats: the source and destination files must use the same filesystem type, and some virtual filesystems (like procfs) won’t work. <b><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a></b>(2) will use reflinks when the filesystem supports this. To use reflinks, the file range most often needs to align with the filesystem block size on both the source and destination file.</p> <h2>AUTHORS</h2>
<p><i>Dick Marinus</i> &lt;dick@mrns.nl&gt;</p> <h2>EXAMPLES</h2> <pre>copyfilerange original-file reflink ::
copyfilerange original-file first-block ::4096
copyfilerange original-file even-blocks -r &lt;(seq 0 8192 40960|awk '{print $1&quot;::4096&quot;}')
copyfilerange original-file sparse-file 0:1M:1
copyfilerange original-file split-first-mb ::1M
copyfilerange original-file split-remainder 1M::
copyfilerange split-first-mb join ::
copyfilerange split-remainder join :1M:</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a></b>(2)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>copyfilerange</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
