---
title: "ath_hal(4)"
name: "ath_hal"
section: "4"
letter: "a"
url: "/docs/linux/man/4-ath_hal/"
description: "ath_hal – Atheros Hardware Access Layer (HAL)"
---

<p><code>ath_hal</code> – Atheros Hardware Access Layer (HAL)</p> <h2>SYNOPSIS</h2>
<pre><code>device ath_hal
options AH_SUPPORT_AR5416 or
device ath_ar5210
device ath_ar5211
device ath_ar5212
device ath_rf2413
device ath_rf2417
device ath_rf2425
device ath_rf5111
device ath_rf5112
device ath_rf5413
device ath_ar5416
device ath_ar9130
device ath_ar9160
device ath_ar9280
device ath_ar9285
device ath_ar9287
device ath_ar9300
options AH_SUPPORT_AR5416</code></pre><h2>DESCRIPTION</h2>
<p>The hal provides hardware support for wireless network adapters based on the Atheros AR5210, AR5211, AR5212, AR5213, AR2413, AR2417, AR2425, AR5413, AR5416, AR5418, AR5424, AR9160, AR9220, AR9280, AR9285, AR9287, AR9380, AR9390, AR9580, AR9590, AR9562 and QCA9565 chips (and companion RF/baseband parts). This code is part of the ath(4) driver but configured separately to allow fine-grained control over the set of chips supported. Selecting <code>ath_hal</code> enables support for all PCI and Cardbus devices. Note this includes AR5416, AR5418, AR9130, AR9160, AR9220, AR9280, AR9285 and AR9287 devices and must be accompanied by the AH_SUPPORT_AR5416 option to enable the extended hardware descriptor format used by AR5416 and later devices.</p>
<p>Some devices come in Cardbus/MiniPCI/PCI format. Others (for example AR2413, AR2427, AR5418, AR9280, AR9285, AR9287) come in PCIe, Mini-PCIe or ExpressCard format.</p>
<p>Historically this code has been released in a binary-only form and packaged as a separate module. With the release of source code for the hal this is no longer true and the code is tightly integrated with the driver.</p> <h2>HARDWARE</h2>
<p>The following cards are among those supported by the <code>ath_hal</code> module:</p>

<table> <tr> <td><i>Card</i></td> <td>Chip</td> <td>Bus</td> <td>Standard</td> </tr> <tr> <td>Aztech WL830PC</td> <td>AR5212</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>D-Link DWL-A650</td> <td>AR5210</td> <td>CardBus</td> <td>a</td> </tr> <tr> <td>D-Link DWL-AB650</td> <td>AR5211</td> <td>CardBus</td> <td>a/b</td> </tr> <tr> <td>D-Link DWL-A520</td> <td>AR5210</td> <td>PCI</td> <td>a</td> </tr> <tr> <td>D-Link DWL-AG520</td> <td>AR5212</td> <td>PCI</td> <td>a/b/g</td> </tr> <tr> <td>D-Link DWL-AG650</td> <td>AR5212</td> <td>CardBus</td> <td>a/b/g</td> </tr> <tr> <td>D-Link DWL-G520B</td> <td>AR5212</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>D-Link DWL-G650B</td> <td>AR5212</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>Elecom LD-WL54AG</td> <td>AR5212</td> <td>Cardbus</td> <td>a/b/g</td> </tr> <tr> <td>Elecom LD-WL54</td> <td>AR5211</td> <td>Cardbus</td> <td>a</td> </tr> <tr> <td>Fujitsu E5454</td> <td>AR5212</td> <td>Cardbus</td> <td>a/b/g</td> </tr> <tr> <td>Fujitsu FMV-JW481</td> <td>AR5212</td> <td>Cardbus</td> <td>a/b/g</td> </tr> <tr> <td>Fujitsu E5454</td> <td>AR5212</td> <td>Cardbus</td> <td>a/b/g</td> </tr> <tr> <td>HP NC4000</td> <td>AR5212</td> <td>PCI</td> <td>a/b/g</td> </tr> <tr> <td>I/O Data WN-AB</td> <td>AR5212</td> <td>CardBus</td> <td>a/b</td> </tr> <tr> <td>I/O Data WN-AG</td> <td>AR5212</td> <td>CardBus</td> <td>a/b/g</td> </tr> <tr> <td>I/O Data WN-A54</td> <td>AR5212</td> <td>CardBus</td> <td>a</td> </tr> <tr> <td>Linksys WMP55AG</td> <td>AR5212</td> <td>PCI</td> <td>a/b/g</td> </tr> <tr> <td>Linksys WPC51AB</td> <td>AR5211</td> <td>CardBus</td> <td>a/b</td> </tr> <tr> <td>Linksys WPC55AG</td> <td>AR5212</td> <td>CardBus</td> <td>a/b/g</td> </tr> <tr> <td>NEC PA-WL/54AG</td> <td>AR5212</td> <td>CardBus</td> <td>a/b/g</td> </tr> <tr> <td>Netgear WAG311</td> <td>AR5212</td> <td>PCI</td> <td>a/b/g</td> </tr> <tr> <td>Netgear WAB501</td> <td>AR5211</td> <td>CardBus</td> <td>a/b</td> </tr> <tr> <td>Netgear WAG511</td> <td>AR5212</td> <td>CardBus</td> <td>a/b/g</td> </tr> <tr> <td>Netgear WG311 (aka WG311v1)</td> <td>AR5212</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Netgear WG311v2</td> <td>AR5212</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Netgear WG311T</td> <td>AR5212</td> <td>PCI</td> <td>b/g</td> </tr> <tr> <td>Netgear WG511T</td> <td>AR5212</td> <td>CardBus</td> <td>b/g</td> </tr> <tr> <td>Orinoco 8480</td> <td>AR5212</td> <td>CardBus</td> <td>a/b/g</td> </tr> <tr> <td>Orinoco 8470WD</td> <td>AR5212</td> <td>CardBus</td> <td>a/b/g</td> </tr> <tr> <td>Proxim Skyline 4030</td> <td>AR5210</td> <td>CardBus</td> <td>a</td> </tr> <tr> <td>Proxim Skyline 4032</td> <td>AR5210</td> <td>PCI</td> <td>a</td> </tr> <tr> <td>Samsung SWL-5200N</td> <td>AR5212</td> <td>CardBus</td> <td>a/b/g</td> </tr> <tr> <td>SMC SMC2735W</td> <td>AR5210</td> <td>CardBus</td> <td>a</td> </tr> <tr> <td>Sony PCWA-C700</td> <td>AR5212</td> <td>Cardbus</td> <td>a/b</td> </tr> <tr> <td>Sony PCWA-C300S</td> <td>AR5212</td> <td>Cardbus</td> <td>b/g</td> </tr> <tr> <td>Sony PCWA-C500</td> <td>AR5210</td> <td>Cardbus</td> <td>a</td> </tr> <tr> <td>3Com 3CRPAG175</td> <td>AR5212</td> <td>CardBus</td> <td>a/b/g</td> </tr> <tr> <td>TP-LINK TL-WDN4800</td> <td>AR9380</td> <td>PCIe</td> <td>a/b/g/n</td> </tr>
</table> <h2>SEE ALSO</h2>
<p>ath(4)</p> <h2>HISTORY</h2>
<p>The <code>ath_hal</code> module first appeared in FreeBSD 5.2.</p> <h2>BUGS</h2>
<p>See ath(4) for known bugs.</p>
