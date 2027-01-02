---
title: "fs_nukenfscreds(1)"
name: "fs_nukenfscreds"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_nukenfscreds/"
description: "fs_nukenfscreds – Discard NFS translator tokens"
---

<p>fs_nukenfscreds – Discard NFS translator tokens</p> <h2>SYNOPSIS</h2>
<p>fs nukenfscreds -addr &lt;host&gt; [-help]</p><p>fs nu -a &lt;host&gt; [-h]</p><h2>DESCRIPTION</h2>
<p>When using the NFS translator, it is possible for clients to supply AFS tokens that the NFS translator will use for NFS-originating accesses from a specific host and uid. The <b>fs nukenfscreds</b> command, when run on the translator host, will destroy all tokens for all uids for a specific NFS client host. After this command is run successfully, all accesses for all users from that host will be unauthenticated until they provide AFS tokens again.</p>
<p>This command can be useful in the following scenario. Say you have an NFS client machine accessing a translator, and the machine is decommissioned, and a new machine is brought up with the same IP. If there are credentials associated with certain uids from that host, it is possible that accesses from the new host will use the same credentials from the old host, even if they haven't authenticated. With the <b>fs_nukenfscreds</b> command, you can destroy all credentials associated with the machine when it is decommissioned, ensuring that that situation cannot occur.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-addr</b> &lt;<i>host</i>&gt;</dt> 
<dd>Specifies which host to invalidate tokens for. Specify either a resolvable host name or an IP address.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If the specified tokens were destroyed successfully, no output is generated.</p> <h2>EXAMPLES</h2>
<p>The following example destroys credentials from all PAGs for the NFS translator client host 198.51.100.20:</p>

<pre>   % fs nukenfscreds -addr 198.51.100.20
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>fs_exportafs</b>(1), <b>klog</b>(1), <b>knfs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013 Sine Nomine Associates</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Andrew Deason for OpenAFS.</p>
