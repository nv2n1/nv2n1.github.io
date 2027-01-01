---
title: "ambackup(8)"
name: "ambackup"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ambackup/"
description: "ambackup – back up all disks in an Amanda configuration"
---

<p>ambackup – back up all disks in an Amanda configuration</p> <h2>SYNOPSIS</h2>
<pre><code>ambackup [-o configoption...] [--config config] [--verbose] CMD [diskname...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ambackup</b> connect to the <b>ambackupd</b> service on an amanda server.</p>
<p><b>Ambackup</b> initiate backup on the client. There are three commands (CMD):</p>
<p><b>list</b></p>
<p>list all diskname that can be dumped.</p>
<p><b>check</b></p>
<p>Check the configuration of the client and disk.</p>
<p><b>backup</b></p>
<p>Start a backup of the specified diskname, or all diskname if none are specified.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8), <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
