---
title: "tk_initconsolechannels(3)"
name: "tk_initconsolechannels"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_initconsolechannels/"
description: "Tk_InitConsoleChannels – Install the console channels as standard channels"
---

<p>Tk_InitConsoleChannels – Install the console channels as standard channels</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_InitConsoleChannels(interp)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in which the console channels are created.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_InitConsoleChannels</b> is invoked to create a set of console channels and install them as the standard channels. All I/O on these channels will be discarded until <b>Tk_CreateConsoleWindow</b> is called to attach the console to a text widget.</p>
<p>This function is for use by shell applications based on Tk, like <b>wish</b>, on platforms which have no standard channels in graphical mode, like Win32.</p>
<p>The <i>interp</i> argument is the interpreter in which to create and install the console channels.</p>
<p><b>NOTE:</b> If this function is used it has to be called before the first call to <b>Tcl_RegisterChannel</b>, directly, or indirectly through other channel functions. Because otherwise the standard channels will be already initialized to the system defaults, which will be nonsensical for the case <b>Tk_InitConsoleChannels</b> is for.</p> <h2>SEE ALSO</h2>
<p>console(3tk)</p> <h2>KEYWORDS</h2>
<p>standard channels, console</p>
