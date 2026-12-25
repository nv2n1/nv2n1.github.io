---
title: "cryptdisks_stop(8)"
name: "cryptdisks_stop"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptdisks_stop/"
description: "cryptdisks_stop – wrapper around cryptsetup that parses /etc/crypttab."
---

<p>cryptdisks_stop – wrapper around cryptsetup that parses /etc/crypttab.</p> <h2>SYNOPSIS</h2>
<pre><code>cryptdisks_stop &lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>cryptdisks_stop</b> is a wrapper around <b>cryptsetup</b> that parses <b>/etc/crypttab</b> just like the initscript /etc/init.d/cryptdisks does and stops the dm-crypt mapping that corresponds to <i>&lt;name&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-cryptdisks_start/">cryptdisks_start</a></i>(8), <i><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></i>(8), <i><a href="/docs/linux/man/5-crypttab/">crypttab</a></i>(5)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jonas Meurer &lt;mejo@debian.org&gt; in January 2008.</p>
