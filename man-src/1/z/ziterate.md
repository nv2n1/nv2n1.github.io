---
title: "ziterate(1)"
name: "ziterate"
section: "1"
letter: "z"
url: "/docs/linux/man/1-ziterate/"
description: "ziterate – ZMap IP permutation generation file"
---

<p><b>ziterate</b> - ZMap IP permutation generation file</p> <h2>SYNOPSIS</h2>
<pre><code>ziterate [ -b &lt;blocklist&gt; ] [ -w &lt;allowlist&gt; ] [ OPTIONS... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>ZIterate</i> is a network tool that will produce IPv4 addresses in a psuedorandom order similar to how ZMap generates random addresses to be scanned.</p> <h2>OPTIONS</h2> <h3>BASIC OPTIONS</h3>
<dl> 
<dt><b>-p</b>, <b>--target-ports=port(s)</b></dt> 
<dd>List of TCP/UDP ports and/or port ranges to scan. (e.g., 80,443,100-105). Use ´*´ to scan all ports, including port 0. If no port is specified, ziterate will output only IPs.</dd> 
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
<dt><b>--ignore-blocklist-errors</b></dt> 
<dd>Ignore invalid entries in the blocklist. Default is false.</dd> 
<dt><b>--seed=n</b></dt> 
<dd>Seed used to select address permutation.</dd> 
<dt><b>-n</b>, <b>--max-targets=n</b></dt> 
<dd>Cap number of IPs to generate (as a number or a percentage of the address space)</dd>
</dl> <h3>SHARDING</h3>
<dl> 
<dt><b>--shards=n</b></dt> 
<dd>Total number of shards.</dd> 
<dt><b>--shard=n</b></dt> 
<dd>Shard this scan is targeting. Zero indexed.</dd>
</dl> <h3>ADDITIONAL OPTIONS</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help text and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit.  </dd>
</dl>
