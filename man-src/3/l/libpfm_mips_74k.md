---
title: "libpfm_mips_74k(3)"
name: "libpfm_mips_74k"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_mips_74k/"
description: "libpfm_mips_74k – support for MIPS 74k processors"
---

<p>libpfm_mips_74k – support for MIPS 74k processors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: mips_74k
PMU desc: MIPS 74k</code></pre><h2>DESCRIPTION</h2>
<p>The library supports MIPS 74k processors in big or little endian modes.</p>
 <h2>ENCODINGS</h2>
<p>On this processor, what is measured by an event depends on the event code and on the counter it is programmed on. Usually the meaning of the event code changes between odd and even indexed counters. For instance, event code <b>0x2</b> means 'PREDICTED_JR31' when programmed on even-indexed counters and it means 'JR_31_MISPREDICTIONS' when programmed on odd-indexed counters. To correctly measure an event, one needs both the event encoding and a list of possible counters.</p>
<p>When pfm_get_os_event_encoding() is used with <b>PFM_OS_NONE</b> to return the raw PMU encoding, the library returns two values: the event encoding as per the architecture manual and a bitmask of valid counters to program it on. For instance, for 'JR_31_MISPREDICTIONS' The library returns codes[0] = 0x4a, codes[1]= 0xa (supported on counter 1, 3).</p>
<p>The encoding for a specific kernel interface may vary and is handled internally by the library.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on MIPS 74k.</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Measure at user level. This corresponds to <b>PFM_PLM3</b>. This is a boolean modifier.</dd> 
<dt><b>k</b></dt> 
<dd>Measure at kernel level. This corresponds to <b>PFM_PLM0</b>. This is a boolean modifier.</dd> 
<dt><b>e</b></dt> 
<dd>Measure at exception level. This corresponds to <b>PFM_PLM2</b>. This is a boolean modifier.</dd> 
<dt><b>s</b></dt> 
<dd>Measure at supervisor level. This corresponds to <b>PFM_PLM1</b>. This is a boolean modifier. <p>It should be noted that those modifiers are available for encoding as raw mode with <b>PFM_OS_NONE</b> but they may not all be present with specific kernel interfaces.</p>  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
