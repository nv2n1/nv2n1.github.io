---
title: "zblocklist(1)"
name: "zblocklist"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zblocklist/"
description: "zblocklist – zmap IP blocklist tool"
---

<p><b>zblocklist</b> - zmap IP blocklist tool</p> <h2>SYNOPSIS</h2>
<pre><code>zblocklist [ -b &lt;blocklist&gt; ] [ -w &lt;allowlist&gt; ] [ OPTIONS... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>ZBlacklist</i> is a network tool for limiting and deduplicating a list of IP addresses using a blocklist or allowlist.</p> <h2>OPTIONS</h2> <h3>BASIC OPTIONS</h3>
<dl> 
<dt><b>-b</b>, <b>--blocklist-file=path</b></dt> 
<dd>File of subnets to exclude, in CIDR notation, one-per line. It is recommended you use this to exclude RFC 1918 addresses, multicast, IANA reserved space, and other IANA special-purpose addresses. An example blocklist file <b>blocklist.conf</b> for this purpose.</dd> 
<dt><b>-w</b>, <b>--allowlist-file=name</b></dt> 
<dd>File of subnets to include, in CIDR notation, one-per line. All other subnets will be excluded.</dd> 
<dt><b>-l</b>, <b>--log-file=name</b></dt> 
<dd>File to log to.</dd> 
<dt><b>--disable-syslog</b></dt> 
<dd>Disable logging messages to syslog.</dd> 
<dt><b>-v</b>, <b>--verbosity</b></dt> 
<dd>Level of log detail (0-5, default=3)</dd> 
<dt><b>--no-duplicate-checking</b></dt> 
<dd>Don´t deduplicate input addresses. Default is false.</dd> 
<dt><b>--ignore-blocklist-errors</b></dt> 
<dd>Ignore invalid, malformed, or unresolvable entries in the blocklist/allowlist. Default is false.</dd> 
<dt><b>--ignore-input-errors</b></dt> 
<dd>Don´t print invalid entries in the input. Default is false.</dd>
</dl> <h3>ADDITIONAL OPTIONS</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit  </dd>
</dl>
