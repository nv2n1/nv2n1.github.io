---
title: "libpipewire-module-client-node(7)"
name: "libpipewire-module-client-node"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-client-node/"
description: "libpipewire-module-client-node – Client Node"
---

<p>libpipewire-module-client-node – Client Node</p> <h2>DESCRIPTION</h2>
<p>Allow clients to export processing nodes to the PipeWire daemon.</p>

<p>This module creates 2 export types, one for the <b>PW_TYPE_INTERFACE_Node</b> and another for the <b>SPA_TYPE_INTERFACE_Node</b> interfaces.</p>

<p>With <b>pw_core_export()</b>, objects of these types can be exported to the PipeWire server. All actions performed on the node locally will be visible to connecteced clients and scheduling of the Node will be performed.</p>

<p>Objects of the <b>PW_TYPE_INTERFACE_Node</b> interface can be made with <b>pw_context_create_node()</b>, for example. You would manually need to create and add an object of the <b>SPA_TYPE_INTERFACE_Node</b> interface. Exporting a <b>SPA_TYPE_INTERFACE_Node</b> directly will first wrap it in a <b>PW_TYPE_INTERFACE_Node</b> interface.</p>

<p>Usually this module is not used directly but through the <b>Stream</b> and <b>Filter</b> APIs, which provides API to implement the <b>SPA_TYPE_INTERFACE_Node</b> interface.</p>

<p>In some cases, it is possible to use this factory directly (the PipeWire JACK implementation does this). With <b>pw_core_create_object()</b> on the client-node factory will result in a <b>PW_TYPE_INTERFACE_ClientNode</b> proxy that can be used to control the server side created <b>Node Impl</b>.</p>

<p>Schematically, the client side <b>Node Impl</b> is wrapped in the ClientNode proxy and unwrapped by the server side resource so that all actions on the client side node are reflected on the server side node and server side actions are reflected in the client.</p>

<pre>  client side proxy                            server side resource
.------------------------------.            .----------------------------------.
| PW_TYPE_INTERFACE_ClientNode |            |  PW_TYPE_INTERFACE_Node          |
|.----------------------------.|  IPC       |.--------------------------------.|
|| PW_TYPE_INTERFACE_Node     || -----&gt;     || SPA_TYPE_INTERFACE_Node        ||
||.--------------------------.||            ||.------------------------------.||
||| SPA_TYPE_INTERFACE_Node  |||            ||| PW_TYPE_INTERFACE_ClientNode |||
|||                          |||            |||                              |||
||'--------------------------'||            ||'------------------------------'||
|'----------------------------'|            |'--------------------------------'|</pre> <h2>MODULE NAME</h2>
<p>libpipewire-module-client-node</p>
 <h2>MODULE OPTIONS</h2>
<p>This module has no options.</p>
 <h2>PROPERTIES FOR THE CREATE_OBJECT CALL</h2>
<p>All properties are passed directly to the <b>pw_context_create_node()</b> call.</p>
 <h2>EXAMPLE CONFIGURATION</h2>
<p>The module is usually added to the config file of the main PipeWire daemon and the clients.</p>

<pre>context.modules = [
{ name = libpipewire-module-client-node }
]</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>module-spa-node-factory: make nodes from a factory</dd>
</dl>
