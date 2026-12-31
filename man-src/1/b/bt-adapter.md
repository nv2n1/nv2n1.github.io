---

title: "bt-adapter(1)"
name: "bt-adapter"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bt-adapter/"
description: "bt-adapter – a bluetooth adapter manager"
---

<p>bt-adapter – a bluetooth adapter manager</p> <h2>SYNOPSIS</h2>
<p>bt-adapter [OPTION...]</p><p>Help Options: -h, --help</p><p>Application Options: -l, --list -a, --adapter=&lt;name|mac&gt; -i, --info -d, --discover --set &lt;property&gt; &lt;value&gt;</p><h2>DESCRIPTION</h2>
<p>This utility is used to manage Bluetooth adapters. You can list all available adapters, show information about adapter, change adapter properties or discover remote devices.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b> <br/> Show help</p>
<p><b>-l, --list</b> <br/> List all available adapters</p>
<p><b>-a, --adapter &lt;name|mac&gt;</b> <br/> Specify adapter to use by his Name or MAC address <br/> (if this option does not defined - default adapter used)</p>
<p><b>-i, --info</b> <br/> Show information about adapter (returns all properties)</p>
<p><b>-d, --discover</b> <br/> Discover remote devices (with remote device name resolving)</p>
<p><b>--set &lt;property&gt; &lt;value&gt;</b> <br/> Change adapter properties (see ADAPTER PROPERTIES section for list <br/> of available properties)</p> <h2>ADAPTER PROPERTIES</h2>
<p>string Address [ro] <br/> The Bluetooth adapter address (MAC).</p>
<p>string Alias [rw] <br/> The Bluetooth adapter friendly name.</p>
<p>uint32 Class [ro] <br/> The Bluetooth class of device.</p>
<p>boolean Powered [rw] <br/> Switch an adapter on or off. This will also set the <br/> appropiate connectable state.</p>
<p>boolean Discoverable [rw] <br/> Switch an adapter to discoverable or non-discoverable <br/> to either make it visible or hide it.</p>

<pre>        If the DiscoverableTimeout is set to a non-zero
        value then the system will set this value back to
        false after the timer expired.
        In case the adapter is switched off, setting this
        value will fail.
</pre>
<p>boolean Pairable [rw] <br/> Switch an adapter to pairable or non-pairable.</p>

<pre>        Note that this property only affects incoming pairing
        requests.
</pre>
<p>uint32 PaireableTimeout [rw] <br/> The pairable timeout in seconds. A value of zero <br/> means that the timeout is disabled and it will stay in <br/> pareable mode forever.</p>
<p>uint32 DiscoverableTimeout [rw] <br/> The discoverable timeout in seconds. A value of zero <br/> means that the timeout is disabled and it will stay in <br/> discoverable/limited mode forever.</p>

<pre>        The default value for the discoverable timeout should
        be 180 seconds (3 minutes).
</pre>
<p>boolean Discovering [ro] <br/> Indicates that a device discovery procedure is active.</p>
<p>list UUIDs [ro] <br/> List of 128-bit UUIDs that represents the available local <br/> services.</p> <h2>AUTHOR</h2>
<p>Alexander Orlenko &lt;zxteam@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-bt-agent/">bt-agent</a></i>(1) <i><a href="/docs/linux/man/1-bt-device/">bt-device</a></i>(1) <i><a href="/docs/linux/man/1-bt-network/">bt-network</a></i>(1)</p>
