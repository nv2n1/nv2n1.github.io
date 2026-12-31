---
title: "amdump_client(8)"
name: "amdump_client"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amdump_client/"
description: "amdump_client – back up all disks in an Amanda configuration"
---

<p>amdump_client – back up all disks in an Amanda configuration</p> <h2>SYNOPSIS</h2>
<pre><code>amdump_client [-o configoption...] [--config config] CMD [diskname...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Amdump_client</b> initiate backup on the client. There are three commands (CMD):</p>
<p><b>list</b></p>
<p>list all diskname that can be dumped.</p>
<p><b>check</b></p>
<p>Check the configuration of the client and disk.</p>
<p><b>dump</b></p>
<p>Start a backup of the specified diskname, or all diskname if none are specified.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8), <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
