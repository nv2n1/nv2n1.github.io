---
title: "ip-neighbour(8)"
name: "ip-neighbour"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-neighbour/"
description: "ip-neighbour – neighbour/arp tables management."
---

<p>ip-neighbour – neighbour/arp tables management.</p> <h2>SYNOPSIS</h2>
<p>ip [ OPTIONS ] neigh { COMMAND | help }</p><p>ip neigh { add | del | change | replace } { ADDR [ lladdr LLADDR ] [ nud STATE ] | proxy ADDR } [ dev DEV ] [ router ] [ use ] [ managed ] [ extern_learn ] [ extern_valid ]</p><p>ip neigh { show | flush } [ proxy ] [ to PREFIX ] [ dev DEV ] [ nud STATE ] [ vrf NAME ] [ nomaster ]</p><p>ip neigh get ADDR dev DEV</p><p>STATE := { permanent | noarp | stale | reachable | none | incomplete | delay | probe | failed }</p><h2>DESCRIPTION</h2>
<p>The <b>ip neigh</b> command manipulates <i>neighbour</i> objects that establish bindings between protocol addresses and link layer addresses for hosts sharing the same link. Neighbour entries are organized into tables. The IPv4 neighbour table is also known by another name - the ARP table.</p>

<p>The corresponding commands display neighbour bindings and their properties, add new neighbour entries and delete old ones.</p>

<dl> 
<dt>ip neighbour add</dt> 
<dd>add a new neighbour entry</dd> 
<dt>ip neighbour change</dt> 
<dd>change an existing entry</dd> 
<dt>ip neighbour replace</dt> 
<dd>add a new entry or change an existing one</dd>
</dl> <p>These commands create new neighbour records or update existing ones.</p>

<dl> 
<dt><b>to</b><i> ADDRESS </i><b>(default)</b></dt> 
<dd>the protocol address of the neighbour. It is either an IPv4 or IPv6 address.  </dd> 
<dt><b>dev</b><i> NAME</i></dt> 
<dd>the interface to which this neighbour is attached.  </dd> 
<dt><b>proxy</b></dt> 
<dd>indicates whether we are proxying for this neighbour entry  </dd> 
<dt><b>router</b></dt> 
<dd>indicates whether neighbour is a router  </dd> 
<dt><b>use</b></dt> 
<dd>this neigh entry is in &quot;use&quot;. This option can be used to indicate to the kernel that a controller is using this dynamic entry. If the entry does not exist, the kernel will resolve it. If it exists, an attempt to refresh the neighbor entry will be triggered.  </dd> 
<dt><b>managed</b></dt> 
<dd>this neigh entry is &quot;managed&quot;. This option can be used to indicate to the kernel that a controller is using this dynamic entry. In contrast to &quot;use&quot;, if the entry does not exist, the kernel will resolve it and periodically attempt to auto-refresh the neighbor entry such that it remains in resolved state when possible.  </dd> 
<dt><b>extern_learn</b></dt> 
<dd>this neigh entry was learned externally. This option can be used to indicate to the kernel that this is a controller learnt dynamic entry. Kernel will not gc such an entry.  </dd> 
<dt><b>extern_valid</b></dt> 
<dd>this neigh entry was learned and determined to be valid externally. The kernel will not remove or invalidate the entry, but it can probe the entry and notify user space when the entry becomes reachable. The kernel will return the entry to stale state if it did not receive a confirmation after probing the entry.  </dd> 
<dt><b>lladdr</b><i> LLADDRESS</i></dt> 
<dd>the link layer address of the neighbour. <i>LLADDRESS</i> can also be <b>null</b>.  </dd> 
<dt><b>nud</b><i> STATE</i></dt> 
<dd>the state of the neighbour entry. <b>nud</b> is an abbreviation for 'Neighbour Unreachability Detection'. The state can take one of the following values:  </dd>
</dl> <dl> 
<dt><b>permanent</b></dt> 
<dd>the neighbour entry is valid forever and can be only be removed administratively.</dd> 
<dt><b>noarp</b></dt> 
<dd>the neighbour entry is valid. No attempts to validate this entry will be made but it can be removed when its lifetime expires.</dd> 
<dt><b>reachable</b></dt> 
<dd>the neighbour entry is valid until the reachability timeout expires.</dd> 
<dt><b>stale</b></dt> 
<dd>the neighbour entry is valid but suspicious. This option to <b>ip neigh</b> does not change the neighbour state if it was valid and the address is not changed by this command.</dd> 
<dt><b>none</b></dt> 
<dd>this is a pseudo state used when initially creating a neighbour entry or after trying to remove it before it becomes free to do so.</dd> 
<dt><b>incomplete</b></dt> 
<dd>the neighbour entry has not (yet) been validated/resolved.</dd> 
<dt><b>delay</b></dt> 
<dd>neighbor entry validation is currently delayed.</dd> 
<dt><b>probe</b></dt> 
<dd>neighbor is being probed.</dd> 
<dt><b>failed</b></dt> 
<dd>max number of probes exceeded without success, neighbor validation has ultimately failed.</dd>
</dl> 
<dl> 
<dt>ip neighbour delete</dt> 
<dd>delete a neighbour entry</dd>
</dl> <p>The arguments are the same as with <b>ip neigh add</b>, except that <b>lladdr</b> and <b>nud</b> are ignored.</p>

