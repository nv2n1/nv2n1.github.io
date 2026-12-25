---
title: "rpc.svcgssd(8)"
name: "rpc-svcgssd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpc-svcgssd/"
description: "rpc.svcgssd – server-side rpcsec_gss daemon"
---

<p>rpc.svcgssd – server-side rpcsec_gss daemon</p> <h2>SYNOPSIS</h2>
<pre><code>rpc.svcgssd [-n] [-v] [-r] [-i] [-f] [-p principal]</code></pre><h2>DESCRIPTION</h2>
<p>The rpcsec_gss protocol gives a means of using the gss-api generic security api to provide security for protocols using rpc (in particular, nfs). Before exchanging any rpc requests using rpcsec_gss, the rpc client must first establish a security context with the rpc server. The linux kernel's implementation of rpcsec_gss depends on the userspace daemon <b>rpc.svcgssd</b> to handle context establishment on the rpc server. The daemon uses files in the proc filesystem to communicate with the kernel.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Runs <b>rpc.svcgssd</b> in the foreground and sends output to stderr (as opposed to syslogd)</dd> 
<dt><b>-v</b></dt> 
<dd>Increases the verbosity of the output (can be specified multiple times).</dd> 
<dt><b>-r</b></dt> 
<dd>If the rpcsec_gss library supports setting debug level, increases the verbosity of the output (can be specified multiple times).</dd> 
<dt><b>-i</b></dt> 
<dd>If the nfsidmap library supports setting debug level, increases the verbosity of the output (can be specified multiple times).</dd> 
<dt><b>-p</b></dt> 
<dd>Use <i>principal</i> instead of the default nfs/<i>FQDN</i>@<i>REALM</i>.</dd> 
<dt><b>-n</b></dt> 
<dd>Use the system default credentials (host/<i>FQDN</i>@<i>REALM</i>) rather than the default nfs/<i>FQDN</i>@<i>REALM</i>.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>Some of the options that can be set on the command line can also be controlled through values set in the <b>[svcgssd]</b> section of the <i>/etc/nfs.conf</i> configuration file. Values recognized include:</p>
<dl> 
<dt><b>principal</b></dt> 
<dd>If set to <b>system</b> this is equivalent to the <b>-n</b> option. If set to any other value, that is used like the <b>-p</b> option.</dd> 
<dt><b>verbosity</b></dt> 
<dd>Value which is equivalent to the number of <b>-v</b>.</dd> 
<dt><b>rpc-verbosity</b></dt> 
<dd>Value which is equivalent to the number of <b>-r</b>.</dd> 
<dt><b>idmap-verbosity</b></dt> 
<dd>Value which is equivalent to the number of <b>-i</b>.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rpc.<a href="/docs/linux/man/8-gssd/">gssd</a>(8),</b></p> <h2>AUTHORS</h2>
<p>Dug Song &lt;dugsong@umich.edu&gt; <br/> Andy Adamson &lt;andros@umich.edu&gt; <br/> Marius Aamodt Eriksen &lt;marius@umich.edu&gt; <br/> J. Bruce Fields &lt;bfields@umich.edu&gt;</p>
