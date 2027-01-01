---
title: "_crc_ibutton_update(3)"
name: "_crc_ibutton_update"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_crc_ibutton_update/"
description: "util_crc – <util/crc16.h>: CRC Computations"
---

<p>util_crc – &lt;util/crc16.h&gt;: CRC Computations</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>static uint16_t _crc16_update (uint16_t __crc, uint8_t __data)
static uint16_t _crc_xmodem_update (uint16_t __crc, uint8_t __data)
static uint16_t _crc_ccitt_update (uint16_t __crc, uint8_t __data)
static uint8_t _crc_ibutton_update (uint8_t __crc, uint8_t __data)
static uint8_t _crc8_ccitt_update (uint8_t __crc, uint8_t __data)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;util/crc16.h&gt;
</pre>
<p>This header file provides a optimized inline functions for calculating cyclic redundancy checks (CRC) using common polynomials.</p>

<p><b>References:</b></p>  <p><b></b></p>

<p>See the Dallas Semiconductor app note 27 for 8051 assembler example and general CRC optimization suggestions. The table on the last page of the app note is the key to understanding these implementations.</p>

<p><b></b></p>

<p>Jack Crenshaw's &quot;Implementing CRCs&quot; article in the January 1992 isue of <i>Embedded</i> <i>Systems</i> <i>Programming</i>. This may be difficult to find, but it explains CRC's in very clear and concise terms. Well worth the effort to obtain a copy.</p>

<p>A typical application would look like:</p>

<pre>// Dallas iButton test vector.
uint8_t serno[] = { 0x02, 0x1c, 0xb8, 0x01, 0, 0, 0, 0xa2 };
int
checkcrc (void)
{
    uint8_t crc = 0, i;
    for (i = 0; i &lt; sizeof serno / sizeof serno[0]; i++)
        crc = _crc_ibutton_update (crc, serno[i]);
    return crc; // must be 0
}</pre> <h2>Function Documentation</h2> <h3><b>uint16_t</b> _crc16_update (<b>uint16_t</b> __crc, <b>uint8_t</b> __data) [inline], [static]</h3>
<p>Optimized CRC-16 calculation.</p>

<p>Polynomial: x16 + x15 + x2 + 1 (0xa001) <br/> Initial value: 0xffff</p>

<p>This CRC is normally used in disk-drive controllers.</p>

<p>The following is the equivalent functionality written in C.</p>

<pre>uint16_t
crc16_update (uint16_t crc, uint8_t a)
{
    crc ^= a;
    for (int i = 0; i &lt; 8; ++i)
    {
        if (crc &amp; 1)
            crc = (crc &gt;&gt; 1) ^ 0xA001;
        else
            crc = crc &gt;&gt; 1;
    }
    return crc;
}</pre> <h3><b>uint8_t</b> _crc8_ccitt_update (<b>uint8_t</b> __crc, <b>uint8_t</b> __data) [inline], [static]</h3>
<p>Optimized CRC-8-CCITT calculation.</p>

<p>Polynomial: x8 + x2 + x + 1 (0xE0)</p>

<p>For use with simple CRC-8 <br/> Initial value: 0x0</p>

<p>For use with CRC-8-ROHC <br/> Initial value: 0xff <br/> Reference: http://tools.ietf.org/html/rfc3095#section-5.9.1</p>

<p>For use with CRC-8-ATM/ITU <br/> Initial value: 0xff <br/> Final XOR value: 0x55 <br/> Reference: http://www.itu.int/rec/T-REC-I.432.1-199902-I/en</p>

<p>The C equivalent has been originally written by Dave Hylands. Assembly code is based on _crc_ibutton_update optimization.</p>

<p>The following is the equivalent functionality written in C.</p>

<pre>uint8_t
_crc8_ccitt_update (uint8_t inCrc, uint8_t inData)
{
    uint8_t data = inCrc ^ inData;
    for (int i = 0; i &lt; 8; i++)
    {
        if ((data &amp; 0x80) != 0)
        {
            data &lt;&lt;= 1;
            data ^= 0x07;
        }
        else
        {
            data &lt;&lt;= 1;
        }
    }
    return data;
}</pre> <h3><b>uint16_t</b> _crc_ccitt_update (<b>uint16_t</b> __crc, <b>uint8_t</b> __data) [inline], [static]</h3>
<p>Optimized CRC-CCITT calculation.</p>

<p>Polynomial: x16 + x12 + x5 + 1 (0x8408) <br/> Initial value: 0xffff</p>

<p>This is the CRC used by PPP and IrDA.</p>

<p>See RFC1171 (PPP protocol) and IrDA IrLAP 1.1</p>

<p><b>Note</b></p>
<p>Although the CCITT polynomial is the same as that used by the Xmodem protocol, they are quite different. The difference is in how the bits are shifted through the alorgithm. Xmodem shifts the MSB of the CRC and the input first, while CCITT shifts the LSB of the CRC and the input first.</p>
<p>The following is the equivalent functionality written in C.</p>

<pre>uint16_t
crc_ccitt_update (uint16_t crc, uint8_t data)
{
    data ^= lo8 (crc);
    data ^= data &lt;&lt; 4;
    return ((((uint16_t)data &lt;&lt; 8) | hi8 (crc)) ^ (uint8_t)(data &gt;&gt; 4)
            ^ ((uint16_t)data &lt;&lt; 3));
}</pre> <h3><b>uint8_t</b> _crc_ibutton_update (<b>uint8_t</b> __crc, <b>uint8_t</b> __data) [inline], [static]</h3>
<p>Optimized Dallas (now Maxim) iButton 8-bit CRC calculation.</p>

<p>Polynomial: x8 + x5 + x4 + 1 (0x8C) <br/> Initial value: 0x0</p>

<p>See http://www.maxim-ic.com/appnotes.cfm/appnote_number/27</p>

<p>The following is the equivalent functionality written in C.</p>

<pre>uint8_t
_crc_ibutton_update (uint8_t crc, uint8_t data)
{
    crc = crc ^ data;
    for (uint8_t i = 0; i &lt; 8; i++)
    {
        if (crc &amp; 0x01)
            crc = (crc &gt;&gt; 1) ^ 0x8C;
        else
            crc &gt;&gt;= 1;
    }
    return crc;
}</pre> <h3><b>uint16_t</b> _crc_xmodem_update (<b>uint16_t</b> __crc, <b>uint8_t</b> __data) [inline], [static]</h3>
<p>Optimized CRC-XMODEM calculation.</p>

<p>Polynomial: x16 + x12 + x5 + 1 (0x1021) <br/> Initial value: 0x0</p>

<p>This is the CRC used by the Xmodem-CRC protocol.</p>

<p>The following is the equivalent functionality written in C.</p>

<pre>uint16_t
crc_xmodem_update (uint16_t crc, uint8_t data)
{
    crc = crc ^ ((uint16_t)data &lt;&lt; 8);
    for (int i = 0; i &lt; 8; i++)
    {
        if (crc &amp; 0x8000)
            crc = (crc &lt;&lt; 1) ^ 0x1021;
        else
            crc &lt;&lt;= 1;
    }
    return crc;
}</pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
