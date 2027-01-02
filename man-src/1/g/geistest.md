---
title: "geistest(1)"
name: "geistest"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geistest/"
description: "geistest – test operation of the GEIS API"
---

<p>geistest – test operation of the GEIS API</p>
 <h2>SYNOPSIS</h2>
<pre><code>geistest [ -w windowid ] [ -d deviceid ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page explains the <b>geistest</b> program. This program is a test driver for verifying the recognition and propagation of gestures through the GEIS API.</p>
<p>Hitting any key on the keyboard will exit the program gracefully.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-w</dt> 
<dd>Specifies the <i>windowId</i> of a specific window to associate with gestures. Particularly useful with touchscreens. If this argument is not set, the default action is to read gestures on all windows. <p>The <i>windowId</i> can be determined using the program <b>xwininfo</b>.</p>  </dd> 
<dt>-d</dt> 
<dd>Specifies the <i>deviceId</i> of a specific input device to be tested for multi-touch gestural input. If this argument is not set, the default action is to listen to multi-touch input on all devices. This argument may be used more than once to specify multiple input devices. <p>The <i>deviceId</i> can be determined using the program <b>xinput</b>.</p>  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GEIS_DEBUG</dt> 
<dd>Enables GEIS library diagnostic messages on stderr.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>gesturetest(1)</p>
