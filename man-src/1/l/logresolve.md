---

title: "logresolve(1)"
name: "logresolve"
section: "1"
letter: "l"
url: "/docs/linux/man/1-logresolve/"
description: "logresolve – Resolve IP-addresses to hostnames in Apache log files"
---

<p>logresolve – Resolve IP-addresses to hostnames in Apache log files</p>
 <h2>SYNOPSIS</h2>
<pre><code>logresolve [ -s filename ] [ -c
    ] &lt; access_log &gt; access_log.new</code></pre><h2>SUMMARY</h2>
<p><b>logresolve</b> is a post-processing program to resolve IP-addresses in Apache's access logfiles. To minimize impact on your nameserver, logresolve has its very own internal hash-table cache. This means that each IP number will only be looked up the first time it is found in the log file.</p>

<p>Takes an Apache log file on standard input. The IP addresses must be the first thing on each line and must be separated from the remainder of the line by a space.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s </b><i>filename</i></dt> 
<dd>Specifies a filename to record statistics.</dd> 
<dt><b>-c</b></dt> 
<dd>This causes <b>logresolve</b> to apply some DNS checks: after finding the hostname from the IP address, it looks up the IP addresses for the hostname and checks that one of these matches the original address.  </dd>
</dl>
