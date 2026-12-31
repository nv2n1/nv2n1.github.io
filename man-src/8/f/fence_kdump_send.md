---
title: "fence_kdump_send(8)"
name: "fence_kdump_send"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_kdump_send/"
description: "fence_kdump_send – send kdump acknowlegement message to cluster nodes"
---

<p>fence_kdump_send – send kdump acknowlegement message to cluster nodes</p> <h2>SYNOPSIS</h2>
<pre><code>fence_kdump_send [OPTIONS]... [NODE]...</code></pre><h2>DESCRIPTION</h2>
<p><i>fence_kdump_send</i> is a utility used to send messages that acknowledge that the node has entered the kdump crash recovery service. This utility is intended to be used the the <i>fence_kdump</i> agent as a means detect that a failed node has entered the kdump crash recovery service. The <i>fence_kdump_send</i> utility is typically run from within the kdump kernel after a cluster node has encountered a kernel panic. Once the cluster node has entered the kdump crash recovery service, <i>fence_kdump_send</i> will periodically send messages to all cluster nodes. When the <i>fence_kdump</i> agent receives a valid message from the failed node, fencing is complete.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p, --ipport=<i>PORT</i></b></dt> 
<dd>IP port number that the <i>fence_kdump</i> agent is using to listen for messages. (default: 7410)</dd> 
<dt><b>-f, --family=<i>FAMILY</i></b></dt> 
<dd>IP network family. Force the <i>fence_kdump_send</i> utility to use a particular network family. Value for <i>FAMILY</i> can be &quot;auto&quot;, &quot;ipv4&quot;, or &quot;ipv6&quot;. (default: auto)</dd> 
<dt><b>-c, --count=<i>COUNT</i></b></dt> 
<dd>Number of messages to send. If <i>COUNT</i> is zero, <i>fence_kdump_send</i> will send messages indefinitely. (default: 0)</dd> 
<dt><b>-i, --interval=<i>INTERVAL</i></b></dt> 
<dd>Time to wait between sending a message. The value for <i>INTERVAL</i> must be greater than zero. (default: 10)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print verbose output.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ryan O'Hara &lt;rohara@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-fence_kdump/">fence_kdump</a>(8), <a href="/docs/linux/man/8-mkdumprd/">mkdumprd</a>(8), <a href="/docs/linux/man/5-kdump-conf/">kdump.conf</a>(5)</p>
