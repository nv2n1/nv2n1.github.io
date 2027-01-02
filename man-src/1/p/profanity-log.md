---
title: "profanity-log(1)"
name: "profanity-log"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-log/"
description: "/log – the Profanity /log command."
---

<p>/log – the Profanity /log command.</p>
 <h2>DESCRIPTION</h2>
<p>Manage profanity log settings.</p>
 <h2>SYNOPSIS</h2>
<p>/log where</p><p>/log rotate on|off</p><p>/log maxsize &lt;bytes&gt;</p><p>/log shared on|off</p><p>/log level INFO|DEBUG|WARN|ERROR</p><h2>ARGUMENTS</h2>
<p><b>where</b></p>
<p>Show the current log file location.</p>
<p><b>rotate on|off</b></p>
<p>Rotate log, default on. Does not take effect if you specified a filename yourself when starting Profanity.</p>
<p><b>maxsize &lt;bytes&gt;</b></p>
<p>With rotate enabled, specifies the max log size, defaults to 10485760 (10MB).</p>
<p><b>shared on|off</b></p>
<p>Share logs between all instances, default: on. When off, the process id will be included in the log filename. Does not take effect if you specified a filename yourself when starting Profanity.</p>
<p><b>level INFO|DEBUG|WARN|ERROR</b></p>
<p>Set the log level. Default is INFO. Only works with default log file, not with user provided log file during startup via -f.</p>
