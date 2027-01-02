---
title: "org.bluealsa.Manager1(7)"
name: "org-bluealsa-manager1"
section: "7"
letter: "o"
url: "/docs/linux/man/7-org-bluealsa-manager1/"
description: "org.bluealsa.Manager1 – Bluetooth Audio Manager D-Bus API"
---

<p>org.bluealsa.Manager1 - Bluetooth Audio Manager D-Bus API</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>Service</b></dt> 
<dd>org.bluealsa[.unique ID]</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluealsa.Manager1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/</dd>
</dl><h2>DESCRIPTION</h2>
<p>This page describes the D-Bus Manager interface of the <b>bluealsa(8)</b> service. The Manager interface exposes some of the run-time properties of the service daemon.</p> <h3>Properties</h3> <dl> 
<dt><b>string Version [readonly]</b></dt> 
<dd>Version of BlueALSA service.</dd> 
<dt><b>array{string} Adapters [readonly]</b></dt> 
<dd>Used HCI adapters. The device names (&quot;hci0&quot;, etc.) of Bluetooth adapters that the BlueALSA service is using.</dd> 
<dt><b>array{string} Profiles [readonly]</b></dt> 
<dd>Used (enabled) Bluetooth profiles.</dd> 
<dt><b>array{string} Codecs [readonly]</b></dt> 
<dd>Used (enabled) Bluetooth audio codecs. The Bluetooth audio codec names are in the format: &quot;&lt;profile-name&gt;:&lt;codec-name&gt;&quot;</dd>
</dl><h2>COPYRIGHT</h2>
<p>Copyright (c) 2016-2023 Arkadiusz Bokowy.</p>
<p>The bluez-alsa project is licensed under the terms of the MIT license.</p> <h2>SEE ALSO</h2>
<p><b>bluealsa-cli(1)</b>, <b>bluealsa(8)</b></p> <dl> 
<dt><b>Project web site</b></dt> 
<dd>&lt;https://github.com/arkq/bluez-alsa&gt;</dd>
</dl>
