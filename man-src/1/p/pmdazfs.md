---
title: "pmdazfs(1)"
name: "pmdazfs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdazfs/"
description: "pmdazfs – ZFS filesystem performance metrics domain agent (PMDA) for Linux"
---

<p><b>pmdazfs</b> - ZFS filesystem performance metrics domain agent (PMDA) for Linux</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/linux_zfs/pmdazfs [-D debug] [-d domain] [-l logfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdazfs</b> is a Performance Metrics Domain Agent (PMDA) which extracts performance metrics describing the state of the ZFS filesystem from the stats files located in /proc.</p>
<p>The <b>zfs</b> PMDA exports metrics that measure information about caching (ARC, L2ARC, ZIL, VDEV), buffering, RAIDZ, dnode operations and pools IO.</p>
<p>A brief description of the <b>pmdazfs</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>The performance metrics <i>domain</i> number must be set to a unique value.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>zfs.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdazfs</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd>
</dl> <h2>INSTALLATION</h2>
<p>OpenZFS is not included in PCP, and has to be installed on the system from the available packages or source. Once OpenZFS is installed and configured, the stats files should appear in /proc and PMDA can be added to PMCD using the Install script:</p>

<pre># cd $PCP_PMDAS_DIR/zfs
# ./Install
</pre>
<p>To remove PMDA use the Remove script:</p>

<pre># cd $PCP_PMDAS_DIR/zfs
# ./Remove
</pre> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdazfs</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>warn if any of the ZFS stats files cannot be found</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
