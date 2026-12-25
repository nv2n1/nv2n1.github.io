---
title: "tor-instance-create(8)"
name: "tor-instance-create"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tor-instance-create/"
description: "tor-instance-create – Set up a new tor instance"
---

<p>tor-instance-create – Set up a new tor instance</p> <h2>SYNOPSIS</h2>
<pre><code>tor-instance-create instance_name</code></pre><h2>DESCRIPTION</h2>
<p>The Tor Debian package supports running multiple instances of the Tor daemon. This can be useful if you want to run multiple relays or bridge relays on a single system, of if you want to provide a hidden service in addition to running a relay.</p>
<p><b>tor-instance-create</b> is the tool that creates a new instance of Tor on a Debian system. In particular, it creates a new UNIX user with a home directory and a mostly empty tor configuration file.</p>
<p>The new user and group are named <b>_tor-</b><i>instance_name</i>. The user’s home directory, which is also the DataDirectory of the new tor instance, is <b>/var/lib/tor-instances/</b><i>instance_name</i>. The configuration file for that instance is <b>/etc/tor/instances/</b><i>instance_name</i><b>/torrc</b>. Logs go to syslog by default.</p>
<p>To start this new service, use <b>systemctl start tor@</b><i>instance_name</i>. Stopping, restarting, and reloading the config works accordingly. Stopping/Starting/.. the <b>tor</b> service should affect all instances. The &quot;main&quot; instance which lives in /var/lib/tor and has /etc/tor/torrc as its configuration file is known to systemd as <b>tor@default</b>.</p>
<p>There currently is no <b>tor-instance-remove</b> script. To remove an instance, delete the user and its homedirectory once you are convinced there are no files or processes on your system still owned by that user. Then also remove the corresponding directory tree in /etc/tor/instances.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tor/">tor</a></b>(1)</p> <h2>AUTHORS</h2> <pre>Peter Palfrader</pre> <h2>AUTHOR</h2>
<p><b>Peter Palfrader</b></p>
<p>Author.</p>
