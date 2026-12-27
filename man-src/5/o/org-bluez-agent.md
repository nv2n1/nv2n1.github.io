---
title: "org.bluez.Agent(5)"
name: "org-bluez-agent"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-agent/"
description: "org.bluez.Agent – BlueZ D-Bus Agent API documentation"
---

<p>org.bluez.Agent - BlueZ D-Bus Agent API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>unique name</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Agent1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable</dd>
</dl><h3>Methods</h3> <h3>void Release()</h3>
<p>This method gets called when <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> unregisters the agent.</p>
<p>An agent can use it to do cleanup tasks. There is no need to unregister the agent, because when this method gets called it has already been unregistered.</p> <h3>string RequestPinCode(object device)</h3>
<p>This method gets called when <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> needs to get the passkey for an authentication.</p>
<p>The return value should be a string of 1-16 characters length. The string can be alphanumeric.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Rejected</b></dt> 
 
<dt><b>org.bluez.Error.Canceled</b></dt> 

</dl><h3>void DisplayPinCode(object device, string pincode)</h3>
<p>This method gets called when <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> needs to display a pincode for an authentication.</p>
<p>An empty reply should be returned. When the pincode needs no longer to be displayed, the Cancel method of the agent will be called.</p>
<p>This is used during the pairing process of keyboards that don't support Bluetooth 2.1 Secure Simple Pairing, in contrast to DisplayPasskey which is used for those that do.</p>
<p>This method will only ever be called once since older keyboards do not support typing notification.</p>
<p>Note that the PIN will always be a 6-digit number, zero-padded to 6 digits. This is for harmony with the later specification.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Rejected</b></dt> 
 
<dt><b>org.bluez.Error.Canceled</b></dt> 

</dl><h3>uint32 RequestPasskey(object device)</h3>
<p>This method gets called when <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> needs to get the passkey for an authentication.</p>
<p>The return value should be a numeric value between 0-999999.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Rejected</b></dt> 
 
<dt><b>org.bluez.Error.Canceled</b></dt> 

</dl><h3>void DisplayPasskey(object device, uint32 passkey, uint16 entered)</h3>
<p>This method gets called when <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> needs to display a passkey for an authentication.</p>
<p>The entered parameter indicates the number of already typed keys on the remote side.</p>
<p>An empty reply should be returned. When the passkey needs no longer to be displayed, the Cancel method of the agent will be called.</p>
<p>During the pairing process this method might be called multiple times to update the entered value.</p>
<p>Note that the passkey will always be a 6-digit number, so the display should be zero-padded at the start if the value contains less than 6 digits.</p> <h3>void RequestConfirmation(object device, uint32 passkey)</h3>
<p>This method gets called when <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> needs to confirm a passkey for an authentication.</p>
<p>To confirm the value it should return an empty reply or an error in case the passkey is invalid.</p>
<p>Note that the passkey will always be a 6-digit number, so the display should be zero-padded at the start if the value contains less than 6 digits.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Rejected</b></dt> 
 
<dt><b>org.bluez.Error.Canceled</b></dt> 

</dl><h3>void RequestAuthorization(object device)</h3>
<p>This method gets called to request the user to authorize an incoming pairing attempt which would in other circumstances trigger the just-works model, or when the user plugged in a device that implements cable pairing. In the latter case, the device would not be connected to the adapter via Bluetooth yet.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Rejected</b></dt> 
 
<dt><b>org.bluez.Error.Canceled</b></dt> 

</dl><h3>void AuthorizeService(object device, string uuid)</h3>
<p>This method gets called when <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> needs to authorize a connection/service request.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Rejected</b></dt> 
 
<dt><b>org.bluez.Error.Canceled</b></dt> 

</dl><h3>void Cancel()</h3>
<p>This method gets called to indicate that the agent request failed before a reply was returned.</p>
