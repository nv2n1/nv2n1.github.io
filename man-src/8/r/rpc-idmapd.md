---
title: "rpc.idmapd(8)"
name: "rpc-idmapd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpc-idmapd/"
description: "rpc.idmapd – NFSv4 ID <-> Name Mapper"
---

<p><code>rpc.idmapd</code> – NFSv4 ID &lt;-&gt; Name Mapper</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rpc.idmapd</code></td> <td>[<code>-h</code>] [<code>-f</code>] [<code>-v</code>] [<code>-C</code>] [<code>-S</code>] [<code>-p</code> <var>path</var>] [<code>-c</code> <var>path</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>rpc.idmapd</code> is the NFSv4 ID &lt;-&gt; name mapping daemon. It provides functionality to the NFSv4 kernel client and server, to which it communicates via upcalls, by translating user and group IDs to names, and vice versa.</p>
<p>The system derives the <i>user</i> part of the string by performing a password or group lookup. The lookup mechanism is configured in /etc/idmapd.conf</p>
<p>By default, the <i>domain</i> part of the string is the system's DNS domain name. It can also be specified in /etc/idmapd.conf if the system is multi-homed, or if the system's DNS domain name does not match the name of the system's Kerberos realm.</p>
<p>When the domain is not specified in /etc/idmapd.conf the local DNS server will be queried for the <b>_nfsv4idmapdomain</b> text record. If the record exists that will be used as the domain. When the record does not exist, the domain part of the DNS domain will used.</p>
<p>Note that on more recent kernels only the NFSv4 server uses <code>rpc.idmapd</code>. The NFSv4 client instead uses <a href="/docs/linux/man/8-nfsidmap/">nfsidmap</a>(8), and only falls back to <code>rpc.idmapd</code> if there was a problem running the <a href="/docs/linux/man/8-nfsidmap/">nfsidmap</a>(8) program.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>Display usage message.</dd> 
<dt><code>-v</code></dt> 
<dd>Increases the verbosity level (can be specified multiple times).</dd> 
<dt><code>-f</code></dt> 
<dd>Runs <code>rpc.idmapd</code> in the foreground and prints all output to the terminal.</dd> 
<dt><code>-p</code> <var>path</var></dt> 
<dd>Specifies the location of the RPC pipefs to be <var>path</var>. The default value is &quot;/var/lib/nfs/rpc_pipefs&quot;.</dd> 
<dt><code>-c</code> <var>path</var></dt> 
<dd>Use configuration file <var>path</var>. This option is deprecated.</dd> 
<dt><code>-C</code></dt> 
<dd>Client-only: perform no idmapping for any NFS server, even if one is detected.</dd> 
<dt><code>-S</code></dt> 
<dd>Server-only: perform no idmapping for any NFS client, even if one is detected.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p><code>rpc.idmapd</code> recognizes the following value from the <b>[general]</b> section of the /etc/nfs.conf configuration file:</p>
<dl> 
<dt><b>pipefs-directory</b></dt> 
<dd>Equivalent to <b>-p</b>.</dd>
</dl>
<p>All other settings related to id mapping are found in the /etc/idmapd.conf configuration file.</p> <h2>EXAMPLES</h2>
<p><code>rpc.idmapd -f -vvv</code></p>
<p>Runs <code>rpc.idmapd</code> printing all messages to console, and with a verbosity level of 3.</p> <h2>FILES</h2>
<p>/etc/idmapd.conf, /etc/nfs.conf</p> <h2>SEE ALSO</h2>
<p>idmapd.conf(5), nfs.conf(5), <a href="/docs/linux/man/8-nfsidmap/">nfsidmap</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>rpc.idmapd</code> software has been developed by Marius Aamodt Eriksen ⟨marius@citi.umich.edu⟩.</p>
