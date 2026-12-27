---
title: "org.bluez.Bearer.BREDR(5)"
name: "org-bluez-bearer-bredr"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-bearer-bredr/"
description: "org.bluez.Bearer.BREDR – BlueZ D-Bus Bearer BREDR API documentation"
---

<p>org.bluez.Bearer.BREDR - BlueZ D-Bus Bearer BREDR API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Bearer.BREDR1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}</dd>
</dl><h3>Methods</h3> <h3>void Connect() [experimental]</h3>
<p>Connects all BREDR profiles the remote device supports that can be connected to and have been flagged as auto-connectable. If only subset of profiles is already connected it will try to connect currently disconnected ones.</p>
<p>If at least one profile was connected successfully this method will indicate success.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.NotReady</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyConnected</b></dt> 

</dl><h3>void Disconnect() [experimental]</h3>
<p>Disconnects all connected profiles and then terminates low-level ACL connection.</p>
<p>ACL connection will be terminated even if some profiles were not disconnected properly e.g. due to misbehaving device.</p>
<p>This method can be also used to cancel a preceding Connect call before a reply to it has been received.</p>
<p>For non-trusted devices connected calling this method will disable incoming connections until Connect method is called again.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.NotConnected</b></dt> 

</dl><h3>Signals</h3> <h3>void Disconnected(string reason, string message) [experimental]</h3>
<p>This signal is launched when a device is disconnected, with the reason of the disconnection.</p>
<p>This could be used by client application, depending on internal policy, to try to reconnect to the device in case of timeout or unknown disconnection, or to try to connect to another device.</p>
<p>Possible reasons:</p> <dl> 
<dt><b>org.bluez.Reason.Unknown</b></dt> 
 
<dt><b>org.bluez.Reason.Timeout</b></dt> 
<dd>Connection timeout. <p>The link supervision timeout has expired for a connection or the synchronization timeout has expired for a broadcast.</p> </dd> 
<dt><b>org.bluez.Reason.Local</b></dt> 
<dd>Connection terminated by local host. <p>The local device terminated the connection, terminated synchronization with a broadcaster, or terminated broadcasting packets.</p> </dd> 
<dt><b>org.bluez.Reason.Remote</b></dt> 
<dd>Connection terminated by remote host. <p>This disconnection can be due to:</p> </dd>
</dl> <ul> <li>the user on the remote device either terminated the connection or stopped broadcasting packets,</li> <li>the remote device terminated the connection because of low resources,</li> <li>the remote device terminated the connection because the device is about to power off.</li>
</ul>
<dl> 
<dt><b>org.bluez.Reason.Authentication</b></dt> 
<dd>Connection terminated due to an authentication failure.</dd> 
<dt><b>org.bluez.Reason.Suspend</b></dt> 
<dd>Connection terminated by local host for suspend.</dd>
</dl><h3>Properties</h3> <h3>object Adapter [readonly, experimental]</h3>
<p>The object path of the adapter the set belongs to.</p> <h3>boolean Paired [readonly, experimental]</h3>
<p>Indicates if the remote device is paired to BREDR bearer.</p>
<p>Paired means the pairing process where devices exchange the information to establish an encrypted connection has been completed.</p> <h3>boolean Bonded [readonly, experimental]</h3>
<p>Indicates if the remote device is bonded to BREDR bearer.</p>
<p>Bonded means the information exchanged on pairing process has been stored and will be persisted.</p> <h3>boolean Connected [readonly, experimental]</h3>
<p>Indicates if the remote device is currently connected to BREDR bearer.</p>
<p>A PropertiesChanged signal indicate changes to this status.</p>
