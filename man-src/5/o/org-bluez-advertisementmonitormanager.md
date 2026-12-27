---
title: "org.bluez.AdvertisementMonitorManager(5)"
name: "org-bluez-advertisementmonitormanager"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-advertisementmonitormanager/"
description: "org.bluez.AdvertisementMonitorManager – BlueZ D-Bus AdvertisementMonitorManager API documentation"
---

<p>org.bluez.AdvertisementMonitorManager - BlueZ D-Bus AdvertisementMonitorManager API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.AdvertisementMonitorManager1 [experimental]</dd> 
<dt><b>Object path</b></dt> 
<dd>/org/bluez/{hci0,hci1,...}</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-monitor(1)</b></dd>
</dl><h3>Methods</h3> <h3>void RegisterMonitor(object application)</h3>
<p>Registers the root path of a hierarchy of advertisement monitors implementing <b>org.bluez.AdvertisementMonitor(5)</b>.</p>
<p>The application object path together with the D-Bus ystem bus connection ID define the identification of the application registering advertisement monitors.</p>
<p>Once a root path is registered by a client via this method, the client can freely expose/unexpose advertisement monitors without re-registering the root path again.</p>
<p>After use, the client should call <b>UnregisterMonitor()</b> method to invalidate the advertisement monitors.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyExists</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[monitor] &gt; add-or-pattern &lt;start_pos&gt; &lt;ad_type&gt; &lt;content&gt;</dd>
</dl><h3>void UnregisterMonitor(object application)</h3>
<p>Unregisters a hierarchy of advertisement monitors that has been previously registered with <b>RegisterMonitor()</b>. The object path parameter must match the same value that has been used on registration.</p>
<p>Upon unregistration, the advertisement monitor(s) should expect to receive <b>Release()</b> method as the signal that the advertisement monitor(s) has been deactivated.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.DoesNotExist</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[monitor] &gt; remove-pattern &lt;monitor-id/all&gt;</dd>
</dl><h3>Properties</h3> <h3>array{string} SupportedMonitorTypes [read-only]</h3>
<p>This lists the supported types of advertisement monitors. An application should check this before instantiate and expose an object of <b>org.bluez.AdvertisementMonitor(5)</b>.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;or_patterns&quot;</b></dt> 
<dd>Patterns with logic OR applied. With this type, property <b>Patterns</b> must exist and has at least one pattern.</dd>
</dl><h3>array{string} SupportedFeatures [read-only]</h3>
<p>This lists the features of advertisement monitoring supported by <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b>.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;controller-patterns&quot;</b></dt> 
<dd>If the controller is capable of performing advertisement monitoring by patterns, <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> would offload the patterns to the controller to reduce power consumption.</dd>
</dl>
