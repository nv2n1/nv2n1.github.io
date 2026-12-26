---
title: "xkbgetautoresetcontrols(3)"
name: "xkbgetautoresetcontrols"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetautoresetcontrols/"
description: "XkbGetAutoResetControls – Gets the current values of the auto-reset controls"
---

<p>XkbGetAutoResetControls – Gets the current values of the auto-reset controls</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbGetAutoResetControls (Display
    *dpy, unsigned int *auto_ctrls,
    unsigned int *auto_values);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>auto_ctrls</i></dt> 
<dd>specifies which bits in auto_values are relevant</dd> 
<dt><i>auto_values</i></dt> 
<dd>1 bit =&gt; corresponding control has auto-reset on</dd>
</dl> <h2>DESCRIPTION</h2>
<p>You can configure the boolean controls to automatically be enabled or disabled when a program exits. This capability is controlled via two masks maintained in the X server on a per-client basis. There is no client-side Xkb data structure corresponding to these masks. Whenever the client exits for any reason, any boolean controls specified in the <i>auto-reset mask</i> are set to the corresponding value from the <i>auto-reset values</i> mask. This makes it possible for clients to &quot;clean up after themselves&quot; automatically, even if abnormally terminated. The bits used in the masks correspond to the EnabledControls control bits.</p>
<p>For example, a client that replaces the keyboard bell with some other audible cue might want to turn off the AudibleBell control to prevent the server from also generating a sound and avoid cacophony. If the client were to exit without resetting the AudibleBell control, the user would be left without any feedback at all. Setting AudibleBell in both the auto-reset mask and auto-reset values guarantees that the audible bell will be turned back on when the client exits.</p>
<p><i>XkbGetAutoResetControls</i> backfills <i>auto_ctrls</i> and <i>auto_values</i> with the AutoReset control attributes for this particular client. It returns True if successful, and False otherwise.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The <i>XkbGetAutoResetControls</i> function returns True when it successfully backfills <i>auto_ctrls</i> and <i>auto_values</i> with the AutoReset control attributes for this particular client.</dd> 
<dt>False</dt> 
<dd>The <i>XkbGetAutoResetControls</i> function returns False when it does not successfully backfill <i>auto_ctrls</i> and <i>auto_values</i> with the AutoReset control attributes for this particular client.</dd>
</dl>
