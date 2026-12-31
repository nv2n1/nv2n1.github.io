---
title: "usbmuxd(8)"
name: "usbmuxd"
section: "8"
letter: "u"
url: "/docs/linux/man/8-usbmuxd/"
description: "usbmuxd – Expose a socket to multiplex connections from and to iOS devices."
---

<p>usbmuxd – Expose a socket to multiplex connections from and to iOS devices.</p> <h2>SYNOPSIS</h2>
<pre><code>usbmuxd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>usbmuxd stands for &quot;USB multiplexing daemon&quot;. This daemon is in charge of multiplexing connections over USB to an iOS device. To users, it means you can sync your music, contacts, photos, etc. over USB. To developers, it means you can connect to any listening localhost socket on the device. usbmuxd is not used for tethering data transfer which uses a dedicated USB interface as a virtual network device. Multiple connections to different TCP ports can happen in parallel. The higher-level layers are handled by libimobiledevice.</p>
<p>When usbmuxd is running (normally started, or stopped as a result of &quot;udev&quot; auto-insertion messages or by systemd) it provides a socket interface in &quot;/var/run/usbmuxd&quot; that is designed to be compatible with the socket interface that is provided on Mac OS X.</p>
<p>You should also create a &quot;usbmux&quot; user that has access to USB devices on your system. Alternatively, you can pass a different username using the -U argument.</p>
<p>Due to iOS 7 the daemon now also manages pairing records with iOS devices and the host in &quot;/var/lib/lockdown&quot; (Linux) or &quot;/var/db/lockdown&quot; (Mac OS X). Ensure proper permissions are setup for the daemon to access the directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-U, --user USER</b></dt> 
<dd>Change to this user after startup (needs USB privileges).</dd> 
<dt><b>-f, --foreground</b></dt> 
<dd>Do not daemonize (implies one -v).</dd> 
<dt><b>-n, --disable-hotplug</b></dt> 
<dd>Disables automatic discovery of devices on hotplug. Starting another instance will trigger discovery instead.</dd> 
<dt><b>-z, --enable-exit</b></dt> 
<dd>Enable &quot;--exit&quot; request from other instances and exit automatically if no device is attached.</dd> 
<dt><b>-u, --udev</b></dt> 
<dd>Run in udev operation mode (implies -n and -z).</dd> 
<dt><b>-s, --systemd</b></dt> 
<dd>Run in systemd operation mode (implies -z and -f).</dd> 
<dt><b>-x, --exit</b></dt> 
<dd>Notify a running instance to exit if there are no devices connected (sends SIGUSR1 to running instance) and exit.</dd> 
<dt><b>-X, --force-exit</b></dt> 
<dd>Notify a running instance to exit even if there are still devices connected (always works) and exit.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>be verbose (use twice or more to increase verbose level).</dd> 
<dt><b>-V, --version</b></dt> 
<dd>print version information and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information.  </dd>
</dl> <h2>AUTHOR</h2>
<p>The first usbmuxd daemon implementation was authored by Hector Martin.</p>
<p>Now mainly developed by Nikias Bassen, Martin Szulecki and contributors (see AUTHORS file).</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-idevice_id/">idevice_id</a>(1), <a href="/docs/linux/man/1-iproxy/">iproxy</a>(1).</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/usbmuxd</p>
