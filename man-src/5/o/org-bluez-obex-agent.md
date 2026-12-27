---
title: "org.bluez.obex.Agent(5)"
name: "org-bluez-obex-agent"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-agent/"
description: "org.bluez.obex.Agent – BlueZ D-Bus OBEX Agent API documentation"
---

<p>org.bluez.obex.Agent - BlueZ D-Bus OBEX Agent API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>unique name</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.Agent1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable</dd>
</dl><h3>Methods</h3> <h3>void Release()</h3>
<p>This method gets called when <b>obexd(8)</b> daemon unregisters the agent.</p>
<p>An agent can use it to do cleanup tasks. There is no need to unregister the agent, because when this method gets called it has already been unregistered.</p> <h3>string AuthorizePush(object transfer)</h3>
<p>This method gets called when the <b>obexd(8)</b> needs to accept/reject a Bluetooth object push request.</p>
<p>Returns the full path (including the filename) or the folder name suffixed with '/' where the object shall be stored.</p>
<p>The transfer object, see <b>org.bluez.obex.Transfer(5)</b> will contain a Filename property that contains the default location and name that can be returned.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.Rejected</b></dt> 
 
<dt><b>org.bluez.obex.Error.Canceled</b></dt> 

</dl><h3>void Cancel()</h3>
<p>This method gets called to indicate that the agent request failed before a reply was returned. It cancels the previous request.</p>
