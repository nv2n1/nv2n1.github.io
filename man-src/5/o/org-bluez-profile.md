---
title: "org.bluez.Profile(5)"
name: "org-bluez-profile"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-profile/"
description: "org.bluez.Profile – BlueZ D-Bus Profile API documentation"
---

<p>org.bluez.Profile - BlueZ D-Bus Profile API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>unique name</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Profile1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable</dd>
</dl><h3>Methods</h3> <h3>void Release() [noreply]</h3>
<p>This method gets called when <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> unregisters the profile.</p>
<p>A profile can use it to do cleanup tasks. There is no need to unregister the profile, because when this method gets called it has already been unregistered.</p> <h3>void NewConnection(object device, fd, dict fd_properties)</h3>
<p>This method gets called when a new service level connection has been made and authorized.</p>
<p>Possible fd_properties values:</p> <dl> 
<dt><b>uint16 Version [optional]</b></dt> 
<dd>Profile version.</dd> 
<dt><b>uint16 Features [optional]</b></dt> 
<dd>Profile features.</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Rejected</b></dt> 
 
<dt><b>org.bluez.Error.Canceled</b></dt> 

</dl>
