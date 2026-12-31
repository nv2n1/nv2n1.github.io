---
title: "heartbeat(8)"
name: "heartbeat"
section: "8"
letter: "h"
url: "/docs/linux/man/8-heartbeat/"
description: "heartbeat – Heartbeat subsystem for High-Availability Linux"
---

<p>heartbeat – Heartbeat subsystem for High-Availability Linux</p> <h2>DESCRIPTION</h2>
<p>heartbeat is a basic heartbeat subsystem for Linux-HA. It will run scripts at initialisation, and when machines go up or down. This version will also perform IP address takeover using gratuitous ARPs. It works correctly for a 2-node configuration, and is extensible to larger configurations.</p>
<p>It implements the following kinds of heartbeats:</p>

<p>•UDP/IP v4 broadcast;</p>

<p>•UDP/IP v4/v6 multicast;</p>

<p>•UDP/IP v4/v6 unicast;</p>

<p>•Even such exotic protocols as TIPC or RDS.</p>

<p>•Bidirectional Serial Rings (&quot;raw&quot; serial ports) — this type is deprecated and should no longer be used;</p>

<p>•special &quot;ping&quot; heartbeats for routers, etc. — this type has been superseded by functionality in <b>pacemaker</b>() and should no longer be used.</p>
<p>Comprehensive documentation on heartbeat is available in the Heartbeat User's Guide. If this documentation is not installed on your system, it can be found at http://linux-ha.org/.</p> <h2>OPTIONS</h2>
<p>The following options are supported by heartbeat:</p>
<p><b>-d</b></p>
<p>Increment debugging level. Higher levels are more verbose.</p>
<p><b>-r</b></p>
<p>Reload heartbeat. This option is functionally identical to sending a running heartbeat process a HUP signal. If the configuration has not changed, then this option is essentially a no-op. If <b>ha.cf</b>(5) or <b>authkeys</b>(5) has changed, then heartbeat will re-read these files and update its configuration.</p><p>This option may not be used together with <b>-R</b>.</p> <p><b>-k</b></p>
<p>Kill (stop) heartbeat.</p>
<p><b>-s</b></p>
<p>Report heartbeat status.</p>
<p><b>-R</b></p>
<p>Heartbeat restart exec flag (internal use only). May not be used with <b>-r</b>.</p>
<p><b>-C</b></p>
<p>Heartbeat current resource state for restart (internal use only). Only valid with <b>-R</b>.</p>
<p><b>-V</b></p>
<p>Print out heartbeat version.</p>
<p>Note that most of these options are used for supporting the heartbeat init script, which provides the conventional start, stop, status and restart options (among others). It is recommended to use this rather than invoking the heartbeat command directly.</p> <h2>SEE ALSO</h2>
<p><b>ha.cf</b>(5), <b>authkeys</b>(5)</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>heartbeat</p>
<p><b>Lars Ellenberg</b> &lt;lars.ellenberg@linbit.com&gt;</p>
<p>Heartbeat Maintainer; code fixes; documentation updates</p>
<p><b>Juan Pedro Paredes Caballero</b> &lt;juampe@retemail.es&gt;</p>
<p>man page</p>
<p><b>Simon Horman</b> &lt;horms@verge.net.au&gt;</p>
<p>man page</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>
