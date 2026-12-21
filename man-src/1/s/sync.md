---

title: "sync(1)"
name: "sync"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sync/"
description: "sync – Synchronize cached writes to persistent storage"
---

<p>sync – Synchronize cached writes to persistent storage</p> <h2>SYNOPSIS</h2>
<pre><code>sync [OPTION] [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Synchronize cached writes to persistent storage</p>
<p>If one or more files are specified, sync only them, or their containing file systems.</p>
<dl> 
<dt><b>-d, --data</b></dt> 
<dd>sync only file data, no unneeded metadata</dd> 
<dt><b>-f, --file-system</b></dt> 
<dd>sync the file systems that contain the files</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>BUGS</h2>
<p>Persistence guarantees vary per system. See the system calls below for more details.</p> <h2>AUTHOR</h2>
<p>Written by Jim Meyering and Giuseppe Scrivano.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2), <b><a href="/docs/linux/man/2-syncfs/">syncfs</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/sync&gt; <br/> or available locally via: info '(coreutils) sync invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
