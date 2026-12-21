---

title: "pstree(1)"
name: "pstree"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pstree/"
description: "pstree – display a tree of processes"
---

<p>pstree – display a tree of processes</p> <h2>SYNOPSIS</h2>
<pre><code>pstree [-a, --arguments]
    [-c, --compact-not]
    [-C, --color attr]
    [-g, --show-pgids]
    [-h, --highlight-all, -H pid, --highlight-pid pid]
    [-l, --long] [-n, --numeric-sort]
    [-N, --ns-sort ns]
    [-p, --show-pids]
    [-s, --show-parents]
    [-S, --ns-changes]
    [-t, --thread-names]
    [-T, --hide-threads]
    [-u, --uid-changes]
    [-Z, --security-context]
    [-A, --ascii, -G, --vt100, -U, --unicode]
    [pid, user]
  
  pstree -V, --version</code></pre><h2>DESCRIPTION</h2>
<p><b>pstree</b> shows running processes as a tree. The tree is rooted at either <i>pid</i> or <b>init</b> if <i>pid</i> is omitted. If a user name is specified, all process trees rooted at processes owned by that user are shown.</p>
<p><b>pstree</b> visually merges identical branches by putting them in square brackets and prefixing them with the repetition count, e.g.</p>
<pre>    init-+-getty
         |-getty
         |-getty
         `-getty

</pre><p>becomes</p><pre>    init---4*[getty]

</pre>
<p>Child threads of a process are found under the parent process and are shown with the process name in curly braces, e.g.</p>
<pre>    icecast2---13*[{icecast2}]

</pre>
<p>If <b>pstree</b> is called as <b>pstree.x11</b> then it will prompt the user at the end of the line to press return and will not return until that has happened. This is useful for when <b>pstree</b> is run in a xterminal.</p>
<p>Certain kernel or mount parameters, such as the <i>hidepid</i> option for procfs, will hide information for some processes. In these situations <b>pstree</b> will attempt to build the tree without this information, showing process names as question marks.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Show command line arguments. If the command line of a process is swapped out, that process is shown in parentheses. <b>-a</b> implicitly disables compaction for processes but not threads.</dd> 
<dt><b>-A</b></dt> 
<dd>Use ASCII characters to draw the tree.</dd> 
<dt><b>-c</b></dt> 
<dd>Disable compaction of identical subtrees. By default, subtrees are compacted whenever possible.</dd> 
<dt><b>-C</b></dt> 
<dd>Color the process name by given attribute. Currently <b>pstree</b> only accepts the value <b>age</b> which colors by process age. Processes newer than 60 seconds are green, newer than an hour yellow and the remaining red.</dd> 
<dt><b>-g</b></dt> 
<dd>Show PGIDs. Process Group IDs are shown as decimal numbers in parentheses after each process name. If both PIDs and PGIDs are displayed then PIDs are shown first.</dd> 
<dt><b>-G</b></dt> 
<dd>Use VT100 line drawing characters.</dd> 
<dt><b>-h</b></dt> 
<dd>Highlight the current process and its ancestors. This is a no-op if the terminal doesn't support highlighting or if neither the current process nor any of its ancestors are in the subtree being shown.</dd> 
<dt><b>-H</b></dt> 
<dd>Like <b>-h</b>, but highlight the specified process instead. Unlike with <b>-h</b>, <b>pstree</b> fails when using <b>-H</b> if highlighting is not available.</dd> 
<dt><b>-l</b></dt> 
<dd>Display long lines. By default, lines are truncated to either the COLUMNS environment variable or the display width. If neither of these methods work, the default of 132 columns is used.</dd> 
<dt><b>-n</b></dt> 
<dd>Sort processes with the same parent by PID instead of by name. (Numeric sort.)</dd> 
<dt><b>-N</b></dt> 
<dd>Show individual trees for each namespace of the type specified. The available types are: <i>ipc</i>, <i>mnt</i>, <i>net</i>, <i>pid</i>, <i>time</i>, <i>user</i>, <i>uts</i>. Regular users don't have access to other users' processes information, so the output will be limited.</dd> 
<dt><b>-p</b></dt> 
<dd>Show PIDs. PIDs are shown as decimal numbers in parentheses after each process name. <b>-p</b> implicitly disables compaction.</dd> 
<dt><b>-s</b></dt> 
<dd>Show parent processes of the specified process.</dd> 
<dt><b>-S</b></dt> 
<dd>Show namespaces transitions. Like <b>-N</b>, the output is limited when running as a regular user.</dd> 
<dt><b>-t</b></dt> 
<dd>Show full names for threads when available.</dd> 
<dt><b>-T</b></dt> 
<dd>Hide threads and only show processes.</dd> 
<dt><b>-u</b></dt> 
<dd>Show uid transitions. Whenever the uid of a process differs from the uid of its parent, the new uid is shown in parentheses after the process name.</dd> 
<dt><b>-U</b></dt> 
<dd>Use UTF-8 (Unicode) line drawing characters. Under Linux 1.1-54 and above, UTF-8 mode is entered on the console with <b>echo -e ' 33%8'</b> and left with <b>echo -e ' 33%@'</b>.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-Z</b></dt> 
<dd>Show the current security attributes of the process. For SELinux systems this will be the security context.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/proc</dt> 
<dd>location of the proc file system</dd>
</dl> <h2>BUGS</h2>
<p>Some character sets may be incompatible with the VT100 characters.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</p>
