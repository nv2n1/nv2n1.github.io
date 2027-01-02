---
title: "playerctld(1)"
name: "playerctld"
section: "1"
letter: "p"
url: "/docs/linux/man/1-playerctld/"
description: "playerctld – maintain an ordered list of controllable media players for playerctl"
---

<p><b>playerctld</b> - maintain an ordered list of controllable media players for playerctl</p> <h2>SYNOPSIS</h2>
<p>playerctld [OPTION] COMMAND</p><p>playerctld --help</p><h2>DESCRIPTION</h2>
<p><b>playerctld</b> runs as a user-controlled daemon, monitoring controllable media players for <b>playerctl</b> in the order that they are started. <b>playerctld</b> allows a user to navigate forwards and backwards through the list of available media players using the shift and unshift commands.</p> <h2>COMMANDS</h2>
<dl> 
<dt>daemon</dt> 
<dd>start playerctld as a daemon</dd> 
<dt>shift</dt> 
<dd>shift to next controllable player</dd> 
<dt>unshift</dt> 
<dd>unshift to previous controllable player</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>show usage details and exit</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Upstream bug tracker: https://github.com/altdesktop/playerctl/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Tony Crisci</p> <h2>AUTHOR</h2>
<p>This manual page is based on the playerctld program. It was created by Nick Morrott <a href="mailto:nickm@debian.org">nickm@debian.org</a> for the Debian GNU/Linux system, but may be used by others</p> <h2>SEE ALSO</h2>
<p><b>playerctl</b>(1)</p>
