---
title: "xymond_history(8)"
name: "xymond_history"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymond_history/"
description: "xymond_history – xymond worker module for logging status changes"
---

<p>xymond_history – xymond worker module for logging status changes</p> <h2>SYNOPSIS</h2>
<pre><code>xymond_channel --channel=stachg xymond_history [options]</code></pre><h2>DESCRIPTION</h2>
<p>xymond_history is a worker module for xymond, and as such it is normally run via the <i>xymond_channel(8)</i> program. It receives xymond status-change messages from the &quot;stachg&quot; channel via stdin, and uses these to update the history logfiles in a manner that is compatible with the standard Big Brother daemon, bbd.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--histdir=DIRECTORY</dt> 
<dd>The directory for the history files. If not specified, the directory given by the XYMONHISTDIR environment is used.  </dd> 
<dt>--histlogdir=DIRECTORY</dt> 
<dd>The directory for the historical status-logs. If not specified, the directory given by the XYMONHISTLOGS environment is used.  </dd> 
<dt>--minimum-free=N</dt> 
<dd>Sets the minimum percentage of free filesystem space on the $XYMONHISTLOGS directory. If there is less than N% free space, xymond_history will not save the detailed status-logs. Default: 5  </dd> 
<dt>--pidfile=FILENAME</dt> 
<dd>xymond_history writes the process-ID it is running with to this file. This is for use in automated startup scripts. The default file is $XYMONSERVERLOGS/xymond_history.pid.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>XYMONALLHISTLOG</dt> 
<dd>This environment variable controls if the $XYMONHISTDIR/allevents logfile is updated. This file is used by the event-log display on the nongreen html page and the eventlog-webpage, among other things. You can disable it by setting XYMONALLHISTLOGS=FALSE, but this is not recommended.  </dd> 
<dt>XYMONHOSTHISTLOG</dt> 
<dd>This environment variable controls if the $XYMONHISTDIR/HOSTNAME logfile is updated. This file holds a list of all status changes seen for a single host, but is not used by any of the standard Xymon tools. If you do not want to save this, you can disable it by setting XYMONHOSTHISTLOG=FALSE.  </dd> 
<dt>SAVESTATUSLOG</dt> 
<dd>This environment variable controls if the historical status-logs are saved whenever a status change occurs. These logfiles are stored in the $XYMONHISTLOGS directory, and are used for the detailed log-display of a status from the Xymon &quot;History&quot; page. If you do not want to save these, you can disable it by setting SAVESTATUSLOG=FALSE. If you want to save all except some specific logs, use SAVESTATUSLOG=TRUE,!TEST1[,!TEST2...] If you want to save none except some specific logs, use SAVESTATUSLOG=FALSE,TEST1[,TEST2...] <br/> NOTE: Status logs will not be saved if there is less than 5% free space on the filesystem hosting the $XYMONHISTLOGS directory. The threshold can be tuned via the &quot;--minimum-free&quot; option.  </dd>
</dl> <h2>FILES</h2>
<p>This module does not rely on any configuration files.</p>
 <h2>SEE ALSO</h2>
<p>xymond_channel(8), xymond(8), xymon(7)</p>
