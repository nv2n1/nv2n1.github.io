---
title: "org.bluez.AgentManager(5)"
name: "org-bluez-agentmanager"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-agentmanager/"
description: "org.bluez.AgentManager – BlueZ D-Bus AgentManager API documentation"
---

<p>org.bluez.AgentManager - BlueZ D-Bus AgentManager API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.AgentManager1</dd> 
<dt><b>Object path</b></dt> 
<dd>/org/bluez</dd> 
<dt><b>Used by</b></dt> 
<dd><b><a href="/docs/linux/man/1-bluetoothctl/">bluetoothctl</a>(1)</b></dd>
</dl><h3>Methods</h3> <h3>void RegisterAgent(object agent, string capability)</h3>
<p>Registers pairing agent.</p>
<p>The object path defines the path of the agent that will be called when user input is needed and must implement <b>org.bluez.Agent(5)</b> interface.</p>
<p>Every application can register its own agent and for all actions triggered by that application its agent is used.</p>
<p>It is not required by an application to register an agent. If an application does chooses to not register an agent, the default agent is used. This is on most cases a good idea. Only application like a pairing wizard should register their own agent.</p>
<p>An application can only register one agent. Multiple agents per application is not supported.</p>
<p>Possible capability values:</p> <dl> 
<dt><b>&quot;&quot;</b></dt> 
<dd>Fallback to &quot;KeyboardDisplay&quot;.</dd> 
<dt><b>&quot;DisplayOnly&quot;</b></dt> 
 
<dt><b>&quot;DisplayYesNo&quot;</b></dt> 
 
<dt><b>&quot;KeyboardOnly&quot;</b></dt> 
 
<dt><b>&quot;NoInputNoOutput&quot;</b></dt> 
 
<dt><b>&quot;KeyboardDisplay&quot;</b></dt> 

</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyExists</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; agent &lt;on/off/auto/capability&gt;</dd>
</dl><h3>void UnregisterAgent(object agent)</h3>
<p>Unregisters an agent that has been previously registered using <b>RegisterAgent</b>. The object path parameter must match the same value that has been used on registration.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.DoesNotExist</b></dt> 

</dl><h3>void RequestDefaultAgent(object agent)</h3>
<p>Requests to make the application agent the default agent. The application is required to register an agent.</p>
<p>Special permission might be required to become the default agent.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.DoesNotExist</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; default-agent</dd>
</dl>
