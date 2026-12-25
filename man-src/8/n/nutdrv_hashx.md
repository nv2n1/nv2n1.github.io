---
title: "nutdrv_hashx(8)"
name: "nutdrv_hashx"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nutdrv_hashx/"
description: "nutdrv_hashx – Driver for #* protocol serial based UPS equipment"
---

<p>nutdrv_hashx – Driver for #* protocol serial based UPS equipment</p> <h2>SYNOPSIS</h2>
<p>nutdrv_hashx -h</p><p>nutdrv_hashx -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the nutdrv_hashx driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>The protocol originates from Cyber Energy that apparently developed the protocol for their UPS and it was used then by various other vendors (that in some cases they just re-brand the Cyber Energy products).</p>
<p>The <b>nutdrv_hashx</b> driver is expected to work with various UPSes from <i>Ablerex</i>, <i>Atlantis Land</i>, <i>Epyc</i>, <i>Infosec</i>, <i>ION</i>, <i>PowerWalker</i>, <i>Right Power Technology</i>, <i>Salicru</i>, <i>UPS Solutions</i> and various others.</p>
<p>Long story short: if your UPS came with a software called <i>PowerMaster+</i> (or the older <i>PowerMaster</i> and <i>PowerGuide</i>), chances are high that it works with this driver.</p>
<p>Only devices with a serial interface are supported.</p> <h2>KNOWN ISSUES AND BUGS</h2>
<p>The driver has only been tested with a single line-interactive device (Atlantis Land A03-S1200) so far, thus the protocol reverse engineering has been currently limited to what such device supports.</p>
<p>Thus the lack of these features:</p>

<p>•Specific support for PDU or ATS devices.</p>

<p>•Detection of the UPS type (line-interactive / online).</p>

<p>•Detection of max/min voltage ratings.</p>

<p>•Detection of load banks.</p>

<p>•Detection of Extended battery modules.</p>

<p>•Detection of Over voltage state.</p>

<p>•Detection of Under voltage state.</p>

<p>•Detection of Frequency failure state.</p>

<p>•Detection of Wiring Fault state.</p>

<p>•Detection of lack of Neutral line connection.</p>

<p>•Detection of UPS generators.</p>

<p>•Detection of other Battery / UPS error states.</p>

<p>•Reading of actual Voltage, Frequency, Current, Power factor, Temperature values.</p>

<p>•Reading the status of the battery packs.</p>

<p>•Bypass modes usage and detection.</p>

<p>•USB Support (PM+ mentions being it supported, unsure if with the same protocol).</p>
<p>The driver shutdown function is not implemented (while it’s supported), so other arrangements must be made to turn off the UPS.</p> <h2>AUTHORS</h2>
<p>Marco Trevisan &lt;mail@3v1n0.net&gt;</p> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•PowerMaster+: https://www.powermonitor.software/</p>
