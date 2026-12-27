---
title: "org.bluez.BatteryProvider(5)"
name: "org-bluez-batteryprovider"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-batteryprovider/"
description: "org.bluez.BatteryProvider – BlueZ D-Bus BatteryProvider API documentation"
---

<p>org.bluez.BatteryProvider - BlueZ D-Bus BatteryProvider API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>&lt;client D-Bus address&gt;</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.BatteryProvider1</dd> 
<dt><b>Object path</b></dt> 
<dd>{provider_root}/{unique battery object path}</dd>
</dl><h3>Properties</h3>
<p>Objects provided on this interface contain the same properties as <b>org.bluez.Battery(5)</b> interface. Additionally, this interface needs to have the Device property indicating the object path of the device this battery provides.</p> <h3>object Device [readonly]</h3>
<p>The object path of the device that has this battery.</p>
