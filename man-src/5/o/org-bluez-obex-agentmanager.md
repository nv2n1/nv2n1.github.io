---
title: "org.bluez.obex.AgentManager(5)"
name: "org-bluez-obex-agentmanager"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-agentmanager/"
description: "org.bluez.obex.AgentManager – BlueZ D-Bus OBEX AgentManager API documentation"
---

<p>org.bluez.obex.AgentManager - BlueZ D-Bus OBEX AgentManager API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.AgentManager1</dd> 
<dt><b>Object path</b></dt> 
<dd>/org/bluez/obex</dd>
</dl><h3>Methods</h3> <h3>void RegisterAgent(object agent)</h3>
<p>Registers an agent, which must implement <b>org.bluez.obex.Agent(5)</b>, to request authorization of the user to accept/reject objects.</p>
<p>Object push service needs to authorize each received object.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.AlreadyExists</b></dt> 

</dl><h3>void UnregisterAgent(object agent)</h3>
<p>Unregisters the agent that has been previously registered using <b>RegisterAgent()</b>.</p>
<p>The object path parameter must match the same value that has been used on registration.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.DoesNotExist</b></dt> 

</dl>
