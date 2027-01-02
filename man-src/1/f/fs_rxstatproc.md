---
title: "fs_rxstatproc(1)"
name: "fs_rxstatproc"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_rxstatproc/"
description: "fs_rxstatproc – Manage per-process Rx statistics collection"
---

<p>fs_rxstatproc – Manage per-process Rx statistics collection</p> <h2>SYNOPSIS</h2>
<pre><code>fs rxstatproc [-enable] [-disable] [-clear] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>This command enables or disables the updating of RPC statistics counters related to the entire RX process, or sets the accumulated counter values back to zero.</p> <h2>OPTIONS</h2>
<p>One or more of the following options must be specified:</p>
<dl> 
<dt><b>-enable</b></dt> 
<dd>Enable the collection of process RPC statistics</dd> 
<dt><b>-disable</b></dt> 
<dd>Enable the collection of process RPC statistics</dd> 
<dt><b>-clear</b></dt> 
<dd>Resets all trace counters to zero.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>This command produces no output other than error-messages.</p> <h2>EXAMPLES</h2>
<p>The following command starts collecting statistics:</p>

<pre>   % fs rxstatproc -enable
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>fs</b>(1), <b>fs_rxstatpeer</b>(1), <b>rxdebug</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008. This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Mike Robinson (mike@endpoint.com) for OpenAFS.</p>
