---
title: "org.bluez.AdminPolicyStatus(5)"
name: "org-bluez-adminpolicystatus"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-adminpolicystatus/"
description: "org.bluez.AdminPolicyStatus – BlueZ D-Bus AdminPolicyStatus API documentation"
---

<p>org.bluez.AdminPolicyStatus - BlueZ D-Bus AdminPolicyStatus API documentation</p> <h2>Description</h2>
<p>Interface AdminPolicyStatus1 provides readonly properties to indicate the current values of admin policy affecting the Adapter and Device objects.</p> <h2>Interface</h2> <h3>Adapter</h3> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.AdminPolicyStatus1 [experimental]</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-admin(1)</b></dd>
</dl><h3>Device</h3> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.AdminPolicyStatus1 [experimental]</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}</dd>
</dl><h3>Properties</h3> <h3>array{string} ServiceAllowList [readonly, adapter-only]</h3>
<p>Current value of service allow list.</p> <h3>bool IsAffectedByPolicy [readonly, device-only]</h3>
<p>Indicate if there is any auto-connect profile in this device is not allowed by admin policy.</p>
