---
title: "org.bluez.obex.Client(5)"
name: "org-bluez-obex-client"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-client/"
description: "org.bluez.obex.Client – BlueZ D-Bus OBEX Client API documentation"
---

<p>org.bluez.obex.Client - BlueZ D-Bus OBEX Client API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.Client1</dd> 
<dt><b>Object path</b></dt> 
<dd>/org/bluez/obex</dd>
</dl><h3>Methods</h3> <h3>object CreateSession(string destination, dict args)</h3>
<p>Connects to the destination address and then proceed to create an OBEX session object which implements <b>org.bluez.obex.Session(5)</b> interface.</p>
<p>The last parameter is a dictionary to hold optional or type-specific parameters.</p>
<p>Possible args values:</p> <dl> 
<dt><b>string Target</b></dt> 
<dd>Type of session to be created. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;ftp&quot;</b></dt> 
 
<dt><b>&quot;map&quot;</b></dt> 
 
<dt><b>&quot;opp&quot;</b></dt> 
 
<dt><b>&quot;pbap&quot;</b></dt> 
 
<dt><b>&quot;sync&quot;</b></dt> 
 
<dt><b>&quot;bip-avrcp&quot;</b></dt> 

</dl>
<dl> 
<dt><b>string Source</b></dt> 
<dd>Local address to be used.</dd> 
<dt><b>byte Channel</b></dt> 
<dd>Channel to be used.</dd> 
<dt><b>uint16 PSM</b></dt> 
<dd>L2CAP PSM to be used.</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>void RemoveSession(object session)</h3>
<p>Disconnects and removes session previously created by <b>CreateSession()</b> aborting any pending transfers.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.NotAuthorized</b></dt> 

</dl>
