---
title: "avr_signature(3)"
name: "avr_signature"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avr_signature/"
description: "avr_signature – <avr/signature.h>: Signature Support"
---

<p>avr_signature – &lt;avr/signature.h&gt;: Signature Support</p>  <h2>Detailed Description</h2>
<p><b>Introduction</b></p>  <p>The &lt;<b>avr/signature.h</b>&gt; header file allows the user to automatically and easily include the device's signature data in a special section of the final linked ELF file.</p>

<p>This value can then be used by programming software to compare the on-device signature with the signature recorded in the ELF file to look for a match before programming the device.</p>

<p><b>API Usage Example</b></p>  <p>Usage is very simple; just include the header file:</p>

<pre>#include &lt;avr/signature.h&gt;</pre>
<p>This will declare a constant unsigned char array and it is initialized with the three signature bytes, MSB first, that are defined in the device I/O header file. This array is then placed in the .signature section in the resulting linked ELF file.</p>

<p>The three signature bytes that are used to initialize the array are these defined macros in the device I/O header file, from MSB to LSB: SIGNATURE_2, SIGNATURE_1, SIGNATURE_0.</p>

<p>This header file should only be included once in an application.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
