---
title: "enable_external_int(3)"
name: "enable_external_int"
section: "3"
letter: "e"
url: "/docs/linux/man/3-enable_external_int/"
description: "deprecated_items – <compat/deprecated.h>: Deprecated items"
---

<p>deprecated_items – &lt;compat/deprecated.h&gt;: Deprecated items</p> <h2>SYNOPSIS</h2>
<h3>Allowing specific system-wide interrupts</h3><p>In addition to globally enabling interrupts, each device's particular interrupt needs to be enabled separately if interrupts for this device are desired. While some devices maintain their interrupt enable bit inside the device's register set, external and timer interrupts have system-wide configuration registers.</p><p>Example:</p><pre><code>// Enable timer 1 overflow interrupts.
timer_enable_int(_BV(TOIE1));
// Do some work...
// Disable all timer interrupts.
timer_enable_int(0);</code></pre><p>Note</p><p>Be careful when you use these functions. If you already have a different interrupt enabled, you could inadvertantly disable it by enabling another intterupt.</p><pre><code>static void timer_enable_int (unsigned char ints)
#define enable_external_int(mask)
#define INTERRUPT(signame)
#define __INTR_ATTRS __used__</code></pre><h3>Obsolete IO macros</h3><p>Back in a time when AVR-GCC and AVR-LibC could not handle IO port access in the direct assignment form as they are handled now, all IO port access had to be done through specific macros that eventually resulted in inline assembly instructions performing the desired action.</p><p>These macros became obsolete, as reading and writing IO ports can be done by simply using the IO port name in an expression, and all bit manipulation (including those on IO ports) can be done using generic C bit manipulation operators.</p><pre><code>The macros in this group simulate the historical behaviour. While they are supposed to be applied to IO ports, the emulation actually uses standard C methods, so they could be applied to arbitrary memory locations as well.
#define inp(port)
#define outp(val, port)
#define inb(port)
#define outb(port, val)
#define sbi(port, bit)
#define cbi(port, bit)</code></pre><h2>Detailed Description</h2>
<p>This header file contains several items that used to be available in previous versions of this library, but have eventually been deprecated over time.</p>

<pre>#include &lt;compat/deprecated.h&gt; </pre>
<p>These items are supplied within that header file for backward compatibility reasons only, so old source code that has been written for previous library versions could easily be maintained until its end-of-life. Use of any of these items in new code is strongly discouraged.</p> <h2>Macro Definition Documentation</h2> <h3>#define cbi( port, bit)</h3>
<p><b>Value:</b></p>
<pre>(port) &amp;= ~(1 &lt;&lt; (bit))</pre>

<p><b>Deprecated</b></p>  <p>Clear bit in IO port port.</p> <h3>#define enable_external_int( mask)</h3>
<p><b>Value:</b></p>
<pre>(__EICR = mask)</pre>

<p><b>Deprecated</b></p>  <p>This macro gives access to the GIMSK register (or EIMSK register if using an AVR Mega device or GICR register for others). Although this macro is essentially the same as assigning to the register, it does adapt slightly to the type of device being used. This macro is unavailable if none of the registers listed above are defined.</p> <h3>#define inb( port)</h3>
<p><b>Value:</b></p>
<pre>(port)</pre>

<p><b>Deprecated</b></p>  <p>Read a value from an IO port port.</p> <h3>#define inp( port)</h3>
<p><b>Value:</b></p>
<pre>(port)</pre>

<p><b>Deprecated</b></p>  <p>Read a value from an IO port port.</p> <h3>#define INTERRUPT( signame)</h3>
<p><b>Value:</b></p>
<pre>void signame (void) __attribute__ ((__interrupt__,__INTR_ATTRS));   \
void signame (void)</pre>

<p><b>Deprecated</b></p>  <p>Introduces an interrupt handler function that runs with global interrupts initially enabled. This allows interrupt handlers to be interrupted.</p>

<p>As this macro has been used by too many unsuspecting people in the past, it has been deprecated, and will be removed in a future version of the library. Users who want to legitimately re-enable interrupts in their interrupt handlers as quickly as possible are encouraged to explicitly declare their handlers as described <b>above</b>.</p> <h3>#define outb( port, val)</h3>
<p><b>Value:</b></p>
<pre>(port) = (val)</pre>

<p><b>Deprecated</b></p>  <p>Write val to IO port port.</p> <h3>#define outp( val, port)</h3>
<p><b>Value:</b></p>
<pre>(port) = (val)</pre>

<p><b>Deprecated</b></p>  <p>Write val to IO port port.</p> <h3>#define sbi( port, bit)</h3>
<p><b>Value:</b></p>
<pre>(port) |= (1 &lt;&lt; (bit))</pre>

<p><b>Deprecated</b></p>  <p>Set bit in IO port port.</p> <h2>Function Documentation</h2> <h3>void timer_enable_int (unsigned char ints) [inline], [static]</h3>
<p><b>Deprecated</b></p>  <p>This function modifies the timsk register. The value you pass via ints is device specific.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
