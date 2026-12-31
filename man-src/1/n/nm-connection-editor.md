---

title: "nm-connection-editor(1)"
name: "nm-connection-editor"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nm-connection-editor/"
description: "nm-connection-editor – network connection editor for NetworkManager"
---

<p>nm-connection-editor – network connection editor for NetworkManager</p> <h2>SYNOPSIS</h2>
<pre><code>nm-connection-editor [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>nm-connection-editor</b> is a GTK‐based application to add, remove, and modify network connections stored by NetworkManager. NetworkManager must be running for any network connections to be added, removed, or modified.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-t, --type=&lt;type&gt;</b></dt> 
<dd>Type of connection to create or show. Values are NetworkManager setting names, eg &quot;802-3-ethernet&quot;, &quot;802-11-wireless&quot;, &quot;bridge&quot;, &quot;bond&quot;, &quot;infiniband&quot;, &quot;vlan&quot;, etc. Does nothing if --create or --show is not given.</dd> 
<dt><b>-s, --show</b></dt> 
<dd>Expand or collapse the network list to highlight the network connection type given by --type.</dd> 
<dt><b>-c, --create</b></dt> 
<dd>Create a new connection of the type given by --type and allow the user to modify connection details.</dd> 
<dt><b>-e, --edit=&lt;uuid&gt;</b></dt> 
<dd>Show the network connection edit window for the connection of the given UUID.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nmcli/">nmcli</a>(1),</b> <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a>(8),</b> <b><a href="/docs/linux/man/1-nm-applet/">nm-applet</a>(1).</b></p>
