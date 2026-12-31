---
title: "oddjobd(8)"
name: "oddjobd"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oddjobd/"
description: "oddjobd – privileged operations for unprivileged processes"
---

<p>oddjobd – privileged operations for unprivileged processes</p>
 <h2>SYNOPSIS</h2>
<pre><code>oddjobd [-n] [-d] [-p pidfile] [-c configfile] [-S] [-t timeout]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>oddjobd</i> daemon provides the com.redhat.oddjob service on the system-wide message bus. Each facility which <i>oddjobd</i> provides is provided as a separate D-Bus method.</p>
<p>Any method can be invoked by name by any user, subject to access controls enforced by both D-Bus and <i>oddjobd</i>.</p>
<p>Most methods are implemented as helper programs.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-n</dt> 
<dd>Do not fork and become a daemon process.</dd> 
<dt>-d</dt> 
<dd>Print debugging messages to stderr. Implies <b>-n</b>.</dd> 
<dt>-p pidfile</dt> 
<dd>Store the daemon's process ID in the named file.</dd> 
<dt>-c /etc/oddjobd.conf</dt> 
<dd>Read the daemon's configuration from the named file.</dd> 
<dt>-S</dt> 
<dd>Connect to the session bus instead of the system bus. Used for testing only.</dd> 
<dt>-t timeout</dt> 
<dd>Specifies the amount of time which will pass between attempts to reconnect to the bus if oddjobd is disconnected for any reason. If the specified timeout is above 5, then oddjobd will first attempt to connect up to 10 times at intervals of 5 seconds. The default reconnect timeout is 30 seconds.  </dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt>SIGHUP</dt> 
<dd>Reload the configuration. Client requests which are in the process of being served will run to completion even if the newly-loaded configuration does not include the service, object, interface, or method.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oddjob_request/">oddjob_request</a></b>(1) <b><a href="/docs/linux/man/5-oddjob-conf/">oddjob.conf</a></b>(5) <b><a href="/docs/linux/man/5-oddjobd-conf/">oddjobd.conf</a></b>(5)</p>
