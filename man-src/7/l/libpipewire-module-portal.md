---
title: "libpipewire-module-portal(7)"
name: "libpipewire-module-portal"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-portal/"
description: "libpipewire-module-portal – Portal"
---

<p>libpipewire-module-portal – Portal</p> <h2>DESCRIPTION</h2>
<p>The portal module performs access control management for clients started inside an XDG portal.</p>

<p>The module connects to the session DBus and subscribes to NameOwnerChanged signals for the org.freedesktop.portal.Desktop name. The PID of the DBus name owner is the portal.</p>

<p>A client connection from the portal PID to PipeWire gets assigned a <b>pipewire.access</b> of &quot;portal&quot; and set to permissions ALL - it is the responsibility of the portal to limit the permissions before passing the connection on to the client. See <b>Access Control</b> for details on permissions.</p>

<p>Clients connecting from other PIDs are ignored by this module.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-portal</p>
 <h2>MODULE OPTIONS</h2>
<p>There are no module-specific options.</p>
 <h2>GENERAL OPTIONS</h2>
<p>There are no general options for this module.</p>
 <h2>EXAMPLE CONFIGURATION</h2>
<pre>context.modules = [
 {   name = libpipewire-module-portal }
]</pre>
