---
title: "pcp-rocestat(1)"
name: "pcp-rocestat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-rocestat/"
description: "pcp-rocestat – Reports statistics for nVidia RoCE devices."
---

<p><b>pcp-rocestat</b> - Reports statistics for nVidia RoCE devices.</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] rocestat [--hw_stats|--lane_stats]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pcp-rocestat</b> tool utilizes ethtool counters for each device and reports throughput per priority queue. By default <b>pcp-rocestat</b> reports live data for the local host. It has the ability to analyze data from PDP archives as well.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--hw_stats</b></dt> 
<dd>Display hardware counters.</dd> 
<dt><b>--lane_stats</b></dt> 
<dd>Display lane statistics.</dd> 
<dt><b>-a</b> <i>archive</i>, <b>--archive</b>=<i>archive</i></dt> 
<dd>Specify the PCP archive to examine.</dd> 
<dt><b>-s</b> <i>samples</i>, <b>--samples</b>=<i>samples</i></dt> 
<dd>Specify number of <i>samples</i> to report.</dd> 
<dt><b>-S</b> <i>starttime</i>, <b>--start</b>=<i>starttime</i></dt> 
<dd>Report the samples from the archive from the given time.</dd> 
<dt><b>-T</b> <i>endtime</i>, <b>--finish</b>=<i>endtime</i></dt> 
<dd>Report samples from the archive until the given time.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
