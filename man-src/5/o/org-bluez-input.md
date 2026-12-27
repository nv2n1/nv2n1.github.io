---
title: "org.bluez.Input(5)"
name: "org-bluez-input"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-input/"
description: "org.bluez.Input – BlueZ D-Bus Input API documentation"
---

<p>org.bluez.Input - BlueZ D-Bus Input API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Input1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}</dd>
</dl><h3>Properties</h3> <h3>string ReconnectMode [readonly]</h3>
<p>Indicates the Connectability mode of the HID device as defined by the HID Profile specification, Section 5.4.2.</p>
<p>This mode is based in the two properties HIDReconnectInitiate (see Section 5.3.4.6) and HIDNormallyConnectable (see Section 5.3.4.14) which define the following four possible values:</p> <dl> 
<dt><b>&quot;none&quot;</b></dt> 
<dd>Device and host are not required to automatically restore the connection.</dd> 
<dt><b>&quot;host&quot;</b></dt> 
<dd>Bluetooth HID host restores connection.</dd> 
<dt><b>&quot;device&quot;</b></dt> 
<dd>Bluetooth HID device restores connection.</dd> 
<dt><b>&quot;any&quot;</b></dt> 
<dd>Bluetooth HID device shall attempt to restore the lost connection, but Bluetooth HID Host may also restore the connection.</dd>
</dl>
