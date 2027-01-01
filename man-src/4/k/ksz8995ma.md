---
title: "ksz8995ma(4)"
name: "ksz8995ma"
section: "4"
letter: "k"
url: "/docs/linux/man/4-ksz8995ma/"
description: "ksz8995ma – driver for Micrel KSZ8995MA fast ethernet switch chip"
---

<p><code>ksz8995ma</code> – driver for Micrel KSZ8995MA fast ethernet switch chip</p> <h2>SYNOPSIS</h2>
<p>device spibus device etherswitch device ksz8995ma</p><p>hint.ksz8995ma.0.at="spibus0"</p><h2>DESCRIPTION</h2>
<p>The <code>ksz8995ma</code> device driver provides a management interface to Micrel KSZ8995MA fast ethernet switch chip. This driver use spi interface. KSZ8995 series have many vertion but only support MA/FQ version.</p>
<p>This driver support is port and dot1q vlan. dot1q support port base tag/untag.</p> <h2>EXAMPLES</h2>
<p>Configure dot1q vlan by etherswitchcfg command.</p>

<p><code># etherswitchcfg config vlan_mode dot1q</code></p>
<p>Configure port 5 is tagging port.</p>

<p><code># etherswitchcfg port5 addtag</code></p> <h2>SEE ALSO</h2>
<p>etherswitch(4), etherswitchcfg(8)</p> <h2>HISTORY</h2>
<p>The <code>ksz8995ma</code> device driver first appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>ksz8995ma</code> driver was written by Hiroki Mori</p>
