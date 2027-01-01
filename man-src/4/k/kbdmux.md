---
title: "kbdmux(4)"
name: "kbdmux"
section: "4"
letter: "k"
url: "/docs/linux/man/4-kbdmux/"
description: "kbdmux – keyboard multiplexer"
---

<p><code>kbdmux</code> – keyboard multiplexer</p> <h2>SYNOPSIS</h2>
<p>device kbdmux</p><p>In /boot/device.hints: hint.kbdmux.0.disabled="1"</p><h2>DESCRIPTION</h2>
<p>The <code>kbdmux</code> keyboard driver provides support for basic keyboard multiplexing. It is built around the idea of a “super keyboard”. The <code>kbdmux</code> driver acts as a master keyboard consuming input from all slave keyboards attached to it.</p>
<p>Slave keyboards can be attached to or detached from the <code>kbdmux</code> keyboard driver with the kbdcontrol(1) utility.</p> <h2>SEE ALSO</h2>
<p>kbdcontrol(1), atkbd(4), syscons(4), ukbd(4), vt(4)</p> <h2>HISTORY</h2>
<p>The <code>kbdmux</code> module was implemented in FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>Maksim Yevmenkin &lt;<a href="mailto:m_evmenkin@yahoo.com">m_evmenkin@yahoo.com</a>&gt;</p> <h2>CAVEATS</h2>
<p>The <code>kbdmux</code> keyboard driver switches all slave keyboards into <code>K_RAW</code> mode. Thus all slave keyboards attached to the <code>kbdmux</code> keyboard share the same state. The <code>kbdmux</code> keyboard is logically equivalent to one keyboard with lots of duplicated keys.</p>
