---
title: "org.bluez.BatteryProviderManager(5)"
name: "org-bluez-batteryprovidermanager"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-batteryprovidermanager/"
description: "org.bluez.BatteryProviderManager – BlueZ D-Bus BatteryProviderManager API documentation"
---

<p>org.bluez.BatteryProviderManager - BlueZ D-Bus BatteryProviderManager API documentation</p> <h2>Description</h2>
<p>A battery provider starts by registering itself as a battery provider with the <b>RegisterBatteryProvider()</b> method passing an object path as the provider ID. Then, it can start exposing <b>org.bluez.BatteryProvider(5)</b> objects having the path starting with the given provider ID. It can also remove objects at any time. The objects and their properties exposed by battery providers will be reflected on <b>org.bluez.Battery(5)</b> interface.</p>
<p><b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> will stop monitoring these exposed and removed objects after UnregisterBatteryProvider is called for that provider ID.</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.BatteryProviderManager1</dd> 
<dt><b>Object path</b></dt> 
<dd>/org/bluez/{hci0,hci1,...}</dd>
</dl><h3>Methods</h3> <h3>void RegisterBatteryProvider(object provider)</h3>
<p>Registers a battery provider. A registered battery provider can then expose objects with <b>org.bluez.BatteryProvider(5)</b> interface.</p> <h3>void UnregisterBatteryProvider(object provider)</h3>
<p>Unregisters a battery provider previously registered with <b>RegisterBatteryProvider()</b>. After unregistration, the <b>org.bluez.BatteryProvider(5)</b> objects provided by this client are ignored by <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b>.</p>
