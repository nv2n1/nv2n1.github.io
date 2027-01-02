---
title: "malcontent-timer-extension-agent(8)"
name: "malcontent-timer-extension-agent"
section: "8"
letter: "m"
url: "/docs/linux/man/8-malcontent-timer-extension-agent/"
description: "malcontent-timer-extension-agent – Parental Controls Timer Extension Agent"
---

<p>malcontent-timer-extension-agent – Parental Controls Timer Extension Agent</p> <h2>SYNOPSIS</h2>
<pre><code>malcontent-timer-extension-agent [-a bus-address]</code></pre><h2>DESCRIPTION</h2>
<p><b>malcontent-timer-extension-agent</b> is an agent process for deciding whether to grant extension requests from child accounts which have screen time limits set as part of parental controls.</p>
<p>This implementation of the agent process raises a polkit action to allow a parent to authorize (or reject) the screen time limit extension request using a polkit dialog on the local machine.</p>
<p>Other agent implementations may do more complex checks in future. For example, by messaging the parent’s phone to allow them to authorize/reject requests remotely.</p>
<p><b>malcontent-timer-extension-agent</b> is designed to be run by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), being D-Bus activated. There should be no need to run <b>malcontent-timer-extension-agent</b> manually. Use <b>malcontent-client</b>(8) to request screen time limit extensions from the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--bus-address=</b></dt> 
<dd>Address of a D-Bus message bus to connect to. This is intended for debugging use only. (Default: The system bus.)</dd> 
<dt><b>-t</b>, <b>--inactivity-timeout=</b></dt> 
<dd>Inactivity timeout (in milliseconds) to wait before exiting the service if no requests have been made during that period. If set to <b>0</b>, the timeout is disabled and the service will run indefinitely. (Default: 30 seconds.)</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>malcontent-timer-extension-agent</b> supports the standard GLib environment variables for debugging. These variables are <b>not</b> intended to be used in production:</p>
<dl> 
<dt><i>$G_MESSAGES_DEBUG</i></dt> 
<dd>This variable can contain one or more debug domain names to display debug output for. The value <i>all</i> will enable all debug output. The default is for no debug output to be enabled.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>malcontent-timer-extension-agent</b> may return one of several error codes if it encounters problems.</p>
<dl> 
<dt>0</dt> 
<dd>No problems occurred. The agent ran, responded to zero or more requests, and then exited due to being explicitly closed, or timing out due to finishing all requests.</dd> 
<dt>1</dt> 
<dd>An invalid option was passed to <b>malcontent-timer-extension-agent</b> on startup.</dd> 
<dt>2</dt> 
<dd>The D-Bus name for <b>malcontent-timer-extension-agent</b> was not available.</dd> 
<dt>3</dt> 
<dd><b>malcontent-timer-extension-agent</b> was run in an inappropriate environment, for example as the root user.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/lib/systemd/system/malcontent-timer-extension-agent.service</i></dt> 
<dd><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) service file which specifies the runtime environment for <b>malcontent-timer-extension-agent</b>. See <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>malcontent-client</b>(8), <b>malcontent-timerd</b>(8)</p> <h2>BUGS</h2>
<p>Any bugs which are found should be reported on the project website: <br/> <i>https://gitlab.freedesktop.org/pwithnall/malcontent/-/issues</i></p> <h2>AUTHOR</h2>
<p>GNOME Foundation, Inc. Philip Withnall</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 GNOME Foundation, Inc.</p>
