---

title: "idevicepair(1)"
name: "idevicepair"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicepair/"
description: "idevicepair – Manage host pairings with devices and usbmuxd."
---

<p>idevicepair – Manage host pairings with devices and usbmuxd.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicepair [OPTIONS] COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>Manage host pairings with devices and usbmuxd.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID.</dd> 
<dt><b>-w, --wireless</b></dt> 
<dd>perform wireless pairing (<b>see NOTE</b>).</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device (<b>see NOTE</b>).</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version information.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>systembuid</b></dt> 
<dd>print the system buid of the usbmuxd host.</dd> 
<dt><b>hostid</b></dt> 
<dd>print the host id for target device.</dd> 
<dt><b>pair</b></dt> 
<dd>pair device with this host.</dd> 
<dt><b>validate</b></dt> 
<dd>validate if device is paired with this host.</dd> 
<dt><b>unpair</b></dt> 
<dd>unpair device with this host.</dd> 
<dt><b>list</b></dt> 
<dd>list devices paired with this host.  </dd>
</dl> <h2>NOTE</h2>
<p>Pairing over network (wireless pairing) is only supported by Apple TV devices. To perform a wireless pairing, you need to use the <b>-w</b> command line switch.</p>
<p>Make sure to put the device into pairing mode first by opening Settings &gt; Remotes and Devices &gt; Remote App and Devices.</p>
<p>The pairable device will become visible with a special UDID, and then you can run idevicepair like this:</p>
<p><b>idevicepair -u fffc8:ab:cd:12:34:56fff -w pair</b></p>
<p>idevicepair will then ask for the PIN that the device is displaying and continues with the pairing once entered.</p>
<p>Please note that wireless pairing is currently not supported on Linux.</p>
 <h2>AUTHORS</h2>
<p>Nikias Bassen</p>
<p>Martin Szulecki</p>
<p>Julien Lavergne</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>
