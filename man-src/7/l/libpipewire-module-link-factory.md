---
title: "libpipewire-module-link-factory(7)"
name: "libpipewire-module-link-factory"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-link-factory/"
description: "libpipewire-module-link-factory – Link Factory"
---

<p>libpipewire-module-link-factory – Link Factory</p> <h2>DESCRIPTION</h2>
<p>Allows clients to create links between ports.</p>

<p>This module creates a new factory. Clients that can see the factory can use the factory name (link-factory) to create new link objects with <b>pw_core_create_object()</b>. It is also possible to create objects in the config file.</p>

<p>Object of the <b>PW_TYPE_INTERFACE_Link</b> will be created and a proxy to it will be returned.</p>

<p>As an argument to the create_object call, a set of properties will control what ports will be linked.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-link-factory</p>
 <h2>MODULE OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd>allow.link.passive: if the link.passive property is allowed. Default false. By default, the core will decide when a link is passive based on the properties of the node and ports.</dd>
</dl> <h2>PROPERTIES FOR THE CREATE_OBJECT CALL</h2>
<ul> <li>link.output.node: The output node to use. This can be the node object.id, node.name, node.nick, node.description or object.path of a node. When the property is not given or NULL, the output port should be specified.</li> <li>link.output.port: The output port to link. This can be a port object.id, port.name, port.alias or object.path. If an output node is specified, the port must belong to the node. Finding a port in a node using the port.id is deprecated and may lead to unexpected results when the port.id also matches an object.id. If no output port is given, an output node must be specified and a random (unlinked) port will be used from the node.</li> <li>link.input.node: The input node to use. This can be the node object.id, node.name, node.nick, node.description or object.path of a node. When the property is not given or NULL, the input port should be specified.</li> <li>link.input.port: The input port to link. This can be a port object.id, port.name, port.alias or object.path. If an input node is specified, the port must belong to the node. Finding a port in a node using the port.id is deprecated and may lead to unexpected results when the port.id also matches an object.id. If no input port is given, an input node must be specified and a random (unlinked) port will be used from the node.</li> <li>object.linger: Keep the link around even when the client that created it is gone.</li> <li>link.passive: The link is passive, meaning that it will not keep nodes busy. By default this property is ignored and the node and port properties are used to determine the passive state of the link.</li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<p>The module is usually added to the config file of the main pipewire daemon.</p>

<pre>context.modules = [
{ name = libpipewire-link-factory
  args = {
      #allow.link.passive = false
  }
}
]</pre> <h2>CONFIG OVERRIDE</h2>
<p>A module.link-factory.args config section can be added to override the module arguments.</p>

<pre># ~/.config/pipewire/pipewire.conf.d/my-link-factory-args.conf
module.link-factory.args = {
    #allow.link.passive = false
}</pre> <h2>CONFIG OBJECTS</h2>
<p>To create an object from the factory, one can use the <b>pw_core_create_object()</b> method or make an object in the context.objects section like:</p>

<pre>context.objects = [
{ factory = link-factory
    args = {
        link.output.node = system
        link.output.port = capture_2
        link.input.node  = my-mic
        link.input.port  = input_FR
    }
}</pre>
<p>Note that this only works when the ports that need to be linked are available at the time the config file is parsed.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>pw-link: a tool to manage port links</dd>
</dl>
