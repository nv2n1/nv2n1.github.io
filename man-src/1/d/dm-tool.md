---

title: "dm-tool(1)"
name: "dm-tool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dm-tool/"
description: "dm-tool – a tool to control the display manager"
---

<p>dm-tool – a tool to control the display manager</p> <h2>SYNOPSIS</h2>
<pre><code>dm-tool [ OPTIONS ] COMMAND [ ARGS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>dm-tool</b> is a tool to communicate with the LightDM display manager.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--version</b></dt> 
<dd>Show release version</dd> 
<dt><b>--session-bus</b></dt> 
<dd>Attempt to connect to the display manager using the session bus. This is useful if you are running a display manager in a test mode. If this option is not present dm-tool will connect using the system bus.</dd> 
<dt>The following commands are available:</dt> 
 
<dt><b>switch-to-greeter</b></dt> 
<dd>Switch to the greeter suitable for logging into a new session.</dd> 
<dt><b>switch-to-user USERNAME [SESSION]</b></dt> 
<dd>Switch to a user session. If this user is already logged in then the display manager will switch to that session, otherwise a new session is started. If authentication is required a greeter will start to collect this. If the session option is provided then this session type will be used, otherwise the default for this user is used.</dd> 
<dt><b>switch-to-guest [SESSION]</b></dt> 
<dd>Switch to a guest session. If the guest session is already active the display manager will switch to that session, otherwise the guest session is started. If the session option is provided then this session type will be used, otherwise the default for the guest user is used.</dd> 
<dt><b>lock</b></dt> 
<dd>Lock the current seat. This will switch to a greeter with a hint that the screen is locked. You can return to this session by authenticating in the greeter.</dd> 
<dt><b>list-seats</b></dt> 
<dd>List the active seats and sessions that are running.</dd> 
<dt><b>add-nested-seat</b></dt> 
<dd>Start an X server inside a session and connect it to a display manager.</dd> 
<dt><b>add-local-x-seat DISPLAY_NUMBER</b></dt> 
<dd>Connect an existing X server to the display manager.</dd> 
<dt><b>add-seat TYPE [NAME=VALUE...]</b></dt> 
<dd>Add a dynamic seat.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>XDG_SEAT_PATH</b></dt> 
<dd>Used by dm-tool to determine in which display manager session it's running. When executing <b>dm-tool</b> outside of a display-manager use its <b>list-seats</b> command to show active sessions and set the session to connect to with: <b>export XDG_SEAT_PATH=/org/freedesktop/DisplayManager/SeatX</b> where <b>SeatX</b> is one of the listed sessions.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lightdm/">lightdm</a></b>(1)</p>
