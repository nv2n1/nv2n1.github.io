---
title: "fs_rxstatpeer(1)"
name: "fs_rxstatpeer"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_rxstatpeer/"
description: "fs_rxstatpeer – Manage per-peer Rx statistics collection"
---

<p>fs_rxstatpeer – Manage per-peer Rx statistics collection</p> <h2>SYNOPSIS</h2>
<pre><code>fs rxstatpeer [-clear] [-disable] [-enable] [-help]</code></pre><h2>DESCRIPTION</h2>
<p><b>fs rxstatpeer</b> manipulates some of the Rx protocol counters in the OpenAFS kernel interface.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-clear</b></dt> 
<dd>Clear the Rx stats for peers in the kernel module.</dd> 
<dt><b>-disable</b></dt> 
<dd>Disable logging of Rx stats for peers in the kernel module.</dd> 
<dt><b>-enable</b></dt> 
<dd>Enable logging of Rx stats for peers in the kernel module.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>This command produces no output other than error messages.</p> <h2>EXAMPLES</h2>
<p>Enable Rx Stats for peers:</p>

<pre>   % fs rxstatpeer -enable
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>fs</b>(1), <b>fs_rxstatproc</b>(1), <b>rxdebug</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
