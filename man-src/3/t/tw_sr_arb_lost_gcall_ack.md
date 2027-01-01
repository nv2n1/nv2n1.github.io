---
title: "TW_SR_ARB_LOST_GCALL_ACK(3)"
name: "tw_sr_arb_lost_gcall_ack"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tw_sr_arb_lost_gcall_ack/"
description: "util_twi – <util/twi.h>: TWI bit mask definitions"
---

<p>util_twi – &lt;util/twi.h&gt;: TWI bit mask definitions</p> <h2>SYNOPSIS</h2>
<h3>TWSR values</h3><pre><code>Mnemonics:
TW_MT_xxx - master transmitter
TW_MR_xxx - master receiver
TW_ST_xxx - slave transmitter
TW_SR_xxx - slave receiver
#define TW_START 0x08
#define TW_REP_START 0x10
#define TW_MT_SLA_ACK 0x18
#define TW_MT_SLA_NACK 0x20
#define TW_MT_DATA_ACK 0x28
#define TW_MT_DATA_NACK 0x30
#define TW_MT_ARB_LOST 0x38
#define TW_MR_ARB_LOST 0x38
#define TW_MR_SLA_ACK 0x40
#define TW_MR_SLA_NACK 0x48
#define TW_MR_DATA_ACK 0x50
#define TW_MR_DATA_NACK 0x58
#define TW_ST_SLA_ACK 0xA8
#define TW_ST_ARB_LOST_SLA_ACK 0xB0
#define TW_ST_DATA_ACK 0xB8
#define TW_ST_DATA_NACK 0xC0
#define TW_ST_LAST_DATA 0xC8
#define TW_SR_SLA_ACK 0x60
#define TW_SR_ARB_LOST_SLA_ACK 0x68
#define TW_SR_GCALL_ACK 0x70
#define TW_SR_ARB_LOST_GCALL_ACK 0x78
#define TW_SR_DATA_ACK 0x80
#define TW_SR_DATA_NACK 0x88
#define TW_SR_GCALL_DATA_ACK 0x90
#define TW_SR_GCALL_DATA_NACK 0x98
#define TW_SR_STOP 0xA0
#define TW_NO_INFO 0xF8
#define TW_BUS_ERROR 0x00
#define TW_STATUS_MASK
#define TW_STATUS (TWSR &amp; TW_STATUS_MASK)</code></pre><h3>R/~W bit in SLA+R/W address field.</h3><pre><code>#define TW_READ 1
#define TW_WRITE 0</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;util/twi.h&gt; 
</pre>
<p>This header file contains bit mask definitions for use with the AVR TWI interface.</p> <h2>Macro Definition Documentation</h2> <h3>#define TW_BUS_ERROR 0x00</h3>
<p>illegal start or stop condition</p> <h3>#define TW_MR_ARB_LOST 0x38</h3>
<p>arbitration lost in SLA+R or NACK</p> <h3>#define TW_MR_DATA_ACK 0x50</h3>
<p>data received, ACK returned</p> <h3>#define TW_MR_DATA_NACK 0x58</h3>
<p>data received, NACK returned</p> <h3>#define TW_MR_SLA_ACK 0x40</h3>
<p>SLA+R transmitted, ACK received</p> <h3>#define TW_MR_SLA_NACK 0x48</h3>
<p>SLA+R transmitted, NACK received</p> <h3>#define TW_MT_ARB_LOST 0x38</h3>
<p>arbitration lost in SLA+W or data</p> <h3>#define TW_MT_DATA_ACK 0x28</h3>
<p>data transmitted, ACK received</p> <h3>#define TW_MT_DATA_NACK 0x30</h3>
<p>data transmitted, NACK received</p> <h3>#define TW_MT_SLA_ACK 0x18</h3>
<p>SLA+W transmitted, ACK received</p> <h3>#define TW_MT_SLA_NACK 0x20</h3>
<p>SLA+W transmitted, NACK received</p> <h3>#define TW_NO_INFO 0xF8</h3>
<p>no state information available</p> <h3>#define TW_READ 1</h3>
<p>SLA+R address</p> <h3>#define TW_REP_START 0x10</h3>
<p>repeated start condition transmitted</p> <h3>#define TW_SR_ARB_LOST_GCALL_ACK 0x78</h3>
<p>arbitration lost in SLA+RW, general call received, ACK returned</p> <h3>#define TW_SR_ARB_LOST_SLA_ACK 0x68</h3>
<p>arbitration lost in SLA+RW, SLA+W received, ACK returned</p> <h3>#define TW_SR_DATA_ACK 0x80</h3>
<p>data received, ACK returned</p> <h3>#define TW_SR_DATA_NACK 0x88</h3>
<p>data received, NACK returned</p> <h3>#define TW_SR_GCALL_ACK 0x70</h3>
<p>general call received, ACK returned</p> <h3>#define TW_SR_GCALL_DATA_ACK 0x90</h3>
<p>general call data received, ACK returned</p> <h3>#define TW_SR_GCALL_DATA_NACK 0x98</h3>
<p>general call data received, NACK returned</p> <h3>#define TW_SR_SLA_ACK 0x60</h3>
<p>SLA+W received, ACK returned</p> <h3>#define TW_SR_STOP 0xA0</h3>
<p>stop or repeated start condition received while selected</p> <h3>#define TW_ST_ARB_LOST_SLA_ACK 0xB0</h3>
<p>arbitration lost in SLA+RW, SLA+R received, ACK returned</p> <h3>#define TW_ST_DATA_ACK 0xB8</h3>
<p>data transmitted, ACK received</p> <h3>#define TW_ST_DATA_NACK 0xC0</h3>
<p>data transmitted, NACK received</p> <h3>#define TW_ST_LAST_DATA 0xC8</h3>
<p>last data byte transmitted, ACK received</p> <h3>#define TW_ST_SLA_ACK 0xA8</h3>
<p>SLA+R received, ACK returned</p> <h3>#define TW_START 0x08</h3>
<p>start condition transmitted</p> <h3>#define TW_STATUS (TWSR &amp; <b>TW_STATUS_MASK</b>)</h3>
<p>TWSR, masked by TW_STATUS_MASK</p> <h3>#define TW_STATUS_MASK</h3>
<p><b>Value:</b></p>
<pre>                (_BV(TWS7)|_BV(TWS6)|_BV(TWS5)|_BV(TWS4)|\
                _BV(TWS3))</pre>

<p>The lower 3 bits of TWSR are reserved on the ATmega163. The 2 LSB carry the prescaler bits on the newer ATmegas.</p> <h3>#define TW_WRITE 0</h3>
<p>SLA+W address</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
