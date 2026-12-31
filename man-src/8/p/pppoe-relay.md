---
title: "pppoe-relay(8)"
name: "pppoe-relay"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppoe-relay/"
description: "pppoe-relay – user-space PPPoE relay agent."
---

<p>pppoe-relay – user-space PPPoE relay agent.</p> <h2>SYNOPSIS</h2>
<pre><code>pppoe-relay [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>pppoe-relay</b> is a user-space relay agent for PPPoE (Point-to-Point Protocol over Ethernet) for Linux. <b>pppoe-relay</b> works in concert with the <b>pppoe</b> client and <b>pppoe-server</b> server. See the OPERATION section later in this manual for details on how <b>pppoe-relay</b> works.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-S <i>interface</i></b></dt> 
<dd>Adds the Ethernet interface <i>interface</i> to the list of interfaces managed by <b>pppoe-relay</b>. Only PPPoE servers may be connected to this interface.  </dd> 
<dt><b>-C <i>interface</i></b></dt> 
<dd>Adds the Ethernet interface <i>interface</i> to the list of interfaces managed by <b>pppoe-relay</b>. Only PPPoE clients may be connected to this interface.  </dd> 
<dt><b>-B <i>interface</i></b></dt> 
<dd>Adds the Ethernet interface <i>interface</i> to the list of interfaces managed by <b>pppoe-relay</b>. Both PPPoE clients and servers may be connected to this interface.  </dd> 
<dt><b>-n <i>num</i></b></dt> 
<dd>Allows at most <i>num</i> concurrent PPPoE sessions. If not specified, the default is 5000. <i>num</i> can range from 1 to 65534.  </dd> 
<dt><b>-i <i>timeout</i></b></dt> 
<dd>Specifies the session idle timeout. If both peers in a session are idle for more than <i>timeout</i> seconds, the session is terminated. If <i>timeout</i> is specified as zero, sessions will never be terminated because of idleness. <p>Note that the idle-session expiry routine is never run more frequently than every 30 seconds, so the timeout is approximate. The default value for <i>timeout</i> is 600 seconds (10 minutes.)</p>  </dd> 
<dt><b>-F</b></dt> 
<dd>The <b>-F</b> option causes <b>pppoe-relay</b> <i>not</i> to fork into the background; instead, it remains in the foreground.  </dd> 
<dt><b>-h</b></dt> 
<dd>The <b>-h</b> option prints a brief usage message and exits.  </dd>
</dl> <h2>OPERATION</h2>
<p><b>pppoe-relay</b> listens for incoming PPPoE PADI frames on all interfaces specified with <b>-B</b> or <b>-C</b> options. When a PADI frame appears, <b>pppoe-relay</b> adds a Relay-Session-ID tag and broadcasts the PADI on all interfaces specified with <b>-B</b> or <b>-S</b> options (except the interface on which the frame arrived.)</p>
<p>Any PADO frames received are relayed back to the client which sent the PADI (assuming they contain valid Relay-Session-ID tags.) Likewise, PADR frames from clients are relayed back to the matching access concentrator.</p>
<p>When a PADS frame is received, <b>pppoe-relay</b> enters the two peers' MAC addresses and session-ID's into a hash table. (The session-ID seen by the access concentrator may be different from that seen by the client; <b>pppoe-relay</b> must renumber sessions to avoid the possibility of duplicate session-ID's.) Whenever either peer sends a session frame, <b>pppoe-relay</b> looks up the session entry in the hash table and relays the frame to the correct peer.</p>
<p>When a PADT frame is received, <b>pppoe-relay</b> relays it to the peer and deletes the session entry from its hash table.</p>
<p>If a client and server crash (or frames are lost), PADT frames may never be sent, and <b>pppoe-relay</b>'s hash table can fill up with stale sessions. Therefore, a session-cleaning routine runs periodically, and removes old sessions from the hash table. A session is considered &quot;old&quot; if no traffic has been seen within <i>timeout</i> seconds. When a session is deleted because of a timeout, a PADT frame is sent to each peer to make certain that they are aware the session has been killed.</p>
 <h2>EXAMPLE INVOCATIONS</h2>
<pre>pppoe-relay -C eth0 -S eth1</pre>
<p>The example above relays frames between PPPoE clients on the eth0 network and PPPoE servers on the eth1 network.</p>

<pre>pppoe-relay -B eth0 -B eth1</pre>
<p>This example is a transparent relay -- frames are relayed between any mix of clients and servers on the eth0 and eth1 networks.</p>

<pre>pppoe-relay -S eth0 -C eth1 -C eth2 -C eth3</pre>
<p>This example relays frames between servers on the eth0 network and clients on the eth1, eth2 and eth3 networks.</p>
 <h2>AUTHORS</h2>
<p><b>pppoe-relay</b> was written by Dianne Skoll &lt;dianne@skoll.ca&gt;.</p>
<p>The <b>pppoe</b> home page is <i>https://dianne.skoll.ca/projects/rp-pppoe/</i>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-pppd/">pppd</a>(8), <a href="/docs/linux/man/8-pppoe/">pppoe</a>(8), <a href="/docs/linux/man/8-pppoe-sniff/">pppoe-sniff</a>(8), <a href="/docs/linux/man/8-pppoe-server/">pppoe-server</a>(8)</p>
