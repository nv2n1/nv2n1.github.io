---
title: "upnpc(1)"
name: "upnpc"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upnpc/"
description: "upnpc – miniupnpc library test client."
---

<p>upnpc – miniupnpc library test client.</p>

 <h2>SYNOPSIS</h2>
<p>Add port redirection: upnpc [options] -a ip port external_port protocol [duration]</p><p>Delete port redirection: upnpc [options] -d external_port protocol &lt;remote host&gt;</p><p>Get Connection status: upnpc [options] -s</p><p>List redirections: upnpc [options] -l</p><p>List redirections (using GetListOfPortMappings (for IGD:2 only): upnpc [options] -L</p><p>Add (any) port redirection allowing IGD to use alternative external_port (for IGD:2 only): upnpc [options] -n ip port external_port protocol [duration]</p><p>Delete range of port redirections (for IGD:2 only): upnpc [options] -N external_port_start external_port_end protocol [manage]</p><p>Add all redirections to the current host: upnpc [options] -r port1 [external_port1] protocol1 [port2 [external_port2] protocol2] [...]</p><p>Add Pinhole (for IGD:2 only): upnpc [options] -A remote_ip remote_port internal_ip internal_port protocol lease_time</p><p>Update Pinhole (for IGD:2 only): upnpc [options] -U uniqueID new_lease_time</p><p>Check if Pinhole is Working (for IGD:2 only): upnpc [options] -C uniqueID</p><p>Get Number of packets going through the rule (for IGD:2 only): upnpc [options] -K uniqueID</p><p>Delete Pinhole (for IGD:2 only): upnpc [options] -D uniqueID</p><p>Get Firewall status (for IGD:2 only): upnpc [options] -S</p><p>Get Outbound Pinhole Timeout (for IGD:2 only): upnpc [options] -G remote_ip remote_port internal_ip internal_port protocol</p><p>Get Presentation url upnpc [options] -P</p><h2>DESCRIPTION</h2>
<p><b>upnpc</b> is a sample program for <b>miniupnpc</b> library.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b><i> description</i></dt> 
<dd>set description for port mapping.  </dd> 
<dt><b>-6</b></dt> 
<dd>use ip v6 instead of ip v4.  </dd> 
<dt><b>-u</b><i> url</i></dt> 
<dd>bypass discovery process by providing the XML root description url.  </dd> 
<dt><b>-m</b><i> address/interface</i></dt> 
<dd>provide ip address (ip v4) or interface name (ip v4 or v6) to use for sending SSDP multicast packets.  </dd> 
<dt><b>-z</b><i> localport</i></dt> 
<dd>SSDP packets local (source) port (1024-65535).  </dd> 
<dt><b>-p</b><i> path</i></dt> 
<dd>use this path for MiniSSDPd socket.  </dd> 
<dt><b>-t</b><i> ttl</i></dt> 
<dd>set multicast TTL. Default value is 2.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>external-ip(1) upnp-listdevices(1) https://miniupnp.tuxfamily.org/</p>
