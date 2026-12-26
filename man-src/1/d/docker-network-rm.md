---

title: "docker-network-rm(1)"
name: "docker-network-rm"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-network-rm/"
description: "docker-network-rm – Remove one or more networks"
---

<p>docker-network-rm – Remove one or more networks</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker network rm NETWORK [NETWORK...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes one or more networks by name or identifier. To remove a network, you must first disconnect any containers connected to it. To remove the network named 'my-network':</p>

<pre>$ docker network rm my-network
</pre>

<p>To delete multiple networks in a single <b>docker network rm</b> command, provide multiple network names or ids. The following example deletes a network with id <b>3695c422697f</b> and a network named <b>my-network</b>:</p>

<pre>$ docker network rm 3695c422697f my-network
</pre>

<p>When you specify multiple networks, the command attempts to delete each in turn. If the deletion of one network fails, the command continues to the next on the list and tries to delete that. The command reports success or failure for each deletion.</p>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--force</b>[=false] 	Do not error if the network does not exist</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-network/">docker-network</a>(1)</b></p>
