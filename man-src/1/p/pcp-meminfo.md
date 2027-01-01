---
title: "pcp-meminfo(1)"
name: "pcp-meminfo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-meminfo/"
description: "pcp-meminfo – Report statistics for System Memory."
---

<p><b>pcp-meminfo</b> - Report statistics for System Memory.</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] meminfo [-s samples] [-a archive] [-S start_time] [-T end_time]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pcp-meminfo</b> command is used for viewing the different kinds of stats related to memory. Using various options it helps a user to analyze useful information related to the memory availability. This information includes total memory, memory available, shared memory, etc. By default <b>pcp-meminfo</b> reports live data for the local host.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--archive</b></dt> 
<dd>Fetch /proc/meminfo for a specified archive file</dd> 
<dt><b>-s</b>, <b>--samples</b></dt> 
<dd>Get the meminfo for specified number of samples count</dd> 
<dt><b>-S</b>, <b>--start TIME</b></dt> 
<dd>Filter the samples from the archive from the given time</dd> 
<dt><b>-T</b>, <b>--finish TIME</b></dt> 
<dd>Filter the samples from the archive till the given time</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>NOTES</h2>
<p><b>pcp-meminfo</b> collects information from <b>/proc/meminfo</b> and aims to be command line and output compatible with it.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
