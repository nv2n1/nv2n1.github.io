---
title: "altera_jtag_uart(4)"
name: "altera_jtag_uart"
section: "4"
letter: "a"
url: "/docs/linux/man/4-altera_jtag_uart/"
description: "altera_jtag_uart – driver for the Altera JTAG UART Core"
---

<p><code>altera_jtag_uart</code> – driver for the Altera JTAG UART Core</p> <h2>SYNOPSIS</h2>
<p>device altera_jtag_uart</p><p>In /boot/device.hints: hint.altera_jtag_uart.0.at="nexus0" hint.altera_jtag_uart.0.maddr=0x7f000000 hint.altera_jtag_uart.0.msize=0x40 hint.altera_jtag_uart.0.irq=0 hint.altera_jtag_uart.1.at="nexus0" hint.altera_jtag_uart.1.maddr=0x7f001000 hint.altera_jtag_uart.1.msize=0x40</p><h2>DESCRIPTION</h2>
<p>The <code>altera_jtag_uart</code> device driver provides support for the Altera JTAG UART core, which allows multiple UART-like streams to be carried over JTAG. <code>altera_jtag_uart</code> allows JTAG UART streams to be attached to both the low-level console interface, used for direct kernel input and output, and the <a href="/docs/linux/man/4-tty/">tty</a>(4) layer, to be used with ttys(5) and <a href="/docs/linux/man/1-login/">login</a>(1). Sequential Altera JTAG UART devices will appear as <code>ttyu0</code>, <code>ttyu1</code>, etc.</p> <h2>HARDWARE</h2>
<p>Altera JTAG UART devices can be connected to using Altera's nios2-terminal program, with the instance selected using the <code>--instance</code> argument on the management host. <code>altera_jtag_uart</code> supports JTAG UART cores with or without interrupt lines connected; if the <code>irq</code> portion of the device.hints entry is omitted, the driver will poll rather than configure interrupts.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-login/">login</a>(1), <a href="/docs/linux/man/4-tty/">tty</a>(4), ttys(5)</p>
<p><cite>Altera Embedded Peripherals IP User Guide, <i>Altera Corporation</i>, <a href="http://www.altera.com/literature/ug/ug_embedded_ip.pdf">http://www.altera.com/literature/ug/ug_embedded_ip.pdf</a>, June 2011.</cite></p> <h2>HISTORY</h2>
<p>The <code>altera_jtag_uart</code> device driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>altera_jtag_uart</code> device driver and this manual page were developed by SRI International and the University of Cambridge Computer Laboratory under DARPA/AFRL contract (FA8750-10-C-0237) (“CTSRD”), as part of the DARPA CRASH research programme. This device driver was written by Robert N. M. Watson.</p> <h2>BUGS</h2>
<p><code>altera_jtag_uart</code> must dynamically poll to detect when JTAG is present, in order to disable flow control in the event that there is no receiving endpoint. Otherwise, the boot may hang waiting for the JTAG client to be attached, and user processes attached to JTAG UART devices might block indefinitely. However, there is no way to flush the output buffer once JTAG is detected to have disappeared; this means that a small amount of stale output data will remain in the output buffer, being displayed by <code>nios2-terminal</code> when it is connected. Loss of JTAG will not generate a hang-up event, as that is rarely the desired behaviour.</p>
<p><code>nios2-terminal</code> does not place the client-side TTY in raw mode, and so by default will not pass all control characters through to the UART.</p>
