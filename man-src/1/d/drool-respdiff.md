---
title: "drool-respdiff(1)"
name: "drool-respdiff"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drool-respdiff/"
description: "drool – DNS Replay Tool"
---

<p>drool – DNS Replay Tool</p> <h2>SYNOPSIS</h2>
<pre><code>drool respdiff [ options ] path name file name host port</code></pre><h2>DESCRIPTION</h2>
<p>This tool is to be used in conjunction with the tool-chain <i>respdiff</i> by CZ.NIC (see <i>https://gitlab.labs.nic.cz/knot/respdiff</i>).</p>
<p>It will replay DNS queries found in the PCAP, but only if a correlating response is also found, against the target <i>host</i> and <i>port</i>. The query, original response and the received response is then stored into a LMDB database located at <i>path</i>. The <i>name</i> before the PCAP <i>file</i> and the <i>name</i> before the target <i>host</i> are stored in the meta table which should correspond with the configuration use for <i>respdiff</i> in order for it to be able to read the results correctly.</p> <h2>OPTIONS</h2>
<p>These options are specific for the <b>respdiff</b> command, see <i>drool</i>(1) for generic options.</p>
<dl> 
<dt><b>-D</b></dt> 
<dd>Show DNS queries and responses as processing goes.</dd> 
<dt><b>--no-tcp</b></dt> 
<dd>Do not use TCP.</dd> 
<dt><b>--no-udp</b></dt> 
<dd>Do not use UDP.</dd> 
<dt><b>-T --threads</b></dt> 
<dd>Use threads.</dd> 
<dt><b>--tcp-threads N</b></dt> 
<dd>Set the number of TCP threads to use, default 2.</dd> 
<dt><b>--udp-threads N</b></dt> 
<dd>Set the number of UDP threads to use, default 4.</dd> 
<dt><b>--timeout N.N</b></dt> 
<dd>Set timeout for waiting on responses [seconds.nanoseconds], default 10.0.</dd> 
<dt><b>--size BYTES</b></dt> 
<dd>Set the size (in bytes, multiple of OS page size) of the LMDB database, default 10485760.</dd>
</dl> <h2>DATABASE SIZE</h2>
<p>Note that you will need to set a database size that is large enough for all queries, all original responses, all received responses and all analysis done by <i>respdiff</i> tool-chain in order for a successful analysis to be done.</p> <h2>EXAMPLE</h2>
<p>This example replays a PCAP file against localhost and then uses the <i>respdiff</i> tool-chain to analyze the results.</p>
<p> <br/> $ drool respdiff /lmdb/path pcap file.pcap target 127.0.0.1 53 <br/> $ msgdiff.py /lmdb/path <br/> $ diffsum.py /lmdb/path</p> <h2>SEE ALSO</h2>
<p>drool(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://github.com/DNS-OARC/drool/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
