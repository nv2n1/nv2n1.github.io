---
title: "bluetooth-meshd(8)"
name: "bluetooth-meshd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bluetooth-meshd/"
description: "bluetooth-meshd – Bluetooth Mesh daemon"
---

<p>bluetooth-meshd - Bluetooth Mesh daemon</p> <h2>SYNOPSIS</h2>
<pre><code>bluetooth-meshd [options ...]</code></pre><h2>DESCRIPTION</h2>
<p>Daemon for managing Bluetooth Mesh connections on Linux.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Print bluetooth-meshd options and exit.</dd> 
<dt><b>-n<b>,</b><b> --nodetach</b></b></dt> 
<dd>Enable logging in foreground. Directs log output to the controlling terminal in addition to syslog.</dd> 
<dt><b>-i</b><i> &lt;type&gt;,<b></b></i><b><b> --io</b></b><i><b> &lt;type&gt;</b></i></dt> 
<dd>Specifies I/O interface type: <p><i>auto</i> - Use first available controller: via MGMT interface if kernel supports it, otherwise, via raw HCI socket.</p> <p><i>generic:[hci]&lt;index&gt;</i> - Use generic HCI io on interface hci&lt;index&gt;.</p> <p><i>unit:&lt;fd_path&gt;</i>- Specifies open file descriptor for daemon testing.</p> <p>By default, if no type is specified, uses auto I/O on the first available controller.</p> </dd> 
<dt><b>-c</b><i> &lt;file&gt;,<b></b></i><b><b> --config</b></b><i><b> &lt;file&gt;</b></i></dt> 
<dd>Specifies an explicit config file path instead of relying on the default path(<i>/etc/bluetooth/mesh-main.conf</i>) for the config file.</dd> 
<dt><b>-s</b><i> &lt;dir_path&gt;,<b></b></i><b><b> --storage</b></b><i><b> &lt;dir</b></i><b><b>path&gt;</b></b></dt> 
<dd>Specifies an explicit storage directory path instead of the default path(<i>/var/lib/bluetooth/mesh</i>) for storing mesh node(s) configuration.</dd> 
<dt><b>-d<i>,</i><b> --debug</b></b></dt> 
<dd>Enable debug output.</dd> 
<dt><b>-b<b>,</b><b> --dbus-debug</b></b></dt> 
<dd>Enable D-Bus debug output.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b><i>/etc/bluetooth/mesh-main.conf</i></b></dt> 
<dd>Location of the global configuration file containing mesh daemon settings.</dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
