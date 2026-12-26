---
title: "xkbgetstate(3)"
name: "xkbgetstate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetstate/"
description: "XkbGetState – Obtains the keyboard state"
---

<p>XkbGetState – Obtains the keyboard state</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetState (Display
    *display, unsigned int device_spec,
    XkbStatePtr state_return);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to the X server</dd> 
<dt><i>device_spec</i></dt> 
<dd>device ID, or XkbUseCoreKbd</dd> 
<dt><i>state_return</i></dt> 
<dd>backfilled with Xkb state</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>XkbGetState</i> function queries the server for the current keyboard state, waits for a reply, and then backfills <i>state_return</i> with the results.</p>
<p>All group values are expressed as group indices in the range [0..3]. Modifiers and the compatibility modifier state values are expressed as the bitwise union of the core X11 modifier masks. The pointer button state is reported as in the core X11 protocol.</p>
