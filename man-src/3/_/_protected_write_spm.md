---
title: "_PROTECTED_WRITE_SPM(3)"
name: "_protected_write_spm"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_protected_write_spm/"
description: "avr_io – <avr/io.h>: AVR device-specific IO definitions"
---

<p>avr_io – &lt;avr/io.h&gt;: AVR device-specific IO definitions</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define _PROTECTED_WRITE(reg, value)
#define _PROTECTED_WRITE_SPM(reg, value)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;avr/io.h&gt; 
</pre>
<p>This header file includes the apropriate IO definitions for the device that has been specified by the -mmcu= compiler command-line switch. This is done by diverting to the appropriate file &lt;avr/io<i>XXXX</i>.h&gt; which should never be included directly. Some register names common to all AVR devices are defined directly within &lt;avr/common.h&gt;, which is included in &lt;<b>avr/io.h</b>&gt;<b>, but most of the details come from the respective include file.</b></p>

<p>Note that this file always includes the following files:</p>

<pre>#include &lt;avr/sfr_defs.h&gt;
#include &lt;avr/portpins.h&gt;
#include &lt;avr/common.h&gt;
#include &lt;avr/version.h&gt;
</pre>
<p> <br/> See <b>&lt;avr/sfr_defs.h&gt;: Special function registers</b> for more details about that header file.</p>

<p>Included are definitions of the IO register set and their respective bit values as specified in the Atmel documentation. Note that inconsistencies in naming conventions, so even identical functions sometimes get different names on different devices.</p>

<p>Also included are the specific names useable for interrupt function definitions as documented <b>here</b>.</p>

<p>Finally, the following macros are defined:</p>

<ul> <li><b>RAMEND</b> <br/> The last on-chip RAM address.  </li> <li><b>XRAMEND</b> <br/> The last possible RAM location that is addressable. This is equal to RAMEND for devices that do not allow for external RAM. For devices that allow external RAM, this will be larger than RAMEND.  </li> <li><b>E2END</b> <br/> The last EEPROM address.  </li> <li><b>FLASHEND</b> <br/> The last byte address in the Flash program space.  </li> <li><b>SPM_PAGESIZE</b> <br/> For devices with bootloader support, the flash pagesize (in bytes) to be used for the SPM instruction.</li> <li><b>E2PAGESIZE</b> <br/> The size of the EEPROM page.</li>
</ul> <h2>Macro Definition Documentation</h2> <h3>#define _PROTECTED_WRITE( reg, value)</h3>
<p>Write value value to IO register reg that is protected through the Xmega configuration change protection (CCP) mechanism. This implements the timed sequence that is required for CCP.</p>

<p>Example to modify the CPU clock:</p>

<pre>#include &lt;avr/io.h&gt;
_PROTECTED_WRITE(CLK_PSCTRL, CLK_PSADIV0_bm);
_PROTECTED_WRITE(CLK_CTRL, CLK_SCLKSEL0_bm);
</pre> <h3>#define _PROTECTED_WRITE_SPM( reg, value)</h3>
<p>Write value value to register reg that is protected through the Xmega configuration change protection (CCP) key for self programming (SPM). This implements the timed sequence that is required for CCP.</p>

<p>Example to modify the CPU clock:</p>

<pre>#include &lt;avr/io.h&gt;
_PROTECTED_WRITE_SPM(NVMCTRL_CTRLA, NVMCTRL_CMD_PAGEERASEWRITE_gc);
</pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
