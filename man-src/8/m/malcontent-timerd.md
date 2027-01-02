---
title: "malcontent-timerd(8)"
name: "malcontent-timerd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-malcontent-timerd/"
description: "malcontent-timerd – Parental Controls Timer Daemon"
---

<p>malcontent-timerd – Parental Controls Timer Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>malcontent-timerd [-a bus-address]</code></pre><h2>DESCRIPTION</h2>
<p><b>malcontent-timerd</b> is a coordination process for storing and querying session and app usage records. Child accounts which are under parental control on the computer submit usage records of their time spent using a login session or apps, and <b>malcontent-timerd</b> combines and stores those records for a period of weeks to allow session and app usage limits to be imposed on the child account, and to allow parent users to query the child’s usage of the computer.</p>
<p><b>malcontent-timerd</b> is designed to be run by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), being D-Bus activated. There should be no need to run <b>malcontent-timerd</b> manually. Use <b>malcontent-client</b>(8) to submit usage entries and query session limits and time remaining from the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--bus-address=</b></dt> 
<dd>Address of a D-Bus message bus to connect to. This is intended for debugging use only. (Default: The system bus.)</dd> 
<dt><b>-t</b>, <b>--inactivity-timeout=</b></dt> 
<dd>Inactivity timeout (in milliseconds) to wait before exiting the service if no requests have been made during that period. If set to <b>0</b>, the timeout is disabled and the service will run indefinitely. (Default: 30 seconds.)</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>malcontent-timerd</b> supports the standard GLib environment variables for debugging. These variables are <b>not</b> intended to be used in production:</p>
<dl> 
<dt><i>$G_MESSAGES_DEBUG</i></dt> 
<dd>This variable can contain one or more debug domain names to display debug output for. The value <i>all</i> will enable all debug output. The default is for no debug output to be enabled.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>malcontent-timerd</b> may return one of several error codes if it encounters problems.</p>
<dl> 
<dt>0</dt> 
<dd>No problems occurred. The timer daemon ran, responded to zero or more requests, and then exited due to being explicitly closed, or timing out due to finishing all requests.</dd> 
<dt>1</dt> 
<dd>An invalid option was passed to <b>malcontent-timerd</b> on startup.</dd> 
<dt>2</dt> 
<dd>The D-Bus name for <b>malcontent-timerd</b> was not available.</dd> 
<dt>3</dt> 
<dd><b>malcontent-timerd</b> was run in an inappropriate environment, for example as the root user.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/lib/systemd/system/malcontent-timerd.service</i></dt> 
<dd><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) service file which specifies the runtime environment for <b>malcontent-timerd</b>. See <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>malcontent-client</b>(8), <b>malcontent-timer-extension-agent</b>(8)</p> <h2>BUGS</h2>
<p>Any bugs which are found should be reported on the project website: <br/> <i>https://gitlab.freedesktop.org/pwithnall/malcontent/-/issues</i></p> <h2>AUTHOR</h2>
<p>GNOME Foundation, Inc. Philip Withnall</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 GNOME Foundation, Inc.</p>
