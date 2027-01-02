---
title: "stops(1)"
name: "stops"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stops/"
description: "stops – Query Västtrafik to show the incoming vehicles on a stop"
---

<p>stops – Query Västtrafik to show the incoming vehicles on a stop</p>
 <h2>SYNOPSIS</h2>
<pre><code>stops
stops STOP</code></pre><h2>DESCRIPTION</h2>
<p>This command queries the online API provided by Västtrafik to list the incoming vehicles on the desired stop, and the amount of time before they arrive. <br/> The easier way to use it is to write the name of the stop as parameter. <br/> Alternatively, calling it without parameter will make it use an interactive mode, which can be used to show suggestions for the names. <br/> A ghost symbol is used to indicate that the trip is partially cancelled.</p> <h2>EXAMPLE</h2>
<p>stops stigbergs</p> <h2>SEE ALSO</h2>
<p><b>trip-vgr(1),vasttrafik-cli.conf(5)</b></p> <h2>WEB</h2>
<p><b>https://codeberg.org/ltworf/vasttrafik-cli</b></p>
 <h2>AUTHOR</h2>
<pre>Salvo &quot;LtWorf&quot; Tomaselli &lt;tiposchi@tiscali.it&gt;</pre>
