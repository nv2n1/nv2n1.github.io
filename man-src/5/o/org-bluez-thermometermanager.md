---
title: "org.bluez.ThermometerManager(5)"
name: "org-bluez-thermometermanager"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-thermometermanager/"
description: "org.bluez.ThermometerManager – BlueZ D-Bus Health ThermometerManager API documentation"
---

<p>org.bluez.ThermometerManager - BlueZ D-Bus Health ThermometerManager API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.ThermometerManager1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}</dd>
</dl><h3>Methods</h3> <h3>void RegisterWatcher(object agent)</h3>
<p>Registers a watcher to monitor scanned measurements. This agent will be notified about final temperature measurements.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 

</dl><h3>void UnregisterWatcher(object agent)</h3>
<p>Unregisters a watcher.</p> <h3>void EnableIntermediateMeasurement(object agent)</h3>
<p>Enables intermediate measurement notifications for this agent. Intermediate measurements will be enabled only for thermometers which support it.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 

</dl><h3>void DisableIntermediateMeasurement(object agent)</h3>
<p>Disables intermediate measurement notifications for this agent. It will disable notifications in thermometers when the last agent removes the watcher for intermediate measurements.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotFound</b></dt> 

</dl><h2>Author</h2>
<p>Santiago Carot-Nemesio &lt;sancane@gmail.com&gt;</p>
