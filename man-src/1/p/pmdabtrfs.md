---
title: "pmdabtrfs(1)"
name: "pmdabtrfs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdabtrfs/"
description: "pmdabtrfs – btrfs filesystem performance metrics domain agent (PMDA)"
---

<p><b>pmdabtrfs</b> - btrfs filesystem performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/btrfs/pmdabtrfs [-D debug] [-d domain] [-l logfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdabtrfs</b> is a Performance Metrics Domain Agent (PMDA) which extracts performance metrics from the btrfs filesystem via sysfs (<b>/sys/fs/btrfs</b>).</p>
<p>The <b>btrfs</b> PMDA exports metrics covering filesystem information (label, sizes, generation, checksum algorithm), transaction commit statistics, space allocation for data, metadata and system block groups, per-device error statistics, and async discard statistics.</p>
<p>Metrics are organized into two instance domains: one for btrfs filesystems (keyed by UUID) and one for devices (keyed by UUID::devid). Labels are provided for each instance, including the filesystem UUID, label, and device ID where applicable.</p>
<p>A brief description of the <b>pmdabtrfs</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>The performance metrics <i>domain</i> number must be set to a unique value.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>btrfs.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdabtrfs</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd>
</dl> <h2>INSTALLATION</h2>
<p>The btrfs PMDA requires a Linux system with one or more mounted btrfs filesystems. The PMDA reads statistics from sysfs and does not require root privileges.</p>
<p>Install the PMDA using the Install script:</p>

<pre># cd $PCP_PMDAS_DIR/btrfs
# ./Install
</pre>
<p>To remove the PMDA use the Remove script:</p>

<pre># cd $PCP_PMDAS_DIR/btrfs
# ./Remove
</pre> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdabtrfs</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>warn if the btrfs sysfs directory cannot be found</td> </tr>
</table> <h2>ENVIRONMENT</h2>
<p>The <b>BTRFS_PATH</b> environment variable can be set to override the default sysfs path (<b>/sys/fs/btrfs</b>) for testing purposes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
