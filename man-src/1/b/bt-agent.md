---

title: "bt-agent(1)"
name: "bt-agent"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bt-agent/"
description: "bt-adapter – a bluetooth agent"
---

<p> bt-adapter &#8211; a bluetooth agent </p>
<h2>SYNOPSIS</h2>
<p> bt-agent [OPTION&#8230;] </p>
<p> Help Options:<br/>
&nbsp;&nbsp;-h, &#8211;help </p>
<p> Application Options:<br/>
&nbsp;&nbsp;-c, &#8211;capability=&lt;capability&gt;<br/>
&nbsp;&nbsp;-p, &#8211;pin<br/>
&nbsp;&nbsp;-d, &#8211;daemon</p>
<h2>DESCRIPTION</h2>
<p> This interactive utility is used to manage incoming Bluetooth requests (eg. request of pincode, request of authorize a connection/service request, etc).</p>
<h2>OPTIONS</h2>
<p> <code>-h, --help</code><br/>
&nbsp;Show help </p>
<p> <code>-c, --capability &lt;capability&gt;</code><br/>
&nbsp;Specify the input and output capabilities of the agent.<br/>
&nbsp;`capability`&nbsp;can be one of:<br/>
&nbsp;&nbsp;DisplayOnly<br/>
&nbsp;&nbsp;DisplayYesNo&nbsp;(default)<br/>
&nbsp;&nbsp;KeyboardOnly<br/>
&nbsp;&nbsp;NoInputNoOutput<br/>
&nbsp;(if this option does not defined &#8211;&nbsp;`DisplayYesNo&#8217;&nbsp;will be used) </p>
<p> <code>-p, --pin &lt;file path&lt;gt</code>&gt;<br/>
&nbsp;Use a file that holds a list of authorization codes for each device by name or mac address.<br/>
&nbsp;The contents of the file should be in this format:<br/>
&nbsp;&nbsp;AA:BB:CC:DD:EE:FF&nbsp;&nbsp;&nbsp;&nbsp;123456&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;RemoteDeviceName&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(accept any pin code)<br/>
&nbsp;If a pin file is included, it will check the passkey of the pairing device against the key included in the file. It will automatically authorize the device if the key matches, otherwise it will request the user for manual authorization. </p>
<p> <code>-d, --daemon</code><br/>
&nbsp;Run the agent as a background process&nbsp;(as a daemon).<br/>
&nbsp;The agent will rely on a pin file and request no manual user authorization. Any devices that attempt to pair without a valid passkey defined in the pin file will be automatically rejected.</p>
<h2>AUTHOR</h2>
<p> Alexander Orlenko &lt;zxteam [at] gmail.com&gt;.</p>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-bt-adapter/">bt-adapter</a></i>(1) <i><a href="/docs/linux/man/1-bt-device/">bt-device</a></i>(1) <i><a href="/docs/linux/man/1-bt-network/">bt-network</a></i>(1) </p>
