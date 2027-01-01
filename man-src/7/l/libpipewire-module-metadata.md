---
title: "libpipewire-module-metadata(7)"
name: "libpipewire-module-metadata"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-metadata/"
description: "libpipewire-module-metadata – Metadata"
---

<p>libpipewire-module-metadata – Metadata</p> <h2>DESCRIPTION</h2>
<p>Allows clients to export a metadata store to the PipeWire server.</p>

<p>Both the client and the server need to load this module for the metadata to be exported.</p>

<p>This module creates a new factory and a new export type for the <b>PW_TYPE_INTERFACE_Metadata</b> interface.</p>

<p>A client will first create an implementation of the PW_TYPE_INTERFACE_Metadata interface with <b>pw_context_create_metadata()</b>, for example. With the <b>pw_core_export()</b>, this module will create a server side resource to expose the metadata implementation to other clients. Modifications done by the client on the local metadata interface will be visible to all PipeWire clients.</p>

<p>It is also possible to use the factory to create metadata in the current processes using a config file fragment.</p>

<p>As an argument to the create_object call, a set of properties will control the name of the metadata and some initial values.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-metadata</p>
 <h2>MODULE OPTIONS</h2>
<p>This module has no options.</p>
 <h2>PROPERTIES FOR THE CREATE_OBJECT CALL</h2>
<ul> <li>metadata.name: The name of the new metadata object. If not given, the metadata object name will be default.</li> <li>metadata.values: A JSON array of objects with initial values for the metadata object.  </li>
</ul>
<p>the metadata.values key has the following layout:</p>

<pre>metadata.values = [
   { id = &lt;int&gt;  key = &lt;key&gt;  type = &lt;type&gt; value = &lt;object&gt; }
   ....
]</pre>
<dl> 
<dt> •</dt> 
<dd><b>id</b><b>: an optional object id for the metadata, default 0</b></dd> 
<dt> •</dt> 
<dd>key: a string, the metadata key</dd> 
<dt> •</dt> 
<dd>type: an optional metadata value type</dd> 
<dt> •</dt> 
<dd>value: a JSON item, the metadata value.</dd>
</dl> <h2>EXAMPLE CONFIGURATION</h2>
<p>The module is usually added to the config file of the main PipeWire daemon and the clients.</p>

<pre>context.modules = [
{ name = libpipewire-module-metadata }
]</pre> <h2>CONFIG OBJECTS</h2>
<p>To create an object from the factory, one can use the <b>pw_core_create_object()</b> method or make an object in the context.objects section like in the main PipeWire daemon config file:</p>

<pre>context.objects = [
{ factory = metadata
    args = {
        metadata.name = default
        metadata.values = [
           { key = default.audio.sink   value = { name = somesink } }
           { key = default.audio.source value = { name = somesource } }
        ]
    }
}</pre>
<p>This creates a new default metadata store with 2 key/values.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>pw-metadata: a tool to manage metadata</dd>
</dl>
