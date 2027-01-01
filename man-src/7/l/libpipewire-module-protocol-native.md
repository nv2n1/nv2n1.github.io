---
title: "libpipewire-module-protocol-native(7)"
name: "libpipewire-module-protocol-native"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-protocol-native/"
description: "libpipewire-module-protocol-native – Protocol Native"
---

<p>libpipewire-module-protocol-native – Protocol Native</p> <h2>DESCRIPTION</h2>
<p>The native protocol module implements the PipeWire communication between a client and a server using unix local sockets.</p>

<p>Normally this module is loaded in both client and server config files so that they can communicate.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-protocol-native</p>
 <h2>MODULE OPTIONS</h2>
<p>The module supports the following arguments:</p>

<dl> 
<dt>•</dt> 
<dd>sockets: [ { name = &quot;socket-name&quot;, owner = &quot;owner&quot;, group = &quot;group&quot;, mode = &quot;mode&quot;, selinux.context = &quot;context&quot; }, props = { ... }, ... ]  </dd>
</dl>
<p>Array of Unix socket names and (optionally) owner/permissions to serve, if the context is a server. If not absolute paths, the sockets are created in the default runtime directory.</p>

<p>The props are copied directly to any client that connects through this server socket and can be used to configure special permissions.</p>

<p>Has the default value [ { name = &quot;CORENAME&quot; }, { name = &quot;CORENAME-manager&quot; } ], where CORENAME is the name of the PipeWire core, usually pipewire-0.</p>

<p>The permissions have no effect for sockets from Systemd socket activation. Those should be configured via the <a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a>(5) mechanism.</p> <h2>GENERAL OPTIONS</h2>
<p>The name of the core is obtained as:</p>

<ul> <li>PIPEWIRE_CORE : the environment variable with the name of the core</li> <li><b>core.name</b> : in the context properties</li> <li>a name based on the process id</li>
</ul>
<p>The context will also become a server if:</p>

<ul> <li>PIPEWIRE_DAEMON : the environment is true</li> <li><b>core.daemon</b> : in the context properties is true</li>
</ul>
<p>The socket will be located in the directory obtained by looking at the following environment variables:</p>

<ul> <li>PIPEWIRE_RUNTIME_DIR</li> <li>XDG_RUNTIME_DIR</li> <li>USERPROFILE</li>
</ul>
<p>The socket address will be written into the notification file descriptor if the following environment variable is set:</p>

<dl> 
<dt>•</dt> 
<dd>PIPEWIRE_NOTIFICATION_FD</dd>
</dl>
<p>When a client connect, the connection will be made to:</p>

<ul> <li>PIPEWIRE_REMOTE : the environment with the remote name</li> <li><b>remote.name</b> : the property in the context.</li> <li>The default remote named &quot;pipewire-0&quot;</li>
</ul>
<p>A Special remote named &quot;internal&quot; can be used to make a connection to the local context. This can be done even when the server is not a daemon. It can be used to treat a local context as if it was a server.</p>
 <h2>CONFIG OVERRIDE</h2>
<p>A module.protocol-native.args config section can be added to override the module arguments.</p>

<pre># ~/.config/pipewire/pipewire.conf.d/my-protocol-native-args.conf
module.protocol-native.args = {
       sockets = [
           { name = &quot;pipewire-0&quot; }
           { name = &quot;pipewire-0-manager&quot; }
       ]
}</pre> <h2>EXAMPLE CONFIGURATION</h2>
<pre>context.modules = [
{ name = libpipewire-module-protocol-native }
]</pre>

<pre>context.modules = [
 { name = libpipewire-module-protocol-native,
   args = {
       sockets = [
           { name = &quot;pipewire-0&quot; }
           { name = &quot;pipewire-0-manager&quot; }
           { name = &quot;pipewire-1&quot;
             props = { my.connection = &quot;the other one&quot; }
           }
       ]
   }
 }
]</pre>
