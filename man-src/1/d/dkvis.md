---
title: "dkvis(1)"
name: "dkvis"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dkvis/"
description: "dkvis – visualize disk I/O activity and performance"
---

<p><b>dkvis</b> - visualize disk I/O activity and performance</p> <h2>SYNOPSIS</h2>
<pre><code>dkvis [-brVw] [-m maxrate] [-X ndisk] [-Y nctl] [pmview options] [diskid ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dkvis</b> displays a three dimensional bar chart of disk activity. Each row of bars on the base plane represents a disk controller (or host adapter, or bus), and the bars within a row correspond to the disks attached to the controller.</p>
<p>The label to the left of each row identifies the common part of disk name for all disks in that row, e.g. <b>dks3</b> for all IRIX SCSI disks attached to controller number 3.</p>
<p>The height of the bars is proportional to the activity.</p>
<p>The user can specify a list of disks as <i>diskid</i> arguments using the disk naming scheme reported by</p>
<p>$ pminfo -f disk.dev.total</p>
<p>e.g. <b>hda</b> or <b>dks0d4</b> or <b>sda</b> or <b>scsi/host1/bus0/target4/lun0/disc</b> or <b>20000080e5114459/lun3/c2p1</b> depending on the type of disks. Alternatively, if the <i>diskid</i> argument contains one of the characters <b>^</b> or <b>.</b> or <b>[</b> then <i>diskid</i> will be treated as a regular expression in the style of <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) and the matching set of disk names will be used instead of <i>diskid</i>.</p>
<p>If one or more <i>diskid</i> arguments is specified, only the disks in this list are displayed in the view. The disks are grouped in the scene by controller as in the default scene when all disks are present.</p>
<p><b>dkvis</b> generates a <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) configuration file, and passes most command line options to <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1). Therefore, the command line options <b>-A</b>, <b>-a</b>, <b>-C</b>, <b>-h</b>, <b>-n</b>, <b>-O</b>, <b>-p</b>, <b>-S</b>, <b>-t</b>, <b>-T</b>, <b>-Z</b> and <b>-z</b>, and the user interface are described in the <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) man page.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>The <b>dkvis</b> specific options are:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Report the activity as data throughput in Kbytes per second rather than the default I/O operations per second (IOPS).</dd> 
<dt><b>-m</b></dt> 
<dd>Use <i>maxrate</i> as the maximum activity from which utilization percentages are computed. This effectively specifies the height at which bars will be clipped. If <b>-b</b> is specified the default maximum value is 2048 Kbytes per second, otherwise the default maximum value is 150 IOPS.</dd> 
<dt><b>-r</b></dt> 
<dd>Display the read activity. The default is to display the total (read and write) activity.</dd> 
<dt><b>-V</b></dt> 
<dd>Verbose mode - output the generated <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) configuration file.</dd> 
<dt><b>-w</b></dt> 
<dd>Display the write activity. The default is to display the total (read and write) activity.</dd> 
<dt><b>-X</b></dt> 
<dd>The default arrangement attempts to display up to 12 disks on the same controller in a single row. When more than 12 disks are associated with a controller, additional rows are created in an attempt to achieve a baseplane footprint for the scene that is as close to square as we can manage.</dd>
</dl> <p>The <b>-X</b> option may be used to over-ride the default layout algorithm and force a scene in which each row contains no more than <i>ndisk</i> disks.</p> <dl> 
<dt><b>-Y</b></dt> 
<dd>The default arrangement attempts to display disks for up to 16 controller rows in a single block. When more than 16 controller rows are present, additional blocks are created in an attempt to achieve a baseplane footprint for the scene that is as close to square as we can manage.</dd>
</dl> <p>The <b>-Y</b> option may be used to over-ride the default layout algorithm and force a scene in which blocks are assigned such that each contains no more than <i>nctl</i> controller rows.</p>
<p>For backwards compatibility <b>-R</b> is a deprecated synonym for <b>-Y .</b></p> <p>Only one type of activity can be displayed per invocation of <b>dkvis</b>, hence <b>-r</b> and <b>-w</b> are mutually exclusive.</p> <h2>LAUNCH</h2>
<p>The behavior of <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) when launched from <b>dkvis</b> is dependent on the number of disks in each row. If there are more than 6 controllers then a separate chart will be generated for each column of disks. In other words, the first disk from each controller in one chart, the second disk in the next chart and so on. Otherwise a separate chart will be generated for each disk controller.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_VAR_DIR/config/pmlogger/config.dkvis</b></dt> 
<dd>A <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration file for <b>dkvis</b> metrics.</dd> 
<dt><b>$PCP_SHARE_DIR/lib/pmview-args</b></dt> 
<dd>Shell procedures for parsing <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) command line options.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b>pcp.conf</b>(4).</p> <h2>SEE ALSO</h2>
<p><b>dkstat</b>(1), <b>mpvis</b>(1), <b>nfsvis</b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1), <b>pcp.conf</b>(4) and <b>pcp.env</b>(4).</p>
<p>The <b>Disk</b> and <b>DiskCntrls</b> views for <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1).</p>
