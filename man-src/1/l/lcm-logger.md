---
title: "lcm-logger(1)"
name: "lcm-logger"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lcm-logger/"
description: "lcm-logger – data logger"
---

<p>lcm-logger – data logger</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>lcm-logger </b><i>[options]</i> <i>[FILE]</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p>LCM message logging utility. Subscribes to all channels on an LCM network, and records all messages received to <i>FILE</i>. If <i>FILE</i> is not specified, then a filename is automatically chosen.</p>
 <h2>OPTIONS</h2>
<p>The following options are provided by <b>lcm-logger</b></p>
<dl> 
<dt><b>-c, --channel=<i>CHAN</i></b></dt> 
<dd>Channel string to pass to lcm_subscribe. (default: &quot;.*&quot;)</dd> 
<dt><b>--flush-interval=<i>MS</i></b></dt> 
<dd>Flush the log file to disk every MS milliseconds. (default: 100)</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Overwrite existing files. The default behavior is to fail if the output file already exists.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Shows some help text and exits</dd> 
<dt><b>-i, --increment</b></dt> 
<dd>Automatically append a suffix to <i>FILE</i> such that the resulting filename does not already exist. This option precludes -f and --rotate.</dd> 
<dt><b>-l, --lcm-url=<i>URL</i></b></dt> 
<dd>Log messages on the specified LCM URL</dd> 
<dt><b>-m, --max-unwritten-mb=<i>SIZE</i></b></dt> 
<dd>Maximum size of received but unwritten messages to store in memory before dropping messages. (default: 100 MB)</dd> 
<dt><b>--rotate=<i>NUM</i></b></dt> 
<dd>When creating a new log file, rename existing files out of the way and always write to FILE.0. If FILE.0 already exists, it is renamed to FILE.1. If FILE.1 exists, it is renamed to FILE.2, etc. If FILE.NUM exists, then it is deleted. This option precludes -i.</dd> 
<dt><b>--split-mb=<i>N</i></b></dt> 
<dd>Automatically start writing to a new log file once the log file exceeds N MB in size (can be fractional). This option requires -i or --rotate.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress normal output and only report errors.</dd> 
<dt><b>-s, --strftime</b></dt> 
<dd>Format <i>FILE</i> with strftime.</dd> 
<dt><b>-v, --invert-channels</b></dt> 
<dd>Invert channels. Log everything that <i>CHAN</i> does not match.  </dd>
</dl> <h2>ROTATING AND SPLITTING</h2>
<p>For long-term logging, lcm-logger can rotate through a fixed number of log files, moving to a new log file as existing files reach a maximum size. To do this, use --rotate and --split-mb. For example:</p>
<p> <br/> # Rotate through logfile.0, logfile.1, ... logfile.4 <br/> lcm-logger --rotate=5 --split-mb=2 logfile</p>
<p>Moving to a new file happens either when the current log file size exceeds the limit specified by --split-mb, or when lcm-logger receives a SIGHUP.</p>
 <h2>SIGNALS</h2>
<p>On platforms defining SIGHUP, lcm-logger will react to HUP by closing the active log file and opening a new one.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)</p>
 <h2>COPYRIGHT</h2>
<p>lcm-logger is part of the Lightweight Communications and Marshalling (LCM) project. Permission is granted to copy, distribute and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version. See the file COPYING in the LCM distribution for more details regarding distribution.</p>
<p>LCM is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details. You should have received a copy of the GNU Lesser General Public License along with LCM; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Albert Huang.</p>
