---
title: "xkblatchmodifiers(3)"
name: "xkblatchmodifiers"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkblatchmodifiers/"
description: "XkbLatchModifiers – Latches and unlatches any of the eight real keyboard modifiers"
---

<p>XkbLatchModifiers – Latches and unlatches any of the eight real keyboard modifiers</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbLatchModifiers (Display
    *display, unsigned int device_spec,
    unsigned int affect, unsigned int
    values);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to the X server</dd> 
<dt><i>device_spec</i></dt> 
<dd>device ID, or XkbUseCoreKbd</dd> 
<dt><i>affect</i></dt> 
<dd>mask of real modifiers whose lock state is to change</dd> 
<dt><i>values</i></dt> 
<dd>1 =&gt; lock, 0 =&gt; unlock; only for modifiers selected by affect</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbLatchModifiers</i> sends a request to the server to latch the real modifiers selected by both <i>affect</i> and <i>values</i> and to unlatch the real modifiers selected by <i>affect</i> , but not selected by <i>values.</i></p>
<p><i>XkbLatchModifiers</i> does not wait for a reply from the server. It returns True if the request was sent, and False otherwise.</p>
<p>The functions in this section that change the use of modifiers use a mask in the parameter affect. It is a bitwise inclusive OR of the legal modifier masks:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;">Table 1 Real Modifier Masks</td> </tr> <tr style="border-bottom-style: solid;"> <td>Mask</td> </tr> <tr> <td>ShiftMask</td> </tr> <tr> <td>LockMask</td> </tr> <tr> <td>ControlMask</td> </tr> <tr> <td>Mod1Mask</td> </tr> <tr> <td>Mod2Mask</td> </tr> <tr> <td>Mod3Mask</td> </tr> <tr> <td>Mod4Mask</td> </tr> <tr> <td>Mod5Mask</td> </tr>
</table> <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The <i>XkbLatchModifiers</i> function returns True if a request was sent to the server to latch the real modifiers selected by both <i>affect</i> and <i>values</i> and to unlatch the real modifiers selected by <i>affect</i> , but not selected by <i>values.</i></dd> 
<dt>False</dt> 
<dd>The <i>XkbLatchModifiers</i> function returns False if the request was not sent.  </dd>
</dl>
