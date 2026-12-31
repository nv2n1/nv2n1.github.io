---

title: "getzones(1)"
name: "getzones"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getzones/"
description: "getzones – list AppleTalk zone names"
---

<p>getzones – list AppleTalk zone names</p> <h2>Synopsis</h2>
<pre><code>getzones [-g | -l | -m | -q network | -z zone] [-c Mac charset] [address]</code></pre><h2>Description</h2>
<p><i>Getzones</i> is used to obtain a list of AppleTalk zone names using the Zone Information Protocol (ZIP). It sends a GetZoneList request to an AppleTalk router. By default, it sends the request to the locally running <b><a href="/docs/linux/man/8-atalkd/">atalkd</a></b>(8).</p> <h2>Options</h2>
<p><b>-g</b></p> <p>Get the current default zone and the valid network range for the current network. This is accomplished by sending a ZIP GetNetInfo request. Note that only seed routers respond to GetNetInfo, so the usual idiom is to broadcast it.</p> <p><b>-l</b></p> <p>List the local zones; this is accomplished by sending a GetLocalZones request.</p> <p><b>-m</b></p> <p>List the name of the local zone only; this is accomplished by sending a ZIP GetMyZone request.</p> <p><b>-q</b></p> <p>List the zones available to a given network range. This is accomplished by sending a ZIP Query. Note that to query the zones available to an extended network, generally the first network number in the range must be used.</p> <p><b>-z</b></p> <p>Verifies whether <i>zone</i> is a valid zone for this network by sending a GetNetInfo. If <i>zone</i> is valid, exit with 0; if <i>zone</i> is not valid, exit with 2. Also prints the network configuration including, if the zone is invalid, the default zone to use instead of the one requested.</p> <p><b>-c</b></p> <p>Sets the Macintosh character set to use when interpreting zone names. If not specified, defaults to MacRoman.</p> <p><i>address</i></p> <p>Contact the AppleTalk router at <i>address.</i> <i>address</i> is parsed by <b><a href="/docs/linux/man/3-atalk_aton/">atalk_aton</a></b>(3).</p> <h2>Examples</h2>
<p>Show all zones on the AppleTalk internetwork:</p>
<dl> 
 
<dd> <pre>example$ getzones
Ethernet
LocalTalk
AirTalk
example$
</pre> </dd>
</dl>
<p>Get default zone and network configuration for current network from whichever router is seeding this network;</p>
<dl> 
 
<dd> <pre>example$ getzones -g 0.255
Network range: 3-10
Flags (0xa0): requested-zone-invalid only-one-zone
Requested zone: 
Zone multicast address: 09:00:07:00:00:a8
Default zone: Ethernet
example$
</pre> </dd>
</dl>
<p>Check whether OtherNet is a valid zone for the current network:</p>
<dl> 
 
<dd> <pre>example$ getzones -z Othernet 0.255 &gt;/dev/null || echo &quot;bad zone&quot;
bad zone
example$
</pre> </dd>
</dl> <h2>See Also</h2>
<p><a href="/docs/linux/man/3-atalk_aton/">atalk_aton</a>(3), <a href="/docs/linux/man/8-atalkd/">atalkd</a>(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
