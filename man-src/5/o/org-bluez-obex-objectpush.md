---
title: "org.bluez.obex.ObjectPush(5)"
name: "org-bluez-obex-objectpush"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-objectpush/"
description: "org.bluez.obex.ObjectPush – BlueZ D-Bus OBEX ObjectPush API documentation"
---

<p>org.bluez.obex.ObjectPush - BlueZ D-Bus OBEX ObjectPush API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.ObjectPush1</dd> 
<dt><b>Object path</b></dt> 
<dd>[Session object path]</dd>
</dl><h3>Methods</h3> <h3>object, dict SendFile(string sourcefile)</h3>
<p>Sends local file to the remote device.</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>object, dict PullBusinessCard(string targetfile)</h3>
<p>Request the business card from a remote device and store it in the local file.</p>
<p>If an empty target file is given, a name will be automatically generated for the temporary file.</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>object, dict ExchangeBusinessCards(string clientfile, string targetfile)</h3>
<p>Push the client's business card to the remote device and then retrieve the remote business card and store it in a local file.</p>
<p>If an empty target file is given, a name will be automatically generated for the temporary file.</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl>
