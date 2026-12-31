---

title: "bt-network(1)"
name: "bt-network"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bt-network/"
description: "bt-network – a bluetooth network manager"
---

<p>bt-network – a bluetooth network manager</p> <h2>SYNOPSIS</h2>
<p>bt-network [OPTION...]</p><p>Help Options: -h, --help</p><p>Application Options: -a, --adapter=&lt;name|mac&gt; -c, --connect &lt;name|mac&gt; &lt;uuid&gt; -s, --server &lt;gn|panu|nap&gt; &lt;brige&gt;</p><h2>DESCRIPTION</h2>
<p>This utility is used to manage network services (client/server). All servers will be automatically unregistered when the application terminates.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b> <br/> Show help</p>
<p><b>-a, --adapter &lt;name|mac&gt;</b> <br/> Specify adapter to use by his Name or MAC address <br/> (if this option does not defined - default adapter used)</p>
<p><b>-c, --connect &lt;name|mac&gt; &lt;uuid&gt;</b> <br/> Connect to the network device and return the network interface <br/> name, uuid can be either one of &quot;gn&quot;, &quot;panu&quot; or &quot;nap&quot;</p>
<p><b>-s, --server &lt;gn|panu|nap&gt; &lt;brige&gt;</b> <br/> Register server for the provided UUID, every new connection to <br/> this server will be added the bridge interface</p> <h2>AUTHOR</h2>
<p>Alexander Orlenko &lt;zxteam@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-bt-adapter/">bt-adapter</a></i>(1) <i><a href="/docs/linux/man/1-bt-agent/">bt-agent</a></i>(1) <i><a href="/docs/linux/man/1-bt-device/">bt-device</a></i>(1)</p>
