---
title: "adm6996fc(4)"
name: "adm6996fc"
section: "4"
letter: "a"
url: "/docs/linux/man/4-adm6996fc/"
description: "adm6996fc – driver for Infineon ADM6996FC fast ethernet switch chip"
---

<p><code>adm6996fc</code> – driver for Infineon ADM6996FC fast ethernet switch chip</p> <h2>SYNOPSIS</h2>
<p>device mdio device etherswitch device adm6996fc</p><p>hint.adm6996fc.0.at="mdio0"</p><h2>DESCRIPTION</h2>
<p>The <code>adm6996fc</code> device driver provides a management interface to Infineon ADM6996FC fast ethernet switch chip. This driver use smi interface by ethernet interface.</p>
<p>This driver support is port and dot1q vlan. dot1q support port base tag/untag.</p> <h2>EXAMPLES</h2>
<p>Configure dot1q vlan by etherswitchcfg command.</p>

<p><code># etherswitchcfg config vlan_mode dot1q</code></p>
<p>Configure port 5 is tagging port.</p>

<p><code># etherswitchcfg port5 addtag</code></p> <h2>SEE ALSO</h2>
<p>etherswitch(4), etherswitchcfg(8)</p> <h2>HISTORY</h2>
<p>The <code>adm6996fc</code> device driver first appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>adm6996fc</code> driver was written by Hiroki Mori</p>
