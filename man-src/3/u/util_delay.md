---
title: "util_delay(3)"
name: "util_delay"
section: "3"
letter: "u"
url: "/docs/linux/man/3-util_delay/"
description: "util_delay – <util/delay.h>: Convenience functions for busy-wait delay loops"
---

<p>util_delay – &lt;util/delay.h&gt;: Convenience functions for busy-wait delay loops</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define F_CPU 1000000UL</code></pre><h3>Functions</h3><pre><code>static void _delay_ms (double __ms)
static void _delay_us (double __us)</code></pre><h2>Detailed Description</h2>
<pre>#define F_CPU 1000000UL  // 1 MHz
//#define F_CPU 14.7456e6
#include &lt;util/delay.h&gt;
</pre>
<p><b>Note</b></p>
<p>As an alternative method, it is possible to pass the F_CPU macro down to the compiler from the Makefile. Obviously, in that case, no #define statement should be used.</p>
<p>The functions in this header file are wrappers around the basic busy-wait functions from &lt;<b>util/delay_basic.h</b>&gt;<b>. They are meant as convenience functions where actual time values can be specified rather than a number of cycles to wait for. The idea behind is that compile-time constant expressions will be eliminated by compiler optimization so floating-point expressions can be used to calculate the number of delay cycles needed based on the CPU frequency passed by the macro F_CPU.</b></p>

<p><b>Note</b></p>
<p>In order for these functions to work as intended, compiler optimizations <i>must</i> be enabled, and the delay time <i>must</i> be an expression that is a known constant at compile-time. If these requirements are not met, the resulting delay will be much longer (and basically unpredictable), and applications that otherwise do not use floating-point calculations will experience severe code bloat by the floating-point library routines linked into the application.</p>
<p>The functions available allow the specification of microsecond, and millisecond delays directly, using the application-supplied macro F_CPU as the CPU clock frequency (in Hertz).</p> <h2>Macro Definition Documentation</h2> <h3>#define F_CPU 1000000UL</h3>
<p>CPU frequency in Hz. The macro F_CPU specifies the CPU frequency to be considered by the delay macros. This macro is normally supplied by the environment (e.g. from within a project header, or the project's Makefile). The value 1 MHz here is only provided as a &quot;vanilla&quot; fallback if no such user-provided definition could be found.</p>

<p>In terms of the delay functions, the CPU frequency can be given as a floating-point constant (e.g. 3.6864e6 for 3.6864 MHz). However, the macros in &lt;<b>util/setbaud.h</b>&gt; require it to be an integer value.</p> <h2>Function Documentation</h2> <h3>void _delay_ms (double __ms) [inline], [static]</h3>
<p>Perform a delay of __ms milliseconds, using <b>_delay_loop_2()</b>.</p>

<p>The macro <b>F_CPU</b> is supposed to be defined to a constant defining the CPU clock frequency (in Hertz).</p>

<p>The maximal possible delay is 262.14 ms / F_CPU in MHz.</p>

<p>When the user request delay which exceed the maximum possible one, <b>_delay_ms()</b> provides a decreased resolution functionality. In this mode <b>_delay_ms()</b> will work with a resolution of 1/10 ms, providing delays up to 6.5535 seconds (independent from CPU frequency). The user will not be informed about decreased resolution.</p>

<p>If the avr-gcc toolchain has __builtin_avr_delay_cycles() support, maximal possible delay is 4294967.295 ms/ F_CPU in MHz. For values greater than the maximal possible delay, overflow may result in no delay i.e., 0 ms.</p>

<p>Conversion of __ms into clock cycles may not always result in an integral value. By default, the clock cycles are rounded up to the next integer. This ensures that the user gets at least __ms microseconds of delay.</p>

<p>Alternatively, by defining the macro __DELAY_ROUND_DOWN__, or __DELAY_ROUND_CLOSEST__, before including this header file, the algorithm can be made to round down, or round to closest integer, respectively.</p>

<p><b>Note</b></p>
<p>The implementation of <b>_delay_ms()</b> based on __builtin_avr_delay_cycles() is not backward compatible with older implementations. In order to get functionality backward compatible with previous versions, the macro __DELAY_BACKWARD_COMPATIBLE__ must be defined before including this header file.</p> <h3>void _delay_us (double __us) [inline], [static]</h3>
<p>Perform a delay of __us microseconds, using <b>_delay_loop_1()</b>.</p>

<p>The macro <b>F_CPU</b> is supposed to be defined to a constant defining the CPU clock frequency (in Hertz).</p>

<p>The maximal possible delay is 768 s / F_CPU in MHz.</p>

<p>If the user requests a delay greater than the maximal possible one, <b>_delay_us()</b> will automatically call <b>_delay_ms()</b> instead. The user will not be informed about this case.</p>

<p>If the avr-gcc toolchain has __builtin_avr_delay_cycles() support, maximal possible delay is 4294967.295 s/ F_CPU in MHz. For values greater than the maximal possible delay, overflow may result in no delay i.e., 0 s.</p>

<p>Conversion of __us into clock cycles may not always result in integer. By default, the clock cycles are rounded up to next integer. This ensures that the user gets at least __us microseconds of delay.</p>

<p>Alternatively, by defining the macro __DELAY_ROUND_DOWN__, or __DELAY_ROUND_CLOSEST__, before including this header file, the algorithm can be made to round down, or round to closest integer, respectively.</p>

<p><b>Note</b></p>
<p>The implementation of <b>_delay_us()</b> based on __builtin_avr_delay_cycles() is not backward compatible with older implementations. In order to get functionality backward compatible with previous versions, the macro __DELAY_BACKWARD_COMPATIBLE__ must be defined before including this header file.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
