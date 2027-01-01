---
title: "libpipewire-module-client-device(7)"
name: "libpipewire-module-client-device"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-client-device/"
description: "libpipewire-module-client-device – Client Device"
---

<p>libpipewire-module-client-device – Client Device</p> <h2>DESCRIPTION</h2>
<p>Allow clients to export devices to the PipeWire daemon.</p>

<p>This module creates an export type for the <b>SPA_TYPE_INTERFACE_Device</b> interface.</p>

<p>With <b>pw_core_export()</b>, objects of this type can be exported to the PipeWire server. All actions performed on the device locally will be visible to connecteced clients.</p>

<p>In some cases, it is possible to use this factory directly. With <b>pw_core_create_object()</b> on the client-device factory will result in a <b>SPA_TYPE_INTERFACE_Device</b> proxy that can be used to control the server side created <b>Device Impl</b>.</p>

<p>Schematically, the client side <b>Device</b> is wrapped in the ClientDevice proxy and unwrapped by the server side resource so that all actions on the client side device are reflected on the server side device and server side actions are reflected in the client.</p>

<pre>  client side proxy                            server side resource
.------------------------------.            .----------------------------------.
| SPA_TYPE_INTERFACE_Device    |            |  PW_TYPE_INTERFACE_Device        |
|                              |  IPC       |.--------------------------------.|
|                              | -----&gt;     || SPA_TYPE_INTERFACE_Device      ||
|                              |            |'--------------------------------'|</pre> <h2>MODULE NAME</h2>
<p>libpipewire-module-client-device</p>
 <h2>MODULE OPTIONS</h2>
<p>This module has no options.</p>
 <h2>PROPERTIES FOR THE CREATE_OBJECT CALL</h2>
<p>All properties are passed directly to the <b>pw_context_create_device()</b> call.</p>
 <h2>EXAMPLE CONFIGURATION</h2>
<p>The module is usually added to the config file of the main PipeWire daemon and the clients.</p>

<pre>context.modules = [
{ name = libpipewire-module-client-device }
]</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>module-spa-device-factory: make nodes from a factory</dd>
</dl>
