---
title: "org.bluez.obex.Synchronization(5)"
name: "org-bluez-obex-synchronization"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-synchronization/"
description: "org.bluez.obex.Synchronization – BlueZ D-Bus OBEX Synchronization API documentation"
---

<p>org.bluez.obex.Synchronization - BlueZ D-Bus OBEX Synchronization API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.Synchronization1</dd> 
<dt><b>Object path</b></dt> 
<dd>[Session object path]</dd>
</dl><h3>Methods</h3> <h3>void SetLocation(string location)</h3>
<p>Sets the phonebook object store location for other operations. Should be called before all the other operations.</p>
<p>Possible location:</p> <dl> 
<dt><b>&quot;int&quot; ( &quot;internal&quot; which is default )</b></dt> 
<dd>Store in the interval memory.</dd> 
<dt><b>&quot;sim{#}&quot;</b></dt> 
<dd>Store in sim card number #.</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 

</dl><h3>object, dict GetPhonebook(string targetfile)</h3>
<p>Retrieves an entire Phonebook Object store from remote device, and stores it in a local file.</p>
<p>If an empty target file is given, a name will be automatically calculated for the temporary file.</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>object, dict PutPhonebook(string sourcefile)</h3>
<p>Sends an entire Phonebook Object store to remote device.</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl>
