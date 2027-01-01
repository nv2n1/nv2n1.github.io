---
title: "rc(4)"
name: "rc"
section: "4"
letter: "r"
url: "/docs/linux/man/4-rc/"
description: "rc – RISCom/8 multiport card"
---

<p><code>rc</code> – RISCom/8 multiport card</p> <h2>SYNOPSIS</h2>
<pre><code>device isa
device rc</code></pre><h2>DESCRIPTION</h2>
<p>The RISCom/8 is an eight port ISA RS-232C communications multiplexer with a built in RISC processor. It uses a block of sixteen I/O ports in the range 0x200 to 0x3f0 selectable by on-board switches or jumpers. The block must be aligned on a sixteen port boundary. The jumper-selectable hardware interrupt level may be set to be detected during system initialization using settings found in the /boot/device.hints file.</p>
<p>This driver is mostly based on the Cirrus Logic CL-CD180 driver.</p> <h2>HARDWARE</h2>
<p>The <code>rc</code> driver provides support for the SDL Communications RISCom/8 boards.</p> <h2>DIAGNOSTICS</h2>
<p>The following driver specific error messages may be reported:</p>
<dl> 
<dt>rc%d channel%d: interrupt-level buffer overflow</dt> 
<dd>An internal buffer overflow error has occurred on the listed channel. The <code>rc</code> driver will need to be reloaded to correct this.</dd> 
<dt>rc%d: Bad char chan %d</dt> 
<dd>The channel has obtained a bad set of characters.</dd> 
<dt>rc%d: Got extra chars chan %d</dt> 
<dd>The <code>rc</code> driver got more characters than expected on the channel shown.</dd> 
<dt>rc%d: data mismatch chan %d ptr %d (%d != %d)</dt> 
<dd>Data sent from channel <var>%d</var> to the rx buffer was different then expected.</dd> 
<dt>rc%d: channel %d command timeout, rc.c line: %d</dt> 
<dd>A command timeout has occurred on the channel, the src/sys/dev/rc/rc.c file can be consulted for more information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tty/">tty</a>(1), <a href="/docs/linux/man/3-ttyname/">ttyname</a>(3), sio(4), <a href="/docs/linux/man/4-tty/">tty</a>(4), device.hints(5), comcontrol(8), <a href="/docs/linux/man/8-getty/">getty</a>(8), mutex(9), splx(9)</p>
<p>http://www.sdlcomm.com</p> <h2>HISTORY</h2>
<p>The <code>rc</code> driver first appeared in FreeBSD 2.0.5. This manual page first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>rc</code> driver code still uses the spl(9) functions. These should be replaced by mutex(9) functions.</p>
<p>The various <code>ttyld_*</code>() functions should be documented.</p>
