---
title: "xssstate(1)"
name: "xssstate"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xssstate/"
description: "xssstate – display X screensaver state"
---

<p>xssstate – display X screensaver state</p> <h2>SYNOPSIS</h2>
<pre><code>xssstate [-i] [-s] [-t] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>xssstate</b> will display the state of the X screensaver extension. See below what can be gathered.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>show the idle time of X11, in milliseconds.</dd> 
<dt><b>-s</b></dt> 
<dd>show the current state of the X screensaver. There is <b>on</b> for the screensaver being active at the moment, <b>off</b> for the screensaver being off and <b>disabled</b> for the screensaver being disabled.</dd> 
<dt><b>-t</b></dt> 
<dd>will show the time that needs to be waited until the screensaver should be activated, in milliseconds.</dd> 
<dt><b>-v</b></dt> 
<dd>show version information</dd>
</dl> <h2>AUTHORS</h2>
<p>See the LICENSE file for the authors.</p> <h2>LICENSE</h2>
<p>See the LICENSE file for the terms of redistribution.</p> <h2>SEE ALSO</h2>
<p><b>slock</b>(1) <b><a href="/docs/linux/man/1-xlock/">xlock</a></b>(1) <b>xss</b>(1)</p> <h2>BUGS</h2>
<p>Please report them.</p>