<p><b>Warning:</b> Attempts to delete or manually change a <b>noarp</b> entry created by the kernel may result in unpredictable behaviour. Particularly, the kernel may try to resolve this address even on a <b>NOARP</b> interface or if the address is multicast or broadcast.</p> 
<dl> 
<dt>ip neighbour show</dt> 
<dd>list neighbour entries</dd>
</dl> <dl> 
<dt><b>to</b><i> ADDRESS </i><b>(default)</b></dt> 
<dd>the prefix selecting the neighbours to list.  </dd> 
<dt><b>dev</b><i> NAME</i></dt> 
<dd>only list the neighbours attached to this device.  </dd> 
<dt><b>vrf</b><i> NAME</i></dt> 
<dd>only list the neighbours for given VRF.  </dd> 
<dt><b>nomaster</b></dt> 
<dd>only list neighbours attached to an interface with no master.  </dd> 
<dt><b>proxy</b></dt> 
<dd>list neighbour proxies.  </dd> 
<dt><b>unused</b></dt> 
<dd>only list neighbours which are not currently in use.  </dd> 
<dt><b>nud</b><i> STATE</i></dt> 
<dd>only list neighbour entries in this state. <i>NUD_STATE</i> takes values listed below or the special value <b>all</b> which means all states. This option may occur more than once. If this option is absent, <b>ip</b> lists all entries except for <b>none</b> and <b>noarp</b>.</dd>
</dl> 
<dl> 
<dt>ip neighbour flush</dt> 
<dd>flush neighbour entries</dd>
</dl>
<p>This command has the same arguments as <b>show.</b> The differences are that it does not run when no arguments are given, and that the default neighbour states to be flushed do not include <b>permanent</b> and <b>noarp</b>.</p>
<p>With the <b>-statistics</b> option, the command becomes verbose. It prints out the number of deleted neighbours and the number of rounds made to flush the neighbour table. If the option is given twice, <b>ip neigh flush</b> also dumps all the deleted neighbours.</p> 
<dl> 
<dt>ip neigh get</dt> 
<dd>lookup a neighbour entry to a destination given a device</dd>
</dl> 
<dl> 
<dt><b>proxy</b></dt> 
<dd>indicates whether we should lookup a proxy neighbour entry  </dd> 
<dt><b>to</b><i> ADDRESS </i><b>(default)</b></dt> 
<dd>the prefix selecting the neighbour to query.  </dd> 
<dt><b>dev</b><i> NAME</i></dt> 
<dd>get neighbour entry attached to this device.</dd>
</dl>  <h2>EXAMPLES</h2>
<p>ip neighbour</p>
<p>Shows the current neighbour table in kernel.</p>
<p>ip neigh flush dev eth0</p>
<p>Removes entries in the neighbour table on device eth0.</p>
<p>ip neigh get 10.0.1.10 dev eth0</p>
<p>Performs a neighbour lookup in the kernel and returns a neighbour entry.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Michail Litvak &lt;mci@owl.openwall.com&gt;</p>
