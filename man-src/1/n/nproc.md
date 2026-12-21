---

title: "nproc(1)"
name: "nproc"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nproc/"
description: "nproc – print the number of processing units available"
---

<p>nproc – print the number of processing units available</p> <h2>SYNOPSIS</h2>
<pre><code>nproc [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Print the number of processing units available to the current process, which may be less than the number of online processors. If the 'OMP_NUM_THREADS' or 'OMP_THREAD_LIMIT' environment variables are set, then they will determine the minimum and maximum returned value respectively.</p>
<dl> 
<dt><b>--all</b></dt> 
<dd>print the number of installed processors, disregarding any OpenMP environment variables, or CPU quotas.</dd> 
<dt><b>--ignore=N</b></dt> 
<dd>if possible, exclude N processing units. The result is guaranteed to be at least 1.</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giuseppe Scrivano.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/nproc&gt; <br/> or available locally via: info '(coreutils) nproc invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
