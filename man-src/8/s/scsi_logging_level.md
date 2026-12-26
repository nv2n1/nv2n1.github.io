---
title: "scsi_logging_level(8)"
name: "scsi_logging_level"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scsi_logging_level/"
description: "scsi_logging_level – access Linux SCSI logging level information"
---

<p>scsi_logging_level – access Linux SCSI logging level information</p> <h2>SYNOPSIS</h2>
<pre><code>scsi_logging_level [--all=LEV] [--create]
    [--error=LEV] [--get] [--help] [--highlevel=LEV]
    [--hlcomplete=LEV] [--hlqueue=LEV] [--ioctl=LEV]
    [--llcomplete=LEV] [--llqueue=LEV] [--lowlevel=LEV]
    [--midlevel=LEV] [--mlcomplete=LEV] [--mlqueue=LEV]
    [--scan=LEV] [--set] [--timeout=LEV]
  [--version]</code></pre><h2>DESCRIPTION</h2>
<p>This bash shell script accesses the Linux SCSI subsystem logging level. The current values can be shown (e.g. with <i>--get</i>) or changed (e.g. with <i>--set</i>). Superuser permissions will typically be required to set the logging level.</p>
<p>One of these options: <i>--create</i>, <i>--get</i> or <i>--set</i> is required. Only one of them can be given.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-a</b>, <b>--all</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is used for all SCSI_LOG fields.</dd> 
<dt><b>-c</b>, <b>--create</b></dt> 
<dd>Options are parsed and placed in internal fields that are displayed but no logging levels are changed within the Linux kernel.</dd> 
<dt><b>-E</b>, <b>--error</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_ERROR field.</dd> 
<dt><b>-g</b>, <b>--get</b></dt> 
<dd>Fetches the current SCSI logging levels from the Linux kernel and displays them.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--highlevel</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_HLQUEUE and SCSI_LOG_HLCOMPLETE fields.</dd> 
<dt><b>--hlcomplete</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_HLCOMPLETE field.</dd> 
<dt><b>--hlqueue</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_HLQUEUE field.</dd> 
<dt><b>-I</b>, <b>--ioctl</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_IOCTL field.</dd> 
<dt><b>--llcomplete</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_LLCOMPLETE field.</dd> 
<dt><b>--llqueue</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_LLQUEUE field.</dd> 
<dt><b>-L</b>, <b>--lowlevel</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_LLQUEUE and SCSI_LOG_LLCOMPLETE fields.</dd> 
<dt><b>-M</b>, <b>--midlevel</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_MLQUEUE and SCSI_LOG_MLCOMPLETE fields.</dd> 
<dt><b>--mlcomplete</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_MLCOMPLETE field.</dd> 
<dt><b>--mlqueue</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_MLQUEUE field.</dd> 
<dt><b>-S</b>, <b>--scan</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_SCAN field.</dd> 
<dt><b>-s</b>, <b>--set</b></dt> 
<dd>Uses the fields specified in this command's options and attempts to apply them to the Linux SCSI subsystem logging levels. Typically superuser permissions will be required to do this.</dd> 
<dt><b>-T</b>, <b>--timeout</b>=<i>LEV</i></dt> 
<dd><i>LEV</i> is placed in the SCSI_LOG_TIMEOUT field.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Outputs the version information and then exits.</dd>
</dl> <h2>NOTES</h2>
<p>The <i>--get</i> and <i>--set</i> options access the /proc/sys/dev/scsi/logging_level pseudo file.</p> <h2>EXIT STATUS</h2>
<p>The exit status of this script is 0 when it is successful. Any other exit status indicates that an error has occurred.</p> <h2>EXAMPLES</h2>
<p>The following will set SCSI_LOG_ERROR to level 5 in the Linux kernel. It requires root permissions:</p>
<p> <br/> scsi_logging_level -s -E 5</p>
<p>So as to not interfere with other SCSI subsystem upper level drivers (ULDs) which most likely will be active at the same time, the Linux sg driver uses SCSI_LOG_TIMEOUT for logging purposes. To see full debugging and trace from the sg driver use:</p>
<p> <br/> scsi_logging_level -s -T 7</p>
<p>The output from the sg driver caused by this will go to the system logs (e.g. /var/log/syslog). To reduce the amount of output use a number lower than 7. Using 0 will turn off the tracing and debug.</p>
<p>To turn on maximum SCSI subsystem logging use:</p>
<p> <br/> scsi_logging_level -s -a 7</p>
<p>That is probably best done on a system that does not use a SCSI command device to hold the root file system, or the file system that holds the system log. Note that SATA disks and USB attached storage nearly always use the SCSI subsystem.</p> <h2>AUTHORS</h2>
<p>Written by IBM. Small alterations by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © IBM Corp. 2006 <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>The software was obtained from an IBM package called s390-tools-1.6.2 found on that company's &quot;developerworks&quot; site. The most recent version of that package at this time is 1.8.3 .</p>
