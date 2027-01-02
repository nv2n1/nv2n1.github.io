---
title: "smcr-linkgroup(8)"
name: "smcr-linkgroup"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smcr-linkgroup/"
description: "smcd-linkgroup – Print information about SMC-D link groups"
---

<p>smcd-linkgroup – Print information about SMC-D link groups</p>
<p>smcr-linkgroup - Print information about SMC-R link groups and links</p>
 <h2>SYNOPSIS</h2>
<p>smcd [ OPTIONS ] linkgroup { COMMAND | help }</p><p>smcd linkgroup [ show ] [ all | LG-ID ]</p><p>smcr [ OPTIONS ] linkgroup { COMMAND | help }</p><p>smcr linkgroup { show | link-show } [ all | LG-ID ] [ netdev NETDEV ] [ ibdev IBDEV ]</p><h2>DESCRIPTION</h2>
<p>The <b>smcd linkgroup</b> command displays SMC-D link groups and their properties. The <b>smcr linkgroup</b> command displays SMC-R link groups and links with their properties.</p>
 <h3>smcd,smcr linkgroup show</h3>
<p>inspect the link group properties</p>

<dl> 
<dt><b>all (default)</b></dt> 
<dd>Show all link groups.  </dd> 
<dt><i>LG-ID</i></dt> 
<dd>Show the link group with the ID <i>LG-ID</i>  </dd> 
<dt><b>netdev</b><i> NETDEV</i></dt> 
<dd><b>SMC-R</b> only: list the link groups for the specified network device.  </dd> 
<dt><b>ibdev</b><i> IBDEV</i></dt> 
<dd><b>SMC-R</b> only: list the link groups for the specified RoCE device.  </dd>
</dl> <h3>smcr linkgroup link-show</h3>
<p>SMC-R only: Inspect the link properties</p>

<dl> 
<dt><b>all (default)</b></dt> 
<dd>List all links of all link groups.  </dd> 
<dt><i>LG-ID</i></dt> 
<dd>Show links of the link group with the id. <i>LG-ID</i>  </dd> 
<dt><b>netdev</b><i> NETDEV</i></dt> 
<dd>List the links of the link groups for the specified network device.  </dd> 
<dt><b>ibdev</b><i> IBDEV</i></dt> 
<dd>List the links of the link groups for the specified RoCE device.  </dd>
</dl> <h2>OUTPUT</h2> <h3>LG-ID</h3>
<p>ID of the link group.</p> <h3>LG-Role</h3>
<p>Role of the link group.</p>
<dl> 
<dt><i>SERV</i></dt> 
<dd>The link group has a SERVER role.</dd> 
<dt><i>CLNT</i></dt> 
<dd>The link group has a CLIENT role.</dd>
</dl> <h3>LG-Type</h3>
<p>Type of the link group.</p>
<dl> 
<dt><i>NONE</i></dt> 
<dd>The link group has the initial type.</dd> 
<dt><i>SINGLE</i></dt> 
<dd>The link group has only a single link, i.e. the local and the peer system can offer one device port only for this link group, which means a link outage on either side cannot be recovered.</dd> 
<dt><i>SYM</i></dt> 
<dd>The link group has two symmetric links, i.e. the local and the peer system can offer two device ports for this link group, which means a link outage on either side can be recovered.</dd> 
<dt><i>ASYMP</i></dt> 
<dd>The link group has asymmetric links, i.e. the peer system can offer one device port only for this link group, which means a link outage on the peer side cannot be recovered.</dd> 
<dt><i>ASYML</i></dt> 
<dd>The link group has asymmetric links, i.e. the local system can offer one device port only for this link group, which means a link outage on the local side cannot be recovered.</dd>
</dl> <h3>VLAN</h3>
<p>The VLAN to which the link group belongs.</p> <h3>#Conns</h3>
<p>Number of connections(sockets) running on the link or link group.</p> <h3>PNET-ID</h3>
<p>PNET ID of the link group. Asterisk &quot;*&quot; means PNET ID is set by the user.</p> <h3>Net-Dev</h3>
<p>Network device name corresponding to the link.</p> <h3>Link-State</h3>
<p>The state of the link.</p>
<dl> 
<dt><i>LINK_UNUSED</i></dt> 
<dd>The link is not in use and in initial state.</dd> 
<dt><i>LINK_INACTIVE</i></dt> 
<dd>The link is inactive and will go away.</dd> 
<dt><i>LINK_ACTIVATING</i></dt> 
<dd>The link is being activated with the peer.</dd> 
<dt><i>LINK_ACTIVE</i></dt> 
<dd>The link is active and operates on an established link with the peer. Data is being exchanged via RDMA.</dd>
</dl> <h3>Link-UID</h3>
<p>Unique identifier of the link. This identifier consists of link group id and link id.</p> <h3>Peer-UID</h3>
<p>Unique identifier of the link on the peer side. This identifier consists of link group id and link id.</p> <h3>IB-Dev</h3>
<p>Name of the RoCE device used by the link.</p> <h3>IB-P</h3>
<p>Port of the RoCE device used by the link.</p> <h3>Local-GID</h3>
<p>GID of the RoCE port used by the link.</p> <h3>Peer-GID</h3>
<p>GID of the peer RoCE port used by the link.</p>
 <h2>EXAMPLES</h2>
<p>1. Show all SMC-D link groups: <br/> <b># smcd linkgroup show all</b> <br/>
</p>
<p>2. Show all SMC-D link groups with link group id 50: <br/> <b># smcd linkgroup show 50</b> <br/>
</p>
<p>3. Show all SMC-R links: <br/> <b># smcr linkgroup link-show all</b> <br/>
</p>
<p>4. Show all SMC-R links with link group ID 40: <br/> <b># smcr linkgroup link-show 40</b> <br/>
</p>
<p>5. Show all SMC-R links on RoCE device &quot;mlx4_0&quot;: <br/> <b># smcr linkgroup link-show ibdev mlx4_0</b> <br/>
</p>
<p>6. Show all SMC-R links on network device &quot;eth0&quot;: <br/> <b># smcr linkgroup link-show netdev eth0</b></p>
 <h2>SEE ALSO</h2>
<p><b>smcd</b>(8), <b>smcr</b>(8)</p>
