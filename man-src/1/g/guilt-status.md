---

title: "guilt-status(1)"
name: "guilt-status"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-status/"
description: "guilt-status – Print the status of files since the last refresh"
---

<p>guilt-status – Print the status of files since the last refresh</p> <h2>SYNOPSIS</h2>
<pre><code>guilt status [-a|-A] [-c|-C] [-d|-D] [-m|-M] [-r|-R] [-t|-T] [-u|-U] [-x|-X] [-n]</code></pre><h2>DESCRIPTION</h2>
<p>Each file is printed with a prefix that describes it’s status.</p>

 <pre>A   added
C   copied
D   deleted
M   modified
R   renamed
T   type change (e.g., mode)
U   unmerged
?   untracked</pre> <h2>OPTIONS</h2>
<p>-n</p>
<p>Hide status prefix in the output</p>
<p>-a, -A</p>
<p>Display only added files</p>
<p>-c, -C</p>
<p>Display only copied files</p>
<p>-d, -D</p>
<p>Display only deleted files</p>
<p>-m, -M</p>
<p>Display only modified files</p>
<p>-r, -R</p>
<p>Display only renamed files</p>
<p>-t, -T</p>
<p>Display only files with a status change (e.g., mode)</p>
<p>-u, -U</p>
<p>Display only unmerged files</p>
<p>-x, -X</p>
<p>Display only unknown files</p> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Brandon Philips &lt;<b>brandon@ifup.org</b>[2]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
<dl> 
<dt> 2.</dt> 
<dd>brandon@ifup.org</dd>
</dl>
<p>mailto:brandon@ifup.org</p>
