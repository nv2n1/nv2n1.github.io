---
title: "org.bluez.Battery(5)"
name: "org-bluez-battery"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-battery/"
description: "org.bluez.Battery – BlueZ D-Bus Battery API documentation"
---

<p>org.bluez.Battery - BlueZ D-Bus Battery API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Battery1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}</dd>
</dl><h3>Properties</h3> <h3>byte Percentage [readonly]</h3>
<p>The percentage of battery left as an unsigned 8-bit integer.</p> <h3>string Source [readonly, optional]</h3>
<p>Describes where the battery information comes from.</p>
<p>This property is informational only and may be useful for debugging purposes.</p>
<p>Providers from <b>org.bluez.BatteryProvider(5)</b> may make use of this property to indicate where the battery report comes from (e.g. &quot;HFP 1.7&quot;, &quot;HID&quot;, or the profile UUID).</p>
