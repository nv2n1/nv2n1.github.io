---
title: "proc_interrupts(5)"
name: "proc_interrupts"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_interrupts/"
description: "/proc/interrupts – number of interrupts"
---

<p>/proc/interrupts – number of interrupts</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/interrupts</i></dt> 
<dd>This is used to record the number of interrupts per CPU per IO device. Since Linux 2.6.24, for the i386 and x86-64 architectures, at least, this also includes interrupts internal to the system (that is, not associated with a device as such), such as NMI (nonmaskable interrupt), LOC (local timer interrupt), and for SMP systems, TLB (TLB flush interrupt), RES (rescheduling interrupt), CAL (remote function call interrupt), and possibly others. Very easy to read formatting, done in ASCII.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
