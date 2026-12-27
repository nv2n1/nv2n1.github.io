---
title: "org.bluez.MediaControl(5)"
name: "org-bluez-mediacontrol"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-mediacontrol/"
description: "org.bluez.MediaControl – BlueZ D-Bus MediaControl API documentation"
---

<p>org.bluez.MediaControl - BlueZ D-Bus MediaControl API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.MediaControl1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}</dd>
</dl><h3>Methods</h3> <h3>void Play() [Deprecated]</h3>
<p>Resume playback.</p> <h3>void Pause() [Deprecated]</h3>
<p>Pause playback.</p> <h3>void Stop() [Deprecated]</h3>
<p>Stop playback.</p> <h3>void Next() [Deprecated]</h3>
<p>Next item.</p> <h3>void Previous() [Deprecated]</h3>
<p>Previous item.</p> <h3>void VolumeUp() [Deprecated]</h3>
<p>Adjust remote volume one step up</p> <h3>void VolumeDown() [Deprecated]</h3>
<p>Adjust remote volume one step down</p> <h3>void FastForward() [Deprecated]</h3>
<p>Fast forward playback, this action is only stopped when another method in this interface is called.</p> <h3>void Rewind() [Deprecated]</h3>
<p>Rewind playback, this action is only stopped when another method in this interface is called.</p> <h3>Properties</h3> <h3>boolean Connected [readonly]</h3> <h3>object Player [readonly, optional]</h3>
<p>Addressed Player object path.</p>
