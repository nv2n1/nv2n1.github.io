---
title: "libpipewire-module-access(7)"
name: "libpipewire-module-access"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-access/"
description: "libpipewire-module-access – Access"
---

<p>libpipewire-module-access – Access</p> <h2>DESCRIPTION</h2>
<p>The access module performs access checks on clients.</p>

<p>The access check is only performed once per client, subsequent checks return the same resolution.</p>

<p>Permissions assigned to a client are configured as arguments to this module, see below. Permission management beyond unrestricted access is delegated to an external agent, usually the session manager.</p>

<p>This module sets the <b>pipewire.access</b> as follows:</p>

<dl> 
<dt>•</dt> 
<dd>If access.legacy module option is not enabled:  </dd>
</dl>
<p>The value defined for the socket in access.socket module option, or &quot;default&quot; if no value is defined.</p>
<dl> 
<dt>•</dt> 
<dd>If access.legacy is enabled, the value is:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>&quot;flatpak&quot;: if client is a Flatpak client</dd> 
<dt> •</dt> 
<dd>&quot;unrestricted&quot;: if <b>pipewire.client.access</b> client property is set to &quot;allowed&quot;</dd> 
<dt> •</dt> 
<dd>Value of <b>pipewire.client.access</b> client property, if set</dd> 
<dt> •</dt> 
<dd>&quot;unrestricted&quot;: otherwise</dd>
</dl>
<p>If the resulting <b>pipewire.access</b> value is &quot;unrestricted&quot;, this module will give the client all permissions to access all resources. Otherwise, the client will be forced to wait until an external actor, such as the session manager, updates the client permissions.</p>

<p>For connections from applications running inside Flatpak, and not mediated by other clients (eg. portal or pipewire-pulse), the pipewire.access.portal.app_id property is to the Flatpak application ID, if found. In addition, pipewire.sec.flatpak is set to true.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-access</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<dl> 
<dt>•</dt> 
<dd>access.socket = { &quot;socket-name&quot; = &quot;access-value&quot;, ... }:  </dd>
</dl>
<p>Socket-specific access permissions. Has the default value { &quot;CORENAME-manager&quot;: &quot;unrestricted&quot; } where CORENAME is the name of the PipeWire core, usually pipewire-0.</p>
<dl> 
<dt>•</dt> 
<dd>access.legacy = true: enable backward-compatible access mode. Cannot be enabled when using socket-based permissions.  </dd>
</dl>
<p>If access.socket is not specified, has the default value true otherwise false.</p>

<p><b>Warning</b></p>
<p>The legacy mode is deprecated. The default value is subject to change and the legacy mode may be removed in future PipeWire releases.</p> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior:</p>

<ul> <li><b>pipewire.access</b></li> <li><b>pipewire.client.access</b></li>
</ul> <h2>CONFIG OVERRIDE</h2>
<p>A module.access.args config section can be added to override the module arguments.</p>

<pre># ~/.config/pipewire/pipewire.conf.d/my-access-args.conf
module.access.args = {
     access.socket = {
         pipewire-0 = &quot;default&quot;,
         pipewire-0-manager = &quot;unrestricted&quot;,
     }
}</pre> <h2>EXAMPLE CONFIGURATION</h2>
<pre> context.modules = [
  {   name = libpipewire-module-access
      args = {
          # Use separate socket for session manager applications,
          # and pipewire-0 for usual applications.
          access.socket = {
              pipewire-0 = &quot;default&quot;,
              pipewire-0-manager = &quot;unrestricted&quot;,
          }
      }
  }
]</pre>
<p><b>See also</b></p>
<p><b>pw_resource_error</b></p>
<p><b>pw_impl_client_update_permissions</b></p>
