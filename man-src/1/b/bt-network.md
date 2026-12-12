---

title: "bt-network(1)"
name: "bt-network"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bt-network/"
description: "bt-network – a bluetooth network manager"
---

<p> bt-network &#8211; a bluetooth network manager </p>
<h2>SYNOPSIS</h2>
<p> bt-network [OPTION&#8230;] </p>
<p> Help Options:<br/>
&nbsp;&nbsp;-h, &#8211;help </p>
<p> Application Options:<br/>
&nbsp;&nbsp;-a, &#8211;adapter=&lt;name|mac&gt;<br/>
&nbsp;&nbsp;-c, &#8211;connect&nbsp;&lt;name|mac&gt;&nbsp;&lt;uuid&gt;<br/>
&nbsp;&nbsp;-s, &#8211;server&nbsp;&lt;gn|panu|nap&gt;&nbsp;&lt;brige&gt;</p>
<h2>DESCRIPTION</h2>
<p> This utility is used to manage network services (client/server). All servers will be automatically unregistered when the application terminates.</p>
<h2>OPTIONS</h2>
<p> <code>-h, --help</code><br/>
&nbsp;Show help </p>
<p> <code>-a, --adapter &lt;name|mac&gt;</code><br/>
&nbsp;Specify adapter to use by his Name or&nbsp;MAC&nbsp;address<br/>
&nbsp;(if this option does not defined &#8211; default adapter used) </p>
<p> <code>-c, --connect &lt;name|mac&gt; &lt;uuid&gt;</code><br/>
&nbsp;Connect to the network device and return the network interface<br/>
&nbsp;name, uuid can be either one of&nbsp;&#8220;gn&#8221;,&nbsp;&#8220;panu&#8221;&nbsp;or&nbsp;&#8220;nap&#8221; </p>
<p> <code>-s, --server &lt;gn|panu|nap&gt; &lt;brige&gt;</code><br/>
&nbsp;Register server for the provided&nbsp;UUID,&nbsp;every new connection to<br/>
&nbsp;this server will be added the bridge interface</p>
<h2>AUTHOR</h2>
<p> Alexander Orlenko &lt;zxteam [at] gmail.com&gt;.</p>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-bt-adapter/">bt-adapter</a></i>(1) <i><a href="/docs/linux/man/1-bt-agent/">bt-agent</a></i>(1) <i><a href="/docs/linux/man/1-bt-device/">bt-device</a></i>(1) </p>
