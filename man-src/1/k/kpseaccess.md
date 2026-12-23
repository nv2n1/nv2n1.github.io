---

title: "kpseaccess(1)"
name: "kpseaccess"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpseaccess/"
description: "kpseaccess – determine whether a file can be accessed"
---

<p>kpseaccess – determine whether a file can be accessed</p> <h2>SYNOPSIS</h2>
<pre><code>kpseaccess mode file</code></pre><h2>DESCRIPTION</h2>
<p>Exit successfully if <i>file</i> can be accessed with the specified <i>mode</i>. The <i>mode</i> is an optional dash (`<b>-</b>') followed by zero or more letters of <b>rwx</b>, where <b>r</b> is for readable, <b>w</b> is for writable, and <b>x</b> is for executable.</p>
<p>The difference between <b>kpseaccess</b> and <b>test</b> is that the latter looks at the permission bits, while the former checks using the <b><a href="/docs/linux/man/2-access/">access</a></b>(2) system call. This makes a difference when file systems have been mounted read-only.</p> <h2>OPTIONS</h2>
<p><b>kpseaccess</b> accepts the following options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-access/">access</a></b>(2)</p>
