---
title: "checkgid(8)"
name: "checkgid"
section: "8"
letter: "c"
url: "/docs/linux/man/8-checkgid/"
description: "checkgid – checks the gid"
---

<p>checkgid – checks the gid</p> <h2>SYNOPSIS</h2>
<pre><code>checkgid group</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>checkgid</b> command.</p>
<p><b>checkgid</b> is a program that checks whether it can setgid to the group specified. This is to see if it is a valid group for apache2 to use at runtime. If the user (should be run as superuser) is in that group, or can setgid to it, it will return 0.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Stone &lt;daniel@sfarc.net&gt; for the Debian GNU/Linux distribution, as the original did not have a manpage.</p>
