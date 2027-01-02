---
title: "rplay.servers(5)"
name: "rplay-servers"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rplay-servers/"
description: "rplay.servers – rplay servers database"
---

<p>rplay.servers – rplay servers database</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/local/etc/rplay.servers</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rplay.servers</i> file contains a list of hosts that <i>rplayd</i> will contact to obtain sound files that are not available locally. Servers are contacted sequentially; best servers should be listed first. Each line is of the form:</p>
<dl> 
 
<dd>hostname[:port]</dd>
</dl>
<p>where</p>
<dl> 
<dt><b>hostname</b></dt> 
<dd>is the name of a remote host or a host's IP address.</dd> 
<dt><b>port</b></dt> 
<dd>is an optional field containing the port to connect to. Port 5556 is used when the port is not specified.</dd>
</dl> <h2>EXAMPLE</h2>
<p>bozo.sdsu.edu <br/> 130.191.224.88 <br/> bozo.nowhere.com <br/> soundhost.foo.com:9999</p> <h2>FILES</h2>
<p><b>/usr/local/etc/rplay.servers</b></p> <h2>SEE ALSO</h2>
<p><b>rplayd</b>(8)</p>
