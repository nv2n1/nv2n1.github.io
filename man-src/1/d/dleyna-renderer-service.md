---
title: "dleyna-renderer-service(1)"
name: "dleyna-renderer-service"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dleyna-renderer-service/"
description: "dleyna-renderer-service – Accessing DLNA renderers on the network"
---

<p>dleyna-renderer-service - Accessing DLNA renderers on the network</p> <h2>SYNOPSIS</h2>
<pre><code>dleyna-renderer-service</code></pre><h2>DESCRIPTION</h2> <p>Users or administrators should never need to start this daemon as it will be automatically started by dbus-daemon whenever a process sends a D-Bus message to the <i>com.intel.dleyna-renderer</i> name on the session bus.</p><p><i>dleyna-renderer-service</i> can discover and be used for control of DLNA media renderer devices on the local network.</p>
<h2>OPTIONS</h2> <p>This command does not have any commandline options</p><h2>ENVIRONMENT</h2> <dl> 
<dt><b><i>G_MESSAGES_DEBUG</i></b></dt> 
<dd>Enable additional debug messages from the used libraries. Either <i>all</i> for all debug messages or a pattern for matching a subset of messages. The available message categories heavily depend on the library.</dd> 
<dt><b><i>GUPNP_DEBUG</i></b></dt> 
<dd>If set, GUPnP will print the content of SOAP calls</dd> 
<dt><b><i>DLEYNA_CONNECTOR_PATH</i></b></dt> 
<dd>Can be used to override the compile-time search path for the IPC connector</dd>
</dl>
<h2>BUGS</h2> <p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at &lt;https://gitlab.gnome.org/World/dLeyna/issues&gt;</p><h2>SEE ALSO</h2> <p>dleyna-renderer-service.conf(5)</p>
