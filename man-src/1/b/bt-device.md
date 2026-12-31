---

title: "bt-device(1)"
name: "bt-device"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bt-device/"
description: "bt-device – a bluetooth device manager"
---

<p>bt-device – a bluetooth device manager</p> <h2>SYNOPSIS</h2>
<p>bt-device [OPTION...]</p><p>Help Options: -h, --help</p><p>Application Options: -a, --adapter=&lt;name|mac&gt; -l, --list -c, --connect=&lt;mac&gt; -d, --disconnect=&lt;name|mac&gt; -r, --remove=&lt;name|mac&gt; -i, --info=&lt;name|mac&gt; -s, --services &lt;name|mac&gt; [&lt;pattern&gt;] --set &lt;name|mac&gt; &lt;property&gt; &lt;value&gt; -v, --verbose</p><h2>DESCRIPTION</h2>
<p>This utility is used to manage Bluetooth devices. You can list added devices, connect to a new device, disconnect device, remove added device, show info about device, discover remote device services or change device properties.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b> <br/> Show help</p>
<p><b>-a, --adapter &lt;name|mac&gt;</b> <br/> Specify adapter to use by his Name or MAC address <br/> (if this option does not defined - default adapter used)</p>
<p><b>-l, --list</b> <br/> List added devices</p>
<p><b>-c, --connect &lt;mac&gt;</b> <br/> Connect to the remote device by his MAC, retrieve all SDP <br/> records and then initiate the pairing</p>
<p><b>-d, --disconnect &lt;name|mac&gt;</b> <br/> Disconnects a specific remote device by terminating the <br/> low-level ACL connection.</p>
<p><b>-r, --remove</b> <br/> Remove device (and also the pairing information)</p>
<p><b>-i, --info</b> <br/> Show information about device (returns all properties)</p>
<p><b>-s, --services &lt;name|mac&gt; [&lt;pattern&gt;]</b> <br/> Starts the service discovery to retrieve remote service records, <br/> the `pattern` parameter can be used to specify specific UUIDs</p>
<p><b>--set &lt;property&gt; &lt;value&gt;</b> <br/> Change device properties (see DEVICE PROPERTIES section for list <br/> of available properties)</p>
<p><b>-v, --verbose</b> <br/> Verbosely display remote service records (affect to service <br/> discovery mode)</p> <h2>DEVICE PROPERTIES</h2>
<p>string Address [ro] <br/> The Bluetooth device address (MAC) of the remote device.</p>
<p>string Name [ro] <br/> The Bluetooth remote device name.</p>
<p>string Icon [ro] <br/> Proposed icon name according to the freedesktop.org <br/> icon naming specification.</p>
<p>uint32 Class [ro] <br/> The Bluetooth class of device of the remote device.</p>
<p>list UUIDs [ro] <br/> List of 128-bit UUIDs that represents the available <br/> remote services.</p>
<p>boolean Paired [ro] <br/> Indicates if the remote device is paired.</p>
<p>boolean Connected [ro] <br/> Indicates if the remote device is currently connected.</p>
<p>boolean Trusted [rw] <br/> Indicates if the remote is seen as trusted.</p>
<p>boolean Blocked [rw] <br/> If set to true any incoming connections from the <br/> device will be immediately rejected.</p>
<p>string Alias [rw] <br/> The name alias for the remote device. The alias can <br/> be used to have a different friendly name for the <br/> remote device.</p>

<pre>        In case no alias is set, it will return the remote
        device name. Setting an empty string as alias will
        convert it back to the remote device name.
</pre>
<p>boolean LegacyPairing [ro] <br/> Set to true if the device only supports the pre-2.1 <br/> pairing mechanism.</p> <h2>AUTHOR</h2>
<p>Alexander Orlenko &lt;zxteam@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-bt-adapter/">bt-adapter</a></i>(1) <i><a href="/docs/linux/man/1-bt-agent/">bt-agent</a></i>(1) <i><a href="/docs/linux/man/1-bt-network/">bt-network</a></i>(1)</p>
