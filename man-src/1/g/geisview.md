---
title: "geisview(1)"
name: "geisview"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geisview/"
description: "geisview – view operation of the GEIS API"
---

<p>geisview – view operation of the GEIS API</p>
 <h2>SYNOPSIS</h2>
<pre><code>geisview [ -V ] [ -w windowid ] [ -b backend ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page explains the <b>geisview</b> program. This program is a test driver for verifying the recognition and propagation of gestures through the GEIS API.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-V</dt> 
<dd>Prints the version number of the program and exits.  </dd> 
<dt>-w</dt> 
<dd>Specifies the <i>windowId</i> of a specific window to associate with gestures. Particularly useful with touchscreens. If this argument is not set, the default action is to read gestures on the root window. <p>The <i>windowId</i> can be determined using the program <b>xwininfo</b>.</p>  </dd> 
<dt>-b</dt> 
<dd>Specifies the recognizer <i>back end</i> to use. <p>The following are valid back end selections.</p> </dd>
</dl> 
<dl> 
<dt>dbus</dt> 
<dd>Uses the DBus back end to connect to a running GEIS server (default).</dd> 
<dt>grail</dt> 
<dd>Uses the dynamically loaded grail back end (default fallback).</dd> 
<dt>mock</dt> 
<dd>Uses a mock back end for testing.</dd> 
<dt>xcb</dt> 
<dd>Uses the pre-XI2 back end (may not be available).</dd>
</dl>  <h2>ENVIRONMENT</h2>
<dl> 
<dt>GEIS_DEBUG</dt> 
<dd>Enables GEIS library diagnostic messages on stderr.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>geistest(1)</p>
