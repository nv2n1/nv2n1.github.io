---
title: "ip-mptcp(8)"
name: "ip-mptcp"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-mptcp/"
description: "ip-mptcp – MPTCP path manager configuration"
---

<p>ip-mptcp – MPTCP path manager configuration</p> <h2>SYNOPSIS</h2>
<p>ip [ OPTIONS ] mptcp { endpoint | limits | help }</p><p>ip mptcp endpoint add IFADDR [ port PORT ] [ dev IFNAME ] [ id ID ] [ FLAG-LIST ]</p><p>ip mptcp endpoint delete id ID [ IFADDR ]</p><p>ip mptcp endpoint change [ id ID ] [ IFADDR ] [ port PORT ] CHANGE-OPT</p><p>ip mptcp endpoint show [ id ID ]</p><p>ip mptcp endpoint flush</p><p>FLAG-LIST := [ FLAG-LIST ] FLAG</p><p>FLAG := [ signal | subflow | laminar | backup | fullmesh ]</p><p>CHANGE-OPT := [ backup | nobackup | fullmesh | nofullmesh ]</p><p>ip mptcp limits set [ subflow SUBFLOW_NR ] [ add_addr_accepted ADD_ADDR_ACCEPTED_NR ]</p><p>ip mptcp limits show</p><p>ip mptcp monitor</p><h2>DESCRIPTION</h2>
<p>MPTCP is a transport protocol built on top of TCP that allows TCP connections to use multiple paths to maximize resource usage and increase redundancy. The ip-mptcp sub-commands allow configuring several aspects of the MPTCP path manager, which is in charge of subflows creation:</p>

<p>The <b>endpoint</b> object specifies the IP addresses that will be used and/or announced for additional subflows:</p>

<table> <tr> <td>ip mptcp endpoint add</td> <td>add new MPTCP endpoint</td> </tr> <tr> <td>ip mptcp endpoint delete</td> <td>delete existing MPTCP endpoint</td> </tr> <tr> <td>ip mptcp endpoint show</td> <td>get existing MPTCP endpoint</td> </tr> <tr> <td>ip mptcp endpoint flush</td> <td>flush all existing MPTCP endpoints</td> </tr>
</table>

<dl> 
<dt><i>IFADDR</i></dt> 
<dd>An IPv4 or IPv6 address. When used with the <b>delete id</b> operation, an <b>IFADDR</b> is only included when the <b>ID</b> is 0.  </dd> 
<dt><i>PORT</i></dt> 
<dd>When a port number is specified, incoming MPTCP subflows for already established MPTCP sockets will be accepted on the specified port, regardless the original listener port accepting the first MPTCP subflow and/or this peer being actually on the client side. This option has to be used in combination with the <b>signal</b> flag.  </dd> 
<dt><i>IFNAME</i></dt> 
<dd>is the network interface name attached to the endpoint. It is important to specify this device name linked to the address to make sure the system knows how to route packets from the specified IP address to the correct network interface. Without this, it might be required to add IP rules and routes to have the expected behavior.  </dd> 
<dt><i>ID</i></dt> 
<dd>is a unique numeric identifier, between 0 and 255, for the given endpoint. It is not possible to add endpoints with ID 0, because this special ID is reserved for the initial subflow. For rules linked to the initial subflow, the path-manager will look at endpoints matching the same address, and port if set, ignoring the ID.  </dd> 
<dt><b>signal</b></dt> 
<dd>The endpoint will be announced/signalled to each peer via an MPTCP ADD_ADDR sub-option. Typically, a server would be responsible for this. Upon reception of an ADD_ADDR sub-option, the other peer, typically the client side, can try to create additional subflows, see <b>ADD_ADDR_ACCEPTED_NR.</b>  </dd> 
<dt><b>subflow</b></dt> 
<dd>If additional subflow creation is allowed by the MPTCP limits, the MPTCP path manager will try to create an additional subflow using this endpoint as the source address after the MPTCP connection is established. A client would typically do this.  </dd> 
<dt><b>laminar</b></dt> 
<dd>The endpoint will be used to create new subflows from the associated address to additional addresses announced by the other peer. This will be done if allowed by the MPTCP limits, and if the associated address is not already being used by another subflow from the same MPTCP connection. Note that the <b>fullmesh</b> flag takes precedence over the <b>laminar</b> one. Without any of these two flags, the path-manager will create new subflows to additional addresses announced by the other peer by selecting the source address from the routing tables, which is harder to configure if the announced address is not known in advance.  </dd> 
<dt><b>backup</b></dt> 
<dd>If this is a <b>subflow</b> endpoint, the subflows created using this endpoint will have the backup flag set during the connection process. This flag instructs the remote peer to only send data on a given subflow when all non-backup subflows are unavailable. When using the default packet scheduler with a 'backup' endpoint, outgoing data from the local peer is also affected: packets will only be sent from this endpoint when all non-backup subflows are unavailable.  </dd> 
<dt><b>fullmesh</b></dt> 
<dd>If this is a <b>subflow</b> endpoint and additional subflow creation is allowed by the MPTCP limits, the MPTCP path manager will try to create an additional subflow for each known peer address, using this endpoint as the source address. This will occur after the MPTCP connection is established. If the peer did not announce any additional addresses using the MPTCP ADD_ADDR sub-option, this will behave the same as a plain <b>subflow</b> endpoint. When the peer does announce addresses, each received ADD_ADDR sub-option will trigger creation of an additional subflow to generate a full mesh topology. This <b>fullmesh</b> flag should always be used in combination with the <b>subflow</b> one to be useful, except for the address used by the initial subflow, where <b>subflow</b> is then optional.  </dd> 
<dt><b>implicit</b></dt> 
<dd>In some scenarios, an MPTCP <b>subflow</b> can use a local address mapped by an implicit endpoint created by the in-kernel path manager. Once set, the implicit flag cannot be removed, but other flags can be added to the endpoint. Implicit endpoints cannot be created from user-space.   </dd>
</dl>
<p>The <b>limits</b> object specifies the constraints for subflow creations:</p>

<table> <tr> <td>ip mptcp limits show</td> <td>get current MPTCP subflow creation limits</td> </tr> <tr> <td>ip mptcp limits set</td> <td>change the MPTCP subflow creation limits</td> </tr>
</table>

<dl> 
<dt><i>SUBFLOW_NR</i></dt> 
<dd>specifies the maximum number of additional subflows allowed for each MPTCP connection. Additional subflows can be created due to: incoming accepted ADD_ADDR sub-option, local <b>subflow</b> endpoints, additional subflows started by the peer.  </dd> 
<dt><i>ADD_ADDR_ACCEPTED_NR</i></dt> 
<dd>specifies the maximum number of incoming ADD_ADDR sub-options accepted for each MPTCP connection. After receiving the specified number of ADD_ADDR sub-options, any other incoming one will be ignored for the MPTCP connection lifetime. When an ADD_ADDR sub-option is accepted and there are no local <i>fullmesh</i> endpoints, the MPTCP path manager will try to create a new subflow using the address in the ADD_ADDR sub-option as the destination address and a source address determined using local routing resolution When <i>fullmesh</i> endpoints are available, the MPTCP path manager will try to create new subflows using each <i>fullmesh</i> endpoint as a source address and the peer's ADD_ADDR address as the destination. In both cases the <i>SUBFLOW_NR</i> limit is enforced.   </dd>
</dl>
<p><b>monitor</b> displays creation and deletion of MPTCP connections as well as addition or removal of remote addresses and subflows.</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Paolo Abeni &lt;pabeni@redhat.com&gt;</p>
