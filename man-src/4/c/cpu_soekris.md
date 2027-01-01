---
title: "CPU_SOEKRIS(4)"
name: "cpu_soekris"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cpu_soekris/"
description: "CPU_ELAN – AMD Elan 520 CPU support"
---

<p><code>CPU_ELAN</code> – AMD Elan 520 CPU support</p> <h2>SYNOPSIS</h2>
<p>options CPU_ELAN options CPU_ELAN_PPS options CPU_ELAN_XTAL</p><ul> <li><var>machdep.elan_gpio_config</var></li> <li><var>machdep.elan_freq</var></li>
</ul><p>options CPU_SOEKRIS</p><h2>DESCRIPTION</h2>
<p>The <code>options CPU_ELAN</code> enables support for the AMD Elan 520 CPU.</p>
<p>A device /dev/elan-mmcr exports the MMCR register bank to userland using <a href="/docs/linux/man/2-mmap/">mmap</a>(2).</p>
<p>The i8254 timer will be adjusted to the slightly unorthodox frequency 1189161 Hz (32768 * 45 * 25 / 31) employed by the Elan.</p>
<p>A timecounter named “<code>ELAN</code>” is implemented using the general purpose timer 2, but it will not be usable unless HZ is configured at 150 or higher. This timecounter is much better than the “<code>i8254</code>” timecounter and should be used at all times.</p>
<p>The <var>machdep.elan_gpio_config</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable enables configuration of the GPIO pins of the CPU. The string must be exactly 32 characters long. A ‘<code>-</code>’ means the GPIO is unavailable. A ‘<code>l</code>’ (lower-case ell) configures a led(4) device (active low). A ‘<code>L</code>’ configures a led(4) device (active high). A ‘<code>.</code>’ means no configuration for this GPIO. These led(4) devices will be named /dev/led/gpio%d. For meaning of ‘<code>P</code>’, ‘<code>e</code>’ and ‘<code>E</code>’, see under <code>options CPU_ELAN_PPS</code>.</p>
<p>The <code>options CPU_ELAN_XTAL</code> and the <var>machdep.elan_freq</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable can be used to set the CPU clock crystal frequency in Hz. The default is 33333333 Hz.</p>
<p>The <code>options CPU_ELAN_PPS</code> enables precision timestamping using the RFC2783 PPS-API via the /dev/elan-mmcr device. The resolution will be approximately 125 nsec and the precision ± 125 nsec. (For 125 nsec read “4 / CPU clock crystal frequency”.)</p>
<p>The input signal must be connected to the TMR1IN pin and a GPIO pin. The GPIO pin must be configured with a ‘<code>P</code>’ in <var>machdep.elan_gpio_config</var>.</p>
<p>In addition, one GPIO pin can be configured with either ‘<code>e</code>’ (active low) or ‘<code>E</code>’ (active high) to become a “echo” output of the input signal. Please notice that this signal is not suitable for calibration.</p>
<p>If the <code>options CPU_SOEKRIS</code> is given, the support will additionally be tailored to the Soekris Engineering 45xx series of embedded computers. The “error” led will be configured (as /dev/led/error) and the GPIO pins which are not available will be disabled.</p> <h2>SEE ALSO</h2>
<p>led(4), timecounters(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>CPU_ELAN</code> code first appeared in FreeBSD 4.7.</p> <h2>AUTHORS</h2>
<p>Poul-Henning Kamp &lt;<a href="mailto:phk@FreeBSD.org">phk@FreeBSD.org</a>&gt;</p>
