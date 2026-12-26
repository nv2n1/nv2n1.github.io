---
title: "xkbgetdetectableautorepeat(3)"
name: "xkbgetdetectableautorepeat"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetdetectableautorepeat/"
description: "XkbGetDetectableAutoRepeat – Determines whether or not the server supports DetectableAutoRepeat"
---

<p>XkbGetDetectableAutoRepeat – Determines whether or not the server supports DetectableAutoRepeat</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbGetDetectableAutoRepeat (Display
    *display, Bool *supported_rtrn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to X server</dd> 
<dt><i>supported_rtrn</i></dt> 
<dd>backfilled True if DetectableAutoRepeat supported</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Auto-repeat is the generation of multiple key events by a keyboard when the user presses a key and holds it down. Keyboard hardware and device-dependent X server software often implement auto-repeat by generating multiple KeyPress events with no intervening KeyRelease event. The standard behavior of the X server is to generate a KeyRelease event for every KeyPress event. If the keyboard hardware and device-dependent software of the X server implement auto-repeat by generating multiple KeyPress events, the device-independent part of the X server by default synthetically generates a KeyRelease event after each KeyPress event. This provides predictable behavior for X clients, but does not allow those clients to detect the fact that a key is auto-repeating.</p>
<p>Xkb allows clients to request <i>detectable auto-repeat.</i> If a client requests and the server supports DetectableAutoRepeat, Xkb generates KeyRelease events only when the key is physically released. If DetectableAutoRepeat is not supported or has not been requested, the server synthesizes a KeyRelease event for each repeating KeyPress event it generates.</p>
<p>DetectableAutoRepeat, unlike other controls, is not contained in the XkbControlsRec structure, nor can it be enabled or disabled via the EnabledControls control. Instead, query and set DetectableAutoRepeat using <i>XkbGetDetectableAutoRepeat</i> and <i>XkbSetDetectableAutoRepeat.</i></p>
<p>DetectableAutoRepeat is a condition that applies to all keyboard devices for a client's connection to a given X server; it cannot be selectively set for some devices and not for others. For this reason, none of the Xkb library functions involving DetectableAutoRepeat involve a device specifier.</p>
<p><i>XkbGetDetectableAutoRepeat</i> queries the server for the current state of DetectableAutoRepeat and waits for a reply. If <i>supported_rtrn</i> is not NULL, it backfills <i>supported_rtrn</i> with True if the server supports DetectableAutoRepeat, and False otherwise. <i>XkbGetDetectableAutoRepeat</i> returns the current state of DetectableAutoRepeat for the requesting client: True if DetectableAutoRepeat is set, and False otherwise.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The <i>XkbGetDetectableAutoRepeat</i> function returns True if the server supports DetectableAutoRepeat.</dd> 
<dt>False</dt> 
<dd>The <i>XkbGetDetectableAutoRepeat</i> function returns False if the server does not support DetectableAutoRepeat.</dd>
</dl>
