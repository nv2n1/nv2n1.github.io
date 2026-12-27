---
title: "org.bluez.AdminPolicySet(5)"
name: "org-bluez-adminpolicyset"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-adminpolicyset/"
description: "org.bluez.AdminPolicySet – BlueZ D-Bus AdminPolicySet API documentation"
---

<p>org.bluez.AdminPolicySet - BlueZ D-Bus AdminPolicySet API documentation</p> <h2>Description</h2>
<p>This API provides methods to control the behavior of <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> as an administrator.</p>
<p>Interface AdminPolicySet1 provides methods to set policies. Once the policy is set successfully, it will affect all clients and stay persistently even after restarting <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b>. The only way to clear it is to overwrite the policy with the same method.</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.AdminPolicySet1 [experimental]</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-admin(1)</b></dd>
</dl><h3>Methods</h3> <h3>void SetServiceAllowList(array{string} UUIDs)</h3>
<p>Sets the service allowlist by specifying service UUIDs.</p>
<p>When called, <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> will block incoming and outgoing connections to the service not in UUIDs for all of the clients.</p>
<p>Any subsequent calls to this method will supersede any previously set allowlist values. Calling this method with an empty array will allow any service UUIDs to be used.</p>
<p>The default value is an empty array.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; admin.allow [clear/uuid1 uuid2 ...]</dd>
</dl>
