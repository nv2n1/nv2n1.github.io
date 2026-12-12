---

title: "bt-device(1)"
name: "bt-device"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bt-device/"
description: "bt-device – a bluetooth device manager"
---

<p> bt-device &#8211; a bluetooth device manager </p>
<h2>SYNOPSIS</h2>
<p> bt-device [OPTION&#8230;] </p>
<p> Help Options:<br/>
&nbsp;&nbsp;-h, &#8211;help </p>
<p> Application Options:<br/>
&nbsp;&nbsp;-a, &#8211;adapter=&lt;name|mac&gt;<br/>
&nbsp;&nbsp;-l, &#8211;list<br/>
&nbsp;&nbsp;-c, &#8211;connect=&lt;mac&gt;<br/>
&nbsp;&nbsp;-d, &#8211;disconnect=&lt;name|mac&gt;<br/>
&nbsp;&nbsp;-r, &#8211;remove=&lt;name|mac&gt;<br/>
&nbsp;&nbsp;-i, &#8211;info=&lt;name|mac&gt;<br/>
&nbsp;&nbsp;-s, &#8211;services&nbsp;&lt;name|mac&gt;&nbsp;[&lt;pattern&gt;]<br/>
&nbsp;&nbsp;&#8211;set&nbsp;&lt;name|mac&gt;&nbsp;&lt;property&gt;&nbsp;&lt;value&gt;<br/>
&nbsp;&nbsp;-v, &#8211;verbose</p>
<h2>DESCRIPTION</h2>
<p> This utility is used to manage Bluetooth devices. You can list added devices, connect to a new device, disconnect device, remove added device, show info about device, discover remote device services or change device properties.</p>
<h2>OPTIONS</h2>
<p> <code>-h, --help</code><br/>
&nbsp;Show help </p>
<p> <code>-a, --adapter &lt;name|mac&gt;</code><br/>
&nbsp;Specify adapter to use by his Name or&nbsp;MAC&nbsp;address<br/>
&nbsp;(if this option does not defined &#8211; default adapter used) </p>
<p> <code>-l, --list</code><br/>
&nbsp;List added devices </p>
<p> <code>-c, --connect &lt;mac&gt;</code><br/>
&nbsp;Connect to the remote device by his&nbsp;MAC,&nbsp;retrieve all&nbsp;SDP<br/>
&nbsp;records and then initiate the pairing </p>
<p> <code>-d, --disconnect &lt;name|mac&gt;</code><br/>
&nbsp;Disconnects a specific remote device by terminating the<br/>
&nbsp;low-level&nbsp;ACL&nbsp;connection. </p>
<p> <code>-r, --remove</code><br/>
&nbsp;Remove device&nbsp;(and also the pairing information) </p>
<p> <code>-i, --info</code><br/>
&nbsp;Show information about device&nbsp;(returns all properties) </p>
<p> <code>-s, --services &lt;name|mac&gt; [&lt;pattern&gt;]</code><br/>
&nbsp;Starts the service discovery to retrieve remote service records,<br/>
&nbsp;the&nbsp;`pattern`&nbsp;parameter can be used to specify specific UUIDs </p>
<p> <code>--set &lt;property&gt; &lt;value&gt;</code><br/>
&nbsp;Change device properties&nbsp;(see&nbsp;DEVICE PROPERTIES&nbsp;section for list<br/>
&nbsp;of available properties) </p>
<p> <code>-v, --verbose</code><br/>
&nbsp;Verbosely display remote service records&nbsp;(affect to service<br/>
&nbsp;discovery mode)</p>
<h2>DEVICE PROPERTIES</h2>
<p> string Address [ro]<br/>
&nbsp;&nbsp;The Bluetooth device address&nbsp;(MAC)&nbsp;of the remote device. </p>
<p> string Name [ro]<br/>
&nbsp;&nbsp;The Bluetooth remote device name. </p>
<p> string Icon [ro]<br/>
&nbsp;&nbsp;Proposed icon name according to the freedesktop.org<br/>
&nbsp;&nbsp;icon naming specification. </p>
<p> uint32 Class [ro]<br/>
&nbsp;&nbsp;The Bluetooth class of device of the remote device. </p>
<p> list UUIDs [ro]<br/>
&nbsp;&nbsp;List of 128-bit UUIDs that represents the available<br/>
&nbsp;&nbsp;remote services. </p>
<p> boolean Paired [ro]<br/>
&nbsp;&nbsp;Indicates if the remote device is paired. </p>
<p> boolean Connected [ro]<br/>
&nbsp;&nbsp;Indicates if the remote device is currently connected. </p>
<p> boolean Trusted [rw]<br/>
&nbsp;&nbsp;Indicates if the remote is seen as trusted. </p>
<p> boolean Blocked [rw]<br/>
&nbsp;&nbsp;If set to true any incoming connections from the<br/>
&nbsp;&nbsp;device will be immediately rejected. </p>
<p> string Alias [rw]<br/>
&nbsp;&nbsp;The name alias for the remote device. The alias can<br/>
&nbsp;&nbsp;be used to have a different friendly name for the<br/>
&nbsp;&nbsp;remote device. </p>
<pre>
        In case no alias is set, it will return the remote
        device name. Setting an empty string as alias will
        convert it back to the remote device name.
</pre>
<p> boolean LegacyPairing [ro]<br/>
&nbsp;&nbsp;Set to true if the device only supports the pre-2.1<br/>
&nbsp;&nbsp;pairing mechanism.</p>
<h2>AUTHOR</h2>
<p> Alexander Orlenko &lt;zxteam [at] gmail.com&gt;.</p>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-bt-adapter/">bt-adapter</a></i>(1) <i><a href="/docs/linux/man/1-bt-agent/">bt-agent</a></i>(1) <i><a href="/docs/linux/man/1-bt-network/">bt-network</a></i>(1) </p>
