---
title: "devlink-trap(8)"
name: "devlink-trap"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-trap/"
description: "devlink-trap – devlink trap configuration"
---

<p>devlink-trap – devlink trap configuration</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] trap { COMMAND | help }</p><p>OPTIONS := { -v[erbose] | -s[tatistics] }</p><p>devlink trap show [ DEV trap TRAP ]</p><p>devlink trap set DEV trap TRAP [ action { trap | drop | mirror } ]</p><p>devlink trap group show [ DEV group GROUP ]</p><p>devlink trap group set DEV group GROUP [ action { trap | drop | mirror } ] [ policer POLICER ] [ nopolicer ]</p><p>devlink trap policer set DEV policer POLICER [ rate RATE ] [ burst BURST ]</p><p>devlink trap help</p><h2>DESCRIPTION</h2> <h3>devlink trap show - display available packet traps and their attributes</h3>
<p><i>DEV</i> - specifies the devlink device from which to show packet traps. If this argument is omitted all packet traps of all devices are listed.</p>

<p><b>trap </b><i>TRAP</i> - specifies the packet trap. Only applicable if a devlink device is also specified.</p>
 <h3>devlink trap set - set attributes of a packet trap</h3>
<p><i>DEV</i> - specifies the devlink device the packet trap belongs to.</p>

<p><b>trap </b><i>TRAP</i> - specifies the packet trap.</p>

<dl> 
<dt><b>action</b> { <b>trap</b> | <b>drop</b> | <b>mirror</b> } </dt> 
<dd>packet trap action. <p><i>trap</i> - the sole copy of the packet is sent to the CPU.</p> <p><i>drop</i> - the packet is dropped by the underlying device and a copy is not sent to the CPU.</p> <p><i>mirror</i> - the packet is forwarded by the underlying device and a copy is sent to the CPU.</p>  </dd>
</dl> <h3>devlink trap group show - display available packet trap groups and their attributes</h3>
<p><i>DEV</i> - specifies the devlink device from which to show packet trap groups. If this argument is omitted all packet trap groups of all devices are listed.</p>

<p><b>group </b><i>GROUP</i> - specifies the packet trap group. Only applicable if a devlink device is also specified.</p>
 <h3>devlink trap group set - set attributes of a packet trap group</h3>
<p><i>DEV</i> - specifies the devlink device the packet trap group belongs to.</p>

<p><b>group </b><i>GROUP</i> - specifies the packet trap group.</p>

<dl> 
<dt><b>action</b> { <b>trap</b> | <b>drop</b> | <b>mirror</b> } </dt> 
<dd>packet trap action. The action is set for all the packet traps member in the trap group. The actions of non-drop traps cannot be changed and are thus skipped.  </dd> 
<dt><b>policer</b><i> POLICER</i></dt> 
<dd>packet trap policer. The policer to bind to the packet trap group. A value of &quot;0&quot; will unbind the currently bound policer.  </dd> 
<dt><b>nopolicer</b></dt> 
<dd>Unbind packet trap policer from the packet trap group.  </dd>
</dl> <h3>devlink trap policer set - set attributes of packet trap policer</h3>
<p><i>DEV</i> - specifies the devlink device the packet trap policer belongs to.</p>

<p><b>policer </b><i>POLICER</i> - specifies the packet trap policer.</p>

<p><b>rate</b><i> RATE </i> - packet trap policer rate in packets per second.</p>

<p><b>burst</b><i> BURST </i> - packet trap policer burst size in packets.</p>
 <h2>EXAMPLES</h2>
<p>devlink trap show</p>
<p>List available packet traps.</p>
<p>devlink trap group show</p>
<p>List available packet trap groups.</p>
<p>devlink -vs trap show pci/0000:01:00.0 trap source_mac_is_multicast</p>
<p>Show attributes and statistics of a specific packet trap.</p>
<p>devlink -s trap group show pci/0000:01:00.0 group l2_drops</p>
<p>Show attributes and statistics of a specific packet trap group.</p>
<p>devlink trap set pci/0000:01:00.0 trap source_mac_is_multicast action trap</p>
<p>Set the action of a specific packet trap to 'trap'.</p>
<p>devlink trap policer show</p>
<p>List available packet trap policers.</p>
<p>devlink -s trap policer show pci/0000:01:00.0 policer 1</p>
<p>Show attributes and statistics of a specific packet trap policer.</p>
<p>devlink trap policer set pci/0000:01:00.0 policer 1 rate 1000 burst 128</p>
<p>Set the rate and burst size of a specific packet trap policer.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-dev/">devlink-dev</a></b>(8), <b><a href="/docs/linux/man/8-devlink-monitor/">devlink-monitor</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Ido Schimmel &lt;idosch@mellanox.com&gt;</p>
