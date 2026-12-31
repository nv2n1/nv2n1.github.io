---
title: "dump-utmp(8)"
name: "dump-utmp"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dump-utmp/"
description: "dump-utmp – print an utmp file in human-readable format."
---

<p>dump-utmp – print an utmp file in human-readable format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>dump-acct [-r|--reverse] [-R|--raw] [-n|--num recs] [-h|--help] [ files]</code></pre><h2>DESCRIPTION</h2>
<p><b>dump-acct</b> <i>filename</i> prints a list of all logins. This list is usually written in <i>/var/log/wtmp</i>.</p>
<p>All fields are separated by vertical line. Fields are: <i>user name</i>, <i>tty</i>, <i>type</i>, <i>id</i>, <i>pid</i>, <i>hostaddr</i>, <i>host</i>, <i>time</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints the usage string and default locations of system files to standard output and exits.</dd> 
<dt><b>-n, --num recs</b></dt> 
<dd>Number of lines to print.</dd> 
<dt><b>-r, --reverse</b></dt> 
<dd>Start printing from last records.</dd> 
<dt><b>-R, --raw</b></dt> 
<dd>Print raw records, not human-readable.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>wtmp</i></dt> 
<dd>The system wide login record file. See <b><a href="/docs/linux/man/5-wtmp/">wtmp</a></b>(5) for further details.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/5-wtmp/">wtmp</a></b>(5), <b><a href="/docs/linux/man/8-init/">init</a></b>(8), <b><a href="/docs/linux/man/8-sa/">sa</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>The GNU accounting utilities were written by Noel Cragg &lt;noel@gnu.ai.mit.edu&gt;.</p>
<p>This manual page was written by Ognyan Kulev &lt;ogi@fmi.uni-sofia.bg&gt; and updated by Daniel Baumann &lt;daniel@debian.org&gt; for the Debian project (but may be used by others).</p>
