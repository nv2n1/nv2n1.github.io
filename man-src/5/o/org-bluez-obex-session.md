---
title: "org.bluez.obex.Session(5)"
name: "org-bluez-obex-session"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-session/"
description: "org.bluez.obex.Session – BlueZ D-Bus OBEX Client API documentation"
---

<p>org.bluez.obex.Session - BlueZ D-Bus OBEX Client API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.Session1</dd> 
<dt><b>Object path</b></dt> 
<dd>/org/bluez/obex/server/session{#} or /org/bluez/obex/client/session{#}</dd>
</dl><h3>Methods</h3> <h3>string GetCapabilities()</h3>
<p>Get remote device capabilities.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>Properties</h3> <h3>string Source [readonly]</h3>
<p>Bluetooth adapter address</p> <h3>string Destination [readonly]</h3>
<p>Bluetooth device address</p> <h3>byte Channel [readonly]</h3>
<p>Bluetooth channel</p> <h3>uint16 PSM [readonly]</h3>
<p>Bluetooth L2CAP PSM</p> <h3>string Target [readonly]</h3>
<p>Target UUID</p> <h3>string Root [readonly]</h3>
<p>Root path</p>
