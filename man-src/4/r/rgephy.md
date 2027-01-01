---
title: "rgephy(4)"
name: "rgephy"
section: "4"
letter: "r"
url: "/docs/linux/man/4-rgephy/"
description: "rgephy – RealTek RTL8168/8169/8110/8211 series 10/100/1000 Gigabit Ethernet PHY driver"
---

<p><code>rgephy</code> – RealTek RTL8168/8169/8110/8211 series 10/100/1000 Gigabit Ethernet PHY driver</p> <h2>SYNOPSIS</h2>
<p>To compile all available PHY drivers into the kernel, place the following line in your kernel configuration file:</p><p>device miibus</p><p>Alternatively, to selectively compile this driver into the kernel, place the following lines in your kernel configuration file instead:</p><p>device mii device rgephy</p><h2>DESCRIPTION</h2>
<p>The <code>rgephy</code> driver supports the RealTek RTL8168, RTL8169, RTL8110 and RTL8211 series integrated 10/100/1000 Gigabit Ethernet PHYs.</p>
<p>In order to get a list of media types and options supported by a specific instance of the <code>rgephy</code> driver, run <code>ifconfig -m</code> on the instance of its parent MAC driver.</p>
<p>Additionally, the <code>rgephy</code> driver supports the following special media option:</p>
<dl> 
<dt><code>flag0</code></dt> 
<dd>When manually setting media type and options via <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), the <code>rgephy</code> driver by default also triggers an autonegotiation advertising the selected media. This is done in order to work around hardware issues in certain scenarios. It is believed that this behavior does not cause harm in general but in fact can have an adverse effect in edge cases. In order to manually set the media type and options without also triggering an autonegotiation, the <code>rgephy</code> driver allows to turn this behavior off via the <code>flag0</code> media option.</dd>
</dl>
<p>Note that this special media option will not show up in the output of <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), even when set.</p> <h2>EXAMPLES</h2>
<p>Manually set 100BASE-TX full-duplex without also triggering an autonegotiation:</p>

<p><code>ifconfig re0 media 100baseTX mediaopt full-duplex,flag0</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-intro/">intro</a>(4), miibus(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
