---
title: "dpms(4)"
name: "dpms"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dpms/"
description: "dpms – VESA BIOS DPMS driver"
---

<p><code>dpms</code> – VESA BIOS DPMS driver</p> <h2>SYNOPSIS</h2>
<pre><code>device dpms</code></pre><h2>DESCRIPTION</h2>
<p>The <code>dpms</code> driver uses the VESA BIOS to manage an external display during suspend and resume. When the machine suspends, the <code>dpms</code> driver turns the external display off. When the machine resumes, it restores the display to its state when the driver was first loaded.</p> <h2>SEE ALSO</h2>
<p>acpi_video(4)</p> <h2>BUGS</h2>
<p>The VESA BIOS DPMS calls do not provide any way to identify a particular display or adapter to manipulate. As a result, this driver may have unexpected results on systems with multiple displays and/or adapters.</p>
