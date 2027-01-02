---
title: "hostgrep(1)"
name: "hostgrep"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hostgrep/"
description: "hostgrep – print lines matching hostlist"
---

<p>hostgrep – print lines matching hostlist</p>
 <h2>SYNOPSIS</h2>
<pre><code>hostgrep [OPTION]... HOSTLIST [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Search the files for lines matching the given hostlist. If no files are given, search the standard input.</p>
<p>For each line, the program tries to find all hostnames and hostlists. Hostlists are then expanded to hostnames. The set of hostnames in a line is then compared to the set of hostnames given by the <i>HOSTLIST</i> on the command line. By default, the line is printed if any hostname from the <i>HOSTLIST</i> is found in the line.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--all</b></dt> 
<dd>Print a line if all hostnames in the given <i>HOSTLIST</i> is found in the line.</dd> 
<dt><b>--any</b></dt> 
<dd>Print a line if any hostname in the given <i>HOSTLIST</i> is found in the line (the default).</dd> 
<dt><b>-h, --no-filename</b></dt> 
<dd>Do not show the filename in front of matching line. This is the default if at most one <i>FILE</i> is given.</dd> 
<dt><b>-H, --with-filename</b></dt> 
<dd>Show the filename in front of matching lines. This is the default if two or more <i>FILES</i> are given.</dd> 
<dt><b>-v, --invert-match</b></dt> 
<dd>Invert the sense of matching, to select non-matching lines.</dd> 
<dt><b>-n, --line-number</b></dt> 
<dd>Show line number before match.</dd> 
<dt><b>--restrict=</b><i>REGEXP</i></dt> 
<dd>Restrict host matching to the part of the line that is matched as group 1 by this regexp.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Search for lines in an accounting file where any of the three hosts is present (as a hostname or part of a hostlist):</dt> 
<dd><b>hostgrep</b> n[100-102] /var/log/slurm/accounting/2009-02-22</dd> 
<dt>Search for lines in the accounting files where all of the three hosts are present (as a hostname or part of a hostlist). Do not show filenames:</dt> 
<dd><b>hostgrep</b> -h --all n[100-102] /var/log/slurm/accounting/*</dd> 
<dt>Search for lines on stdin where nodes in n[1-8] are mentioned in the part of the line that comes before the first colon:</dt> 
<dd><b>hostgrep</b> --restrict='^([^:]*):' n[1-8]  </dd>
</dl> <h2>BUGS</h2>
<p>The program has a rather naive notion of what constitutes hostnames and hostlist.</p>
<p>For version 1.21 and earlier, hostnames were allowed to contain exactly upper and lower case A-Z and the digits 0-9. This meant that you could not grep for names like &quot;rack02-pos13&quot;. From version 1.22, the code dynamically adds additional characters from the hostlist provided on the command line, so that it will work to grep for hostnames containing those characters.</p>
 <h2>AUTHOR</h2>
<p>Written by Kent Engström &lt;kent@nsc.liu.se&gt;.</p>
<p>The program is published at http://www.nsc.liu.se/~kent/python-hostlist/</p>
 <h2>SEE ALSO</h2>
<p><i>hostlist</i> (1)</p>
<p>The hostlist expression syntax is used by several programs developed at <b>LLNL</b> (https://computing.llnl.gov/linux/), for example <b>SLURM</b> (https://computing.llnl.gov/linux/slurm/) and <b>Pdsh</b> (https://computing.llnl.gov/linux/pdsh.html).</p>
<p>See the <b>HOSTLIST EXPRESSIONS</b> section of the <b><a href="/docs/linux/man/1-pdsh/">pdsh</a></b>(1) manual page for a short introduction to the hostlist syntax.</p>
