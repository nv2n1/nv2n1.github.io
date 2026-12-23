---
title: "ip-stats(8)"
name: "ip-stats"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-stats/"
description: "ip-stats – manage and show interface statistics"
---

<p>ip-stats – manage and show interface statistics</p> <h2>SYNOPSIS</h2>
<p>ip stats { COMMAND | help }</p><p>ip stats show [ dev DEV ] [ group GROUP [ subgroup SUBGROUP [ suite SUITE ] ... ] ... ] ...</p><p>ip stats set dev DEV l3_stats { on | off }</p><h2>DESCRIPTION</h2>
<dl> 
<dt><b>ip stats set</b></dt> 
<dd>is used for toggling whether a certain HW statistics suite is collected on a given netdevice. The following statistics suites are supported:  <p><b>l3_stats</b> L3 stats reflect traffic that takes place in a HW device on an object that corresponds to the given software netdevice.</p>  </dd> 
<dt><b>ip stats show</b></dt> 
<dd>is used for showing stats on a given netdevice, or dumping statistics across all netdevices. By default, all stats are requested. It is possible to filter which stats are requested by using the <b>group</b> and <b>subgroup</b> keywords. <p>It is possible to specify several groups, or several subgroups for one group. When no subgroups are given for a group, all the subgroups are requested.</p> <p>The following groups are recognized:</p> <p><b>group link</b> - Link statistics. The same suite that &quot;ip -s link show&quot; shows.</p> <p><b>group offload</b> - A group that contains a number of HW-oriented statistics. See below for individual subgroups within this group.</p> <p><b>group xstats</b> - Extended statistics. A subgroup identifies the type of netdevice to show the statistics for.</p> <p><b>group xstats_slave</b> - Extended statistics for the slave of a netdevice of a given type. A subgroup identifies the type of master netdevice.</p> <p><b>group afstats</b> - A group for address-family specific netdevice statistics.</p>  </dd> 
<dt><b>group offload </b>subgroups:</dt> 
<dd><p><b>subgroup cpu_hit</b> - The <b>cpu_hit</b> statistics suite is useful on hardware netdevices. The <b>link</b> statistics on these devices reflect both the hardware- and software-datapath traffic. The <b>cpu_hit</b> statistics then only reflect software-datapath traffic.</p> <p><b>subgroup hw_stats_info</b> - This suite does not include traffic statistics, but rather communicates the state of other statistics. Through this subgroup, it is possible to discover whether a given statistic was enabled, and when it was, whether any device driver actually configured its device to collect these statistics. For example, <b>l3_stats</b> was enabled in the following case, but no driver has installed it:</p> <p># ip stats show dev swp1 group offload subgroup hw_stats_info <br/> 56: swp1: group offload subgroup hw_stats_info <br/> l3_stats on used off</p> <p>After an L3 address is added to the netdevice, the counter will be installed:</p> <p># ip addr add dev swp1 192.0.2.1/28 <br/> # ip stats show dev swp1 group offload subgroup hw_stats_info <br/> 56: swp1: group offload subgroup hw_stats_info <br/> l3_stats on used on</p> <p><b>subgroup l3_stats</b> - These statistics reflect L3 traffic that takes place in HW on an object that corresponds to the netdevice. Note that this suite is disabled by default and needs to be first enabled through <b>ip stats set.</b></p> <p>For example:</p> <p># ip stats show dev swp2.200 group offload subgroup l3_stats <br/> 112: swp2.200: group offload subgroup l3_stats on used on <br/> RX: bytes packets errors dropped mcast <br/> 8900 72 2 0 3 <br/> TX: bytes packets errors dropped <br/> 7176 58 0 0</p> <p>Note how the l3_stats_info for the selected group is also part of the dump.</p>  </dd> 
<dt><b>group xstats </b>and<b> group xstats_slave </b>subgroups:</dt> 
<dd><p><b>subgroup bridge - Various statistics on bridges and their slaves.</b></p> <p><b>suite stp </b>- STP statistics <br/> <b>suite mcast </b>- IGMP / MLD statistics <br/> <b>suite vlan </b>- per-VLAN traffic statistics</p> <p><b>subgroup bond [<b> suite 802.3ad </b>]</b> - Statistics for LACP traffic on bond devices and their slaves.</p>  </dd> 
<dt><b>group afstats </b>subgroups:</dt> 
<dd><p><b>subgroup mpls</b> - Statistics for MPLS traffic seen on the netdevice. For example:</p> <p># ip stats show dev veth01 group afstats subgroup mpls <br/> 3: veth01: group afstats subgroup mpls <br/> RX: bytes packets errors dropped noroute <br/> 0 0 0 0 0 <br/> TX: bytes packets errors dropped <br/> 216 2 0 0</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p># ip stats set dev swp1 l3_stats on</p>
<p>Enables collection of L3 HW statistics on swp1.</p>

<p># ip stats show group offload</p>
<p>Shows all offload statistics on all netdevices.</p>

<p># ip stats show dev swp1 group link</p>
<p>Shows link statistics on the given netdevice.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-ip-link/">ip-link</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Manpage by Petr Machata.</p>
