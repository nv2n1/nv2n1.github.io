---
title: "filecap(8)"
name: "filecap"
section: "8"
letter: "f"
url: "/docs/linux/man/8-filecap/"
description: "filecap – a program to see capabilities"
---

<p>filecap – a program to see capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>filecap [ -a | -d | /dir | /dir/file [cap1 cap2 ...] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>filecap</b> is a program that prints out a report of programs with file based capabilities. If a file is not in the report or there is no report at all, no capabilities were found. For expedience, the default is to check only the directories in the PATH environmental variable. If the -a command line option is given, then all directories will be checked. If a directory is passed, it will recursively check that directory. If a path to a file is given, it will only check that file. If a file is given followed by capabilities, then the capabilities are written to the file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>This tells the program to show all capabilities starting from the / directory. Normally the PATH environmental variable is used to show you capabilities on files you are likely to execute.</dd> 
<dt><b>-d</b></dt> 
<dd>This dumps all capabilities for reference.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>To check file capabilities in $PATH:
<b>filecap</b>
To check file capabilities of whole system:
<b>filecap -a</b>
To check file capabilities recursively in a directory:
<b>filecap /usr</b>
To check file capabilities of a specific program:
<b>filecap /bin/passwd</b>
To list all possible capabilities:
<b>filecap -d</b>
To set a file capability on a specific program:
<b>filecap /bin/ping net_raw net_admin</b>
To remove file capabilities on a specific program:
<b>filecap /bin/ping none</b></pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pscap/">pscap</a></b>(8), <b><a href="/docs/linux/man/8-netcap/">netcap</a></b>(8), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
