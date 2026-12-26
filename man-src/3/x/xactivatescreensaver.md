---
title: "xactivatescreensaver(3)"
name: "xactivatescreensaver"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xactivatescreensaver/"
description: "XSetScreenSaver, XForceScreenSaver, XActivateScreenSaver, XResetScreenSaver, XGetScreenSaver – manipulate the screen saver"
---

<p>XSetScreenSaver, XForceScreenSaver, XActivateScreenSaver, XResetScreenSaver, XGetScreenSaver – manipulate the screen saver</p> <h2>SYNTAX</h2>
<p>int XSetScreenSaver(Display *<i>display</i>, int <i>timeout</i>, int <i>interval</i>, int <i>prefer_blanking</i>, int <i>allow_exposures</i>);</p>
<p>int XForceScreenSaver(Display *<i>display</i>, int <i>mode</i>);</p>
<p>int XActivateScreenSaver(Display *<i>display</i>);</p>
<p>int XResetScreenSaver(Display *<i>display</i>);</p>
<p>int XGetScreenSaver(Display *<i>display</i>, int *<i>timeout_return</i>, int *<i>interval_return</i>, int *<i>prefer_blanking_return</i>, int *<i>allow_exposures_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>allow_exposures</i></dt> 
<dd>Specifies the screen save control values. You can pass <b>DontAllowExposures</b>, <b>AllowExposures</b>, or <b>DefaultExposures</b>.</dd> 
<dt><i>allow_exposures_return</i></dt> 
<dd>Returns the current screen save control value (<b>DontAllowExposures</b>, <b>AllowExposures</b>, or <b>DefaultExposures</b>).</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>interval</i></dt> 
<dd>Specifies the interval, in seconds, between screen saver alterations.</dd> 
<dt><i>interval_return</i></dt> 
<dd>Returns the interval between screen saver invocations.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the mode that is to be applied. You can pass <b>ScreenSaverActive</b> or <b>ScreenSaverReset</b>.</dd> 
<dt><i>prefer_blanking</i></dt> 
<dd>Specifies how to enable screen blanking. You can pass <b>DontPreferBlanking</b>, <b>PreferBlanking</b>, or <b>DefaultBlanking</b>.</dd> 
<dt><i>prefer_blanking_return</i></dt> 
<dd>Returns the current screen blanking preference (<b>DontPreferBlanking</b>, <b>PreferBlanking</b>, or <b>DefaultBlanking</b>).</dd> 
<dt><i>timeout</i></dt> 
<dd>Specifies the timeout, in seconds, until the screen saver turns on.</dd> 
<dt><i>timeout_return</i></dt> 
<dd>Returns the timeout, in seconds, until the screen saver turns on.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Timeout and interval are specified in seconds. A timeout of 0 disables the screen saver (but an activated screen saver is not deactivated), and a timeout of -1 restores the default. Other negative values generate a <b>BadValue</b> error. If the timeout value is nonzero, <b>XSetScreenSaver</b> enables the screen saver. An interval of 0 disables the random-pattern motion. Both values are limited to a 16-bit signed integer range by the wire protocol, despite the C prototype. If no input from devices (keyboard, mouse, and so on) is generated for the specified number of timeout seconds once the screen saver is enabled, the screen saver is activated.</p>
<p>For each screen, if blanking is preferred and the hardware supports video blanking, the screen simply goes blank. Otherwise, if either exposures are allowed or the screen can be regenerated without sending <b>Expose</b> events to clients, the screen is tiled with the root window background tile randomly re-origined each interval seconds. Otherwise, the screens' states do not change, and the screen saver is not activated. The screen saver is deactivated, and all screen states are restored at the next keyboard or pointer input or at the next call to <b>XForceScreenSaver</b> with mode <b>ScreenSaverReset</b>.</p>
<p>If the server-dependent screen saver method supports periodic change, the interval argument serves as a hint about how long the change period should be, and zero hints that no periodic change should be made. Examples of ways to change the screen include scrambling the colormap periodically, moving an icon image around the screen periodically, or tiling the screen with the root window background tile, randomly re-origined periodically.</p>
<p><b>XSetScreenSaver</b> can generate a <b>BadValue</b> error.</p>
<p>If the specified mode is <b>ScreenSaverActive</b> and the screen saver currently is deactivated, <b>XForceScreenSaver</b> activates the screen saver even if the screen saver had been disabled with a timeout of zero. If the specified mode is <b>ScreenSaverReset</b> and the screen saver currently is enabled, <b>XForceScreenSaver</b> deactivates the screen saver if it was activated, and the activation timer is reset to its initial state (as if device input had been received).</p>
<p><b>XForceScreenSaver</b> can generate a <b>BadValue</b> error.</p>
<p>The <b>XActivateScreenSaver</b> function activates the screen saver.</p>
<p>The <b>XResetScreenSaver</b> function resets the screen saver.</p>
<p>The <b>XGetScreenSaver</b> function gets the current screen saver values.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
