---
title: "libvirt-guests(8)"
name: "libvirt-guests"
section: "8"
letter: "l"
url: "/docs/linux/man/8-libvirt-guests/"
description: "libvirt-guests – suspend/resume running libvirt guests"
---

<p>libvirt-guests - suspend/resume running libvirt guests</p> <h2>SYNOPSIS</h2>
<pre><code>libvirt-guests COMMAND</code></pre><h2>DESCRIPTION</h2>
<p><b>libvirt-guests</b> is a service that can be used to coordinate guest and host lifecycle actions. By default, <b>libvirt-guests</b> will suspend running guests when the host shuts down, and restore them to their pre-shutdown state when the host reboots.</p>
<p><b>libvirt-guests</b> is typically under control of systemd. When <b>libvirt-guests.service</b> is enabled, systemd will call <b>libvirt-guests</b> with the <b>start</b> <i>COMMAND</i> when the host boots. Conversely, systemd will call <b>libvirt-guests</b> with the <b>stop</b> <i>COMMAND</i> when the host shuts down.</p>
<p><b>libvirt-guests</b> can be used directly. In addition to the <b>start</b> and <b>stop</b> <i>COMMAND</i>s, it also supports <b>status</b>, <b>restart</b>, <b>condrestart</b>, <b>try-restart</b>, <b>reload</b>, <b>force-reload</b>, <b>gueststatus</b>, and <b>shutdown</b> <i>COMMAND</i>s.</p> <h2>FILES</h2>
<p><b>libvirt-guests</b> defines several variables to control service behavior. The default value of these variables can be overridden in:</p> <dl> 
<dt>•</dt> 
<dd><b>/etc/default/libvirt-guests</b></dd>
</dl><p>The following variables are supported:</p> <ul> <li>URIS=default <p>URIs to check for running guests. Example: <b>URIS='default xen:///system xen+tcp://host/system lxc:///system'</b></p> </li> <li>ON_BOOT=ignore <p>Action taken on host boot</p> </li>
</ul> <ul> <li>start <p>All guests which were running on shutdown are started on boot regardless of their autostart settings</p> </li> <li>ignore <p><b>libvirt-guests</b> won't start any guest on boot, however, guests marked as autostart will still be automatically started by libvirtd</p> </li>
</ul>
<ul> <li>START_DELAY=0 <p>Number of seconds to wait between each guest start. Set to 0 to allow parallel startup.</p> </li> <li>ON_SHUTDOWN=shutdown <p>Action taken on host shutdown</p> </li>
</ul> <ul> <li>suspend <p>All running guests are suspended using virsh managedsave</p> </li> <li>shutdown <p>All running guests are asked to shutdown. Please be careful with this settings since there is no way to distinguish between a guest which is stuck or ignores shutdown requests and a guest which just needs a long time to shutdown. When setting ON_SHUTDOWN=shutdown, you must also set SHUTDOWN_TIMEOUT to a value suitable for your guests.</p> </li>
</ul>
<ul> <li>PARALLEL_SHUTDOWN=0 <p>Number of guests will be shutdown concurrently, taking effect when &quot;ON_SHUTDOWN&quot; is set to &quot;shutdown&quot;. If Set to 0, guests will be shutdown one after another. Number of guests on shutdown at any time will not exceed number set in this variable.</p> </li> <li>SHUTDOWN_TIMEOUT=300 <p>Number of seconds we're willing to wait for a guest to shut down. If parallel shutdown is enabled, this timeout applies as a timeout for shutting down all guests on a single URI defined in the variable URIS. If this is 0, then there is no time out (use with caution, as guests might not respond to a shutdown request). The default value is 300 seconds (5 minutes).</p> </li> <li>BYPASS_CACHE=0 <p>If non-zero, try to bypass the file system cache when saving and restoring guests, even though this may give slower operation for some file systems.</p> </li> <li>SYNC_TIME=0 <p>If non-zero, try to sync guest time on domain resume. Be aware, that this requires guest agent with support for time synchronization running in the guest. By default, this functionality is turned off.</p> </li> <li>PERSISTENT_ONLY=default <p>Defines what type of guest virtual machine ON_SHUTDOWN action is applied to</p> </li>
</ul> <ul> <li>default <p>This implements the already existing default behavior. If ON_SHUTDOWN action is shutdown, transient and persistent guest virtual machines are asked to shutdown. If ON_SHUTDOWN action is suspend, only persistent guest virtual machines are asked to suspend.</p> </li> <li>true <p>ON_SHUTDOWN action is executed only on persistent guest virtual machines. Transient guest virtual machines are not affected.</p> </li> <li>false <p>ON_SHUTDOWN action is executed on persistent and transient guest virtual machines.</p> </li>
</ul>
<h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>AUTHORS</h2>
<p>Please refer to the AUTHORS file distributed with libvirt.</p> <h2>LICENSE</h2>
<p><b>libvirt-guests</b> is distributed under the terms of the GNU LGPL v2.1+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-libvirtd/">libvirtd</a>(8), &lt;https://libvirt.org/&gt;</p>
