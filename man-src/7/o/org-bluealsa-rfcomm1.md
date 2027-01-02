---
title: "org.bluealsa.RFCOMM1(7)"
name: "org-bluealsa-rfcomm1"
section: "7"
letter: "o"
url: "/docs/linux/man/7-org-bluealsa-rfcomm1/"
description: "org.bluealsa.RFCOMM1 – Bluetooth Audio RFCOMM D-Bus API"
---

<p>org.bluealsa.RFCOMM1 - Bluetooth Audio RFCOMM D-Bus API</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>Service</b></dt> 
<dd>org.bluealsa[.unique ID]</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluealsa.RFCOMM1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_XX_XX_XX_XX_XX_XX/rfcomm</dd>
</dl><h2>DESCRIPTION</h2>
<p>This page describes the D-Bus RFCOMM interface of the <b>bluealsa(8)</b> service. The RFCOMM interface gives access to the RFCOMM terminal objects created by this service.</p> <h3>Methods</h3> <dl> 
<dt><b>fd Open()</b></dt> 
<dd>Open RFCOMM socket for dispatching AT commands not handled internally by BlueALSA. This method returns a SEQPACKET socket. <p>Possible Errors:</p> </dd>
</dl> 
<pre>dbus.Error.NotSupported
dbus.Error.Failed
</pre>
<h3>Properties</h3> <dl> 
<dt><b>string Transport [readonly]</b></dt> 
<dd>HFP/HSP transport type. <p>Possible values: &quot;HFP-AG&quot;, &quot;HFP-HF&quot;, &quot;HSP-AG&quot; or &quot;HSP-HS&quot;</p> </dd> 
<dt><b>array{string} Features [readonly]</b></dt> 
<dd>List of features supported by the remote device.</dd> 
<dt><b>byte Battery [readonly]</b></dt> 
<dd>Remote device battery level. <p>Possible values: 0-100 or -1</p> </dd>
</dl><h2>COPYRIGHT</h2>
<p>Copyright (c) 2016-2023 Arkadiusz Bokowy.</p>
<p>The bluez-alsa project is licensed under the terms of the MIT license.</p> <h2>SEE ALSO</h2>
<p><b>bluealsa-rfcomm(1)</b>, <b>bluealsa(8)</b></p> <dl> 
<dt><b>Project web site</b></dt> 
<dd>&lt;https://github.com/arkq/bluez-alsa&gt;</dd>
</dl>
