---
title: "pcp-netstat(1)"
name: "pcp-netstat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-netstat/"
description: "pcp-netstat – Report statistics for different network protocols and network interfaces."
---

<p><b>pcp-netstat</b> - Report statistics for different network protocols and network interfaces.</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] netstat [--statistics] [-p [TCP|IP|UDP|ICMP]] [-i] [-s samples] [-a archive] [-S start_time] [-T end_time]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pcp-netstat</b> command is used for viewing the different kinds of statistics related to the network protocols and the network interfaces. This tool is useful for checking the status of your network interfaces, network connections and for troubleshooting network issues. This tool can also be used to analyze network statistics for all available protocols, including TCP, UDP, ICMP, and IP protocols.</p>
<p>By default <b>pcp-netstat</b> reports live data for the local host. It has the capabilities to analyze the data on the archives as well.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--statistics</b></dt> 
<dd>shows output similar to netstat -s, which displays summary statistics for each protocol</dd> 
<dt><b>-i</b></dt> 
<dd>shows output similar to netstat -i -a -n, which displays a table of all network interfaces</dd> 
<dt><b>-p</b>, <b>--TCP|IP|UDP|ICMP</b></dt> 
<dd>filter network statistics specific to a protocol</dd> 
<dt><b>-a</b> <i>file</i>, <b>--archive</b>=<i>file</i></dt> 
<dd>Fetch /proc/netstat for a specified archive <i>file</i></dd> 
<dt><b>-s</b> <i>count</i>, <b>--samples</b>=<i>count</i></dt> 
<dd>Get the network statistics for specified number of samples <i>count</i></dd> 
<dt><b>-S</b>, <b>--start</b>=<i>time</i></dt> 
<dd>Filter the samples from the archive from the given <i>time</i></dd> 
<dt><b>-T</b>, <b>--finish=time</b></dt> 
<dd>Filter the samples from the archive until the given <i>time</i></dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
