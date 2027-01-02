---
title: "cdist-type__process(7)"
name: "cdist-type__process"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__process/"
description: "cdist-type__process – Start or stop process"
---

<p>cdist-type__process – Start or stop process</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to define the state of a process.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>name</b></dt> 
<dd>Process name to match on when using pgrep -f -x. <p>This is useful, if the name starts with a &quot;/&quot;, because the leading slash is stripped away from the object id by cdist.</p> </dd> 
<dt><b>stop</b></dt> 
<dd>Executable to use for stopping the process.</dd> 
<dt><b>start</b></dt> 
<dd>Executable to use for starting the process.</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>started</b></dt> 
<dd>The process was started.</dd> 
<dt><b>stopped</b></dt> 
<dd>The process was stopped.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Start if not running
__process /usr/sbin/syslog-ng --state present
# Start if not running with a different binary
__process /usr/sbin/nginx --state present --start &quot;/etc/rc.d/nginx start&quot;
# Stop the process using kill (the type default) - DO NOT USE THIS
__process /usr/sbin/sshd --state absent
# Stop the process using /etc/rc.d/sshd stop - THIS ONE NOT AS WELL
__process /usr/sbin/sshd --state absent --stop &quot;/etc/rc.d/sshd stop&quot;
# Ensure cups is running, which runs with -C ...:
__process cups --start &quot;/etc/rc.d/cups start&quot; --state present \
   --name &quot;/usr/sbin/cupsd -C /etc/cups/cupsd.conf&quot;
# Ensure rpc.statd is running (which usually runs with -L) using a regexp
__process rpcstatd --state present --start &quot;/etc/init.d/statd start&quot; \
    --name &quot;rpc.statd.*&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__start_on_boot</b>(7)</p> <h2>AUTHORS</h2>
<pre>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;
Thomas Eckert &lt;&lt;tom--@--it-eckert.de&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2011-2012 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
