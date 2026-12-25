---
title: "cryptdisks_start(8)"
name: "cryptdisks_start"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptdisks_start/"
description: "cryptdisks_start – wrapper around cryptsetup that parses /etc/crypttab."
---

<p>cryptdisks_start – wrapper around cryptsetup that parses /etc/crypttab.</p> <h2>SYNOPSIS</h2>
<pre><code>cryptdisks_start &lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>cryptdisks_start</b> is a wrapper around <b>cryptsetup</b> that parses <b>/etc/crypttab</b> just like the initscript /etc/init.d/cryptdisks does and starts the dm-crypt mapping that corresponds to <i>&lt;name&gt;</i>.</p>
<p>Note that this wrapper passes <b>--key-file=-</b> to <b>cryptsetup</b>, so the passphrase in any referenced key file must not be followed by a newline character.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-cryptdisks_stop/">cryptdisks_stop</a></i>(8), <i><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></i>(8), <i><a href="/docs/linux/man/5-crypttab/">crypttab</a></i>(5)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jonas Meurer &lt;mejo@debian.org&gt; in December 2007.</p>
