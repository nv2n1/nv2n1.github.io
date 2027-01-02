---
title: "pdetach(1)"
name: "pdetach"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdetach/"
description: "pdetach – execute detached processes"
---

<p>pdetach – execute detached processes</p> <h2>SYNOPSIS</h2>
<pre><code>args [stdiooptions] command [args...]</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to execute processes that are fully detached from the shell and the user's controlling terminal. Detached processes will not exit if the user logs out. The stdio options can be manipulated to attach the process to another device or file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--error=</b><i>path</i></dt> 
<dd>Set stderr for the detached process.</dd> 
<dt><b>--input=</b><i>path</i></dt> 
<dd>Set stdin for the detached process.</dd> 
<dt><b>--output=</b><i>path</i></dt> 
<dd>Set stdout for the detached process.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>pdetach</b> was written by David Sugar &lt;dyfet@gnutelephony.org&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-commoncpp@gnu.org or bugs@gnutelephony.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2014 David Sugar, Tycho Softworks. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
