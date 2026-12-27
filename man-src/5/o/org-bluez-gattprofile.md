---
title: "org.bluez.GattProfile(5)"
name: "org-bluez-gattprofile"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-gattprofile/"
description: "org.bluez.GattProfile – BlueZ D-Bus GattProfile API documentation"
---

<p>org.bluez.GattProfile - BlueZ D-Bus GattProfile API documentation</p> <h2>Description</h2>
<p>Local profile (GATT client) instance. By registering this type of object an application effectively indicates support for a specific GATT profile and requests automatic connections to be established to devices supporting it.</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>&lt;application dependent&gt;</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.GattProfile1</dd> 
<dt><b>Object path</b></dt> 
<dd>&lt;application dependent&gt;</dd>
</dl><h3>Methods</h3> <h3>void Release()</h3>
<p>This method gets called when <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> unregisters the profile. The profile can use it to do cleanup tasks.</p>
<p>There is no need to unregister the profile, because when this method gets called it has already been unregistered.</p> <h3>Properties</h3> <h3>array{string} UUIDs [read-only]</h3>
<p>128-bit GATT service UUIDs to auto connect.</p>
