---
title: "getsebool(8)"
name: "getsebool"
section: "8"
letter: "g"
url: "/docs/linux/man/8-getsebool/"
description: "getsebool – get SELinux boolean value(s)"
---

<p>getsebool – get SELinux boolean value(s)</p> <h2>SYNOPSIS</h2>
<pre><code>getsebool [-a] [boolean]</code></pre><h2>DESCRIPTION</h2>
<p><b>getsebool</b> reports whether a particular SELinux boolean, or all SELinux booleans, are on or off. In certain situations a boolean can be in one state with a pending change to the other state. getsebool will report this as a pending change. The pending value indicates the value that will be applied upon the next boolean commit.</p>
<p>The setting of boolean values occurs in two stages; first the pending value is changed, then the booleans are committed, causing their active values to become their pending values. This allows a group of booleans to be changed in a single transaction, by setting all of their pending values as desired and then committing once.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Show all SELinux booleans.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>Show current state of httpd_can_connect_ftp
# getsebool httpd_can_connect_ftp</pre> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;. The program was written by Tresys Technology.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-setsebool/">setsebool</a></b>(8), <b><a href="/docs/linux/man/8-booleans/">booleans</a></b>(8)</p>
