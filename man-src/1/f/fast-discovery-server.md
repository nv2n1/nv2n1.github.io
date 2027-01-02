---
title: "fast-discovery-server(1)"
name: "fast-discovery-server"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fast-discovery-server/"
description: "fast-discovery-server – centralized broker for DDS service discovery"
---

<p>fast-discovery-server – centralized broker for DDS service discovery</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fast-discovery-server</code></td> <td><b>-i</b> <b><i>ID</i></b> [<i>options</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>eProsima Fast DDS, as a Data Distribution Service (DDS) middleware implementation, offers the feature of dynamically discovering communication entities within a network. The DDS standard defines a Simple Discovery Protocol (SDP) to accomplish such a task, sharing the participants information using well known multicast addresses and ports. While this method has the advantage of out-of-the-box participant discovery, it has the disadvantage of scalability, since the number of exchanged packets increases exponentially as new participants are added to the system. Furthermore, it requires multicasting capabilities, which may not work reliably (such as for the case of WiFi communication [1]), or may not even be present at all. Therefore, eProsima Fast DDS implements the Discovery Server (DS) protocol, which is a new discovery mechanism based on a centralized communications model. In this, a core participant, referred to as a Server, handles all the information exchanged between participants on the network.</p>
<p><b>fast-discovery-server</b> accepts the following arguments:</p>
<dl> 
<dt><b>-i</b> <b><i>ID</i></b></dt> 
 
<dt><b>--server-id</b> <b><i>ID</i></b></dt> 
<dd>This is a mandatory argument for the unique server identifier. Specifies the zero based server position in the <b>ROS_DISCOVERY_SERVER</b> variable.</dd> 
<dt><b>-l</b> <b><i>IP</i></b></dt> 
 
<dt><b>--ip-address</b> <b><i>IP</i></b></dt> 
<dd>Server interface on which to listen to the clients. Defaults to any (0.0.0.0).</dd> 
<dt><b>-p</b> <b><i>PORT</i></b></dt> 
 
<dt><b>--port</b> <b><i>PORT</i></b></dt> 
<dd>UDP port on which to listen to the clients. Defaults to 11811</dd> 
<dt><b>-b</b>, <b>--backup</b></dt> 
<dd>Creates a server with a backup file associated</dd>
</dl> <h2>AUTHOR</h2>
<p>eProsima FastDDS is developed by Proyectos y Sistemas de Mantenimiento SL. This manual page was written for the Debian distribution by <a href="mailto:timo@gaussglocke.de">Timo Röhling</a>, and may be used without restriction.</p>
