---
title: "org.bluez.Thermometer(5)"
name: "org-bluez-thermometer"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-thermometer/"
description: "org.bluez.Thermometer – BlueZ D-Bus Health Thermometer API documentation"
---

<p>org.bluez.Thermometer - BlueZ D-Bus Health Thermometer API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Thermometer1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_XX_XX_XX_XX_XX_XX</dd>
</dl><h3>Properties</h3> <h3>boolean Intermediate [readonly]</h3>
<p>True if the thermometer supports intermediate measurement notifications.</p> <h3>uint16 Interval (optional) [readwrite]</h3>
<p>The Measurement Interval defines the time (in seconds) between measurements. This interval is not related to the intermediate measurements and must be defined into a valid range. Setting it to zero means that no periodic measurements will be taken.</p> <h3>uint16 Maximum (optional) [readonly]</h3>
<p>Defines the maximum value allowed for the interval between periodic measurements.</p> <h3>uint16 Minimum (optional) [readonly]</h3>
<p>Defines the minimum value allowed for the interval between periodic measurements.</p> <h2>Author</h2>
<p>Santiago Carot-Nemesio &lt;sancane@gmail.com&gt;</p>
