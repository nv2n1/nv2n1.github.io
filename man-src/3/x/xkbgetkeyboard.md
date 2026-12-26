---
title: "xkbgetkeyboard(3)"
name: "xkbgetkeyboard"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetkeyboard/"
description: "XkbGetKeyboard – Retrieves one or more components of a keyboard device description"
---

<p>XkbGetKeyboard – Retrieves one or more components of a keyboard device description</p> <h2>SYNOPSIS</h2>
<pre><code>XkbDescPtr XkbGetKeyboard (Display
    *display, unsigned int which,
    unsigned int device_spec);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to the X server</dd> 
<dt><i>device_spec</i></dt> 
<dd>device ID, or XkbUseCoreKbd</dd> 
<dt><i>bits_to_change</i></dt> 
<dd>determines events to be selected / deselected</dd> 
<dt><i>values_for_bits</i></dt> 
<dd>1=&gt;select, 0-&gt;deselect; for events in bits_to_change</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XkbGetKeyboard</b> allocates and returns a pointer to a keyboard description. It queries the server for those components specified in the <i>which</i> parameter for device <i>device_spec</i> and copies the results to the XkbDescRec it allocated. The remaining fields in the keyboard description are set to NULL. The valid masks for <i>which</i> are those listed in Table 1.</p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;">Table 1 Mask Bits for XkbDescRec</td> </tr> <tr style="border-bottom-style: solid;"> <td>Mask Bit</td> <td>XkbDescRec Field</td> <td>Value</td> </tr> <tr> <td>XkbControlsMask</td> <td>ctrls</td> <td>(1L&lt;&lt;0)</td> </tr> <tr> <td>XkbServerMapMask</td> <td>server</td> <td>(1L&lt;&lt;1)</td> </tr> <tr> <td>XkbIClientMapMask</td> <td>map</td> <td>(1L&lt;&lt;2)</td> </tr> <tr> <td>XkbIndicatorMapMask</td> <td>indicators</td> <td>(1L&lt;&lt;3)</td> </tr> <tr> <td>XkbNamesMask</td> <td>names</td> <td>(1L&lt;&lt;4)</td> </tr> <tr> <td>XkbCompatMapMask</td> <td>compat</td> <td>(1L&lt;&lt;5)</td> </tr> <tr> <td>XkbGeometryMask</td> <td>geom</td> <td>(1L&lt;&lt;6)</td> </tr> <tr> <td>XkbAllComponentsMask</td> <td>All Fields</td> <td>(1L&lt;&lt;7)</td> </tr>
</table>
<p><b>XkbGetKeyboard</b> is used to read the current description for one or more components of a keyboard device. It calls <b><a href="/docs/linux/man/3-xkbgetkeyboardbyname/">XkbGetKeyboardByName</a></b>(3) as follows:</p>
<p><i>XkbGetKeyboardByName(dpy, device_spec,</i> NULL, <i>which, which,</i> False).</p>
<p>If successful, <b>XkbGetKeyboard</b> returns a pointer to a newly allocated <b>XkbDescRec</b> structure, which is described in <b><a href="/docs/linux/man/3-xkbgetkeyboardbyname/">XkbGetKeyboardByName</a></b>(3), and which should be freed with <b><a href="/docs/linux/man/3-xkbfreekeyboard/">XkbFreeKeyboard</a></b>(3). If <b>XkbGetKeyboard</b> does not succeed, it returns <b>NULL</b>.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><small>BadAlloc</small></dt> 
<dd>Unable to allocate storage</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbgetkeyboardbyname/">XkbGetKeyboardByName</a></b>(3)</p>
