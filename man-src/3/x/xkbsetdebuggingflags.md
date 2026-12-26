---
title: "xkbsetdebuggingflags(3)"
name: "xkbsetdebuggingflags"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbsetdebuggingflags/"
description: "XkbSetDebuggingFlags – Change the values of any of the debug controls"
---

<p>XkbSetDebuggingFlags – Change the values of any of the debug controls</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbSetDebuggingFlags (Display
    *display, unsigned int mask,
    unsigned int flags, char *msg,
    unsigned int ctrls_mask, unsigned int
    ctrls, unsigned int *ret_flags,
    unsigned int *ret_ctrls);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to X server</dd> 
<dt><i>mask</i></dt> 
<dd>mask selecting debug output flags to change</dd> 
<dt><i>flags</i></dt> 
<dd>values for debug output flags selected by mask</dd> 
<dt><i>msg</i></dt> 
<dd>message to print right now</dd> 
<dt><i>ctrls_mask</i></dt> 
<dd>mask selecting debug controls to change</dd> 
<dt><i>ctrls</i></dt> 
<dd>values for debug controls selected by ctrls_mask</dd> 
<dt><i>ret_flags</i></dt> 
<dd>resulting state of all debug output flags</dd> 
<dt><i>ret_ctrls</i></dt> 
<dd>resulting state of all debug controls</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The debugging aids are intended for use primarily by Xkb implementors and are optional in any implementation.</p>
<p>There are two bitmasks that may be used to control debugging. One bitmask controls the output of debugging information, and the other controls behavior. Both bitmasks are initially all zeros.</p>
<p>To change the values of any of the debug controls, use <i>XkbSetDebuggingFlags.</i></p>
<p><i>XkbSetDebuggingFlags</i> modifies the debug output flags as specified by <i>mask</i> and flags, modifies the debug controls flags as specified by <i>ctrls_mask</i> and ctrls, prints the message <i>msg,</i> and backfills <i>ret_flags</i> and <i>ret_ctrls</i> with the resulting debug output and debug controls flags.</p>
<p>When bits are set in the debug output masks, <i>mask</i> and <i>flags,</i> Xkb prints debug information corresponding to each bit at appropriate points during its processing. The device to which the output is written is implementation-dependent, but is normally the same device to which X server error messages are directed; thus the bits that can be set in <i>mask</i> and <i>flags</i> is implementation-specific. To turn on a debug output selection, set the bit for the output in the <i>mask</i> parameter and set the corresponding bit in the <i>flags</i> parameter. To turn off event selection for an event, set the bit for the output in the <i>mask</i> parameter and do not set the corresponding bit in the <i>flags</i> parameter.</p>
<p>When bits are set in the debug controls masks, <i>ctrls_mask</i> and <i>ctrls,</i> Xkb modifies its behavior according to each controls bit. <i>ctrls_mask</i> and ctrls are related in the same way that <i>mask</i> and <i>flags</i> are. The valid controls bits are defined in Table 1.</p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;">Table 1 Debug Control Masks</td> </tr> <tr style="border-bottom-style: solid;"> <td>Debug Control Mask</td> <td>Value</td> <td>Meaning</td> </tr> <tr> <td>XkbDF_DisableLocks</td> <td>(1 &lt;&lt; 0)</td> <td>Disable actions that lock modifiers</td> </tr>
</table>
<p><i>XkbSetDebuggingFlags</i> returns True if successful and False otherwise. The only protocol error it may generate is BadAlloc, if for some reason it is unable to allocate storage.</p>
<p><i>XkbSetDebuggingFlags</i> is intended for developer use and may be disabled in production X servers. If it is disabled, <i>XkbSetDebuggingFlags</i> has no effect and does not generate any protocol errors.</p>
<p>The message in <i>msg</i> is written immediately. The device to which it is written is implementation dependent but is normally the same device where X server error messages are directed.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The <i>XkbSetDebuggingFlags</i> function returns True when successful.</dd> 
<dt>False</dt> 
<dd>The <i>XkbSetDebuggingFlags</i> function returns False when not successful.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd>
</dl>
