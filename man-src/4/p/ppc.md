---
title: "ppc(4)"
name: "ppc"
section: "4"
letter: "p"
url: "/docs/linux/man/4-ppc/"
description: "ppc – Parallel Port Chipset driver"
---

<p><code>ppc</code> – Parallel Port Chipset driver</p> <h2>SYNOPSIS</h2>
<p>device ppc</p><p>In /boot/device.hints: hint.ppc.0.at="isa" hint.ppc.0.irq="7"</p><p>For one or more PPBUS busses: device ppbus</p><h2>DESCRIPTION</h2>
<p>The <code>ppc</code> driver provides low level support to various parallel port chipsets for the ppbus(4) system.</p>
<p>During the probe phase, <code>ppc</code> detects parallel port chipsets and initializes private data according to their operating mode: COMPATIBLE, NIBBLE, PS/2, EPP, ECP and other mixed modes. If a mode is provided at startup through the <var>flags</var> variable of the boot interface, the operating mode of the chipset is forced according to <var>flags</var> and the hardware supported modes.</p>
<p>During the attach phase, <code>ppc</code> allocates a ppbus structure, initializes it and calls the ppbus attach function.</p> <h3>Supported flags</h3>
<ul> <li>bits 0-3: chipset forced mode(s) <pre>PPB_COMPATIBLE  0x0     /* Centronics compatible mode */
PPB_NIBBLE      0x1     /* reverse 4 bit mode */
PPB_PS2         0x2     /* PS/2 byte mode */
PPB_EPP         0x4     /* EPP mode, 32 bit */
PPB_ECP         0x8     /* ECP mode */</pre> <p>And any mixed values.</p> </li> <li>bit 4: EPP protocol (0 EPP 1.9, 1 EPP 1.7)</li> <li>bit 5: activate IRQ (1 IRQ disabled, 0 IRQ enabled)</li> <li>bit 6: disable chipset specific detection</li> <li>bit 7: disable FIFO detection</li>
</ul> <h3>Supported chipsets</h3>
<p>Some parallel port chipsets are explicitly supported: detection and initialisation code has been written according to their datasheets.</p>
<ul> <li>SMC FDC37C665GT and FDC37C666GT chipsets</li> <li>Natsemi PC873xx-family (PC87332 and PC87306)</li> <li>Winbond W83877xx-family (W83877F and W83877AF)</li> <li>SMC-like chipsets with mixed modes (see ppbus(4))</li>
</ul> <h3>Adding support to a new chipset</h3>
<p>You may want to add support for the newest chipset your motherboard was sold with. For the ISA bus, just retrieve the specs of the chipset and write the corresponding <code>ppc_mychipset_detect</code>(<var></var>) function. Then add an entry to the general purpose <code>ppc_detect</code>(<var></var>) function.</p>
<p>Your <code>ppc_mychipset_detect</code>(<var></var>) function should ensure that if the mode field of the <var>flags</var> boot variable is not null, then the operating mode is forced to the given mode and no other mode is available and ppb-&gt;ppb_avm field contains the available modes of the chipset.</p> <h2>SEE ALSO</h2>
<p>ppbus(4), ppi(4), device.hints(5)</p> <h2>HISTORY</h2>
<p>The <code>ppc</code> manual page first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nicolas Souchu.</p> <h2>BUGS</h2>
<p>The chipset detection process may corrupt your chipset configuration. You may disable chipset specific detection by using the above flags.</p>
