---
title: "trip-vgr(1)"
name: "trip-vgr"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trip-vgr/"
description: "trip-vgr – Query Västtrafik to show how to get somewhere"
---

<p>trip-vgr – Query Västtrafik to show how to get somewhere</p>
 <h2>SYNOPSIS</h2>
<pre><code>trip-vgr
trip-vgr SOURCE_STOP DESTINATION_STOP
trip-vgr SOURCE_STOP DESTINATION_STOP depart|arrive TIME</code></pre><h2>DESCRIPTION</h2>
<p>This command queries the online API provided by Västtrafik to indicate how to reach a certain destination. <br/> The easier way to use it is to write the names of the source and destination stops as parameters. <br/> Alternatively, calling it without parameters will make it use an interactive mode, which can be used to show suggestions for the names, and insert a precise departure time. <br/> A ghost symbol is used to indicate that the trip is partially cancelled.</p> <h2>EXAMPLE</h2>
<p>trip-vgr brunnspar stigbergs <br/> trip-vgr brunnsparken angered depart 15:41 <br/> trip-vgr brunnsparken angered arrive 15:41</p> <h2>SEE ALSO</h2>
<p><b>stops(1),vasttrafik-cli.conf(5)</b></p> <h2>WEB</h2>
<p><b>https://codeberg.org/ltworf/vasttrafik-cli</b></p>
 <h2>AUTHOR</h2>
<pre>Salvo &quot;LtWorf&quot; Tomaselli &lt;tiposchi@tiscali.it&gt;</pre>
