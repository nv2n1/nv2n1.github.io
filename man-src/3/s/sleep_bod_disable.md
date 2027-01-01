---
title: "sleep_bod_disable(3)"
name: "sleep_bod_disable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sleep_bod_disable/"
description: "avr_sleep – <avr/sleep.h>: Power Management and Sleep Modes"
---

<p>avr_sleep – &lt;avr/sleep.h&gt;: Power Management and Sleep Modes</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void sleep_enable (void)
void sleep_disable (void)
void sleep_cpu (void)
void sleep_mode (void)
void sleep_bod_disable (void)</code></pre> <h2>Function Documentation</h2> <h3>void sleep_bod_disable (void ) [extern]</h3>
<p>Disable BOD before going to sleep. Not available on all devices.</p> <h3>void sleep_cpu (void ) [extern]</h3>
<p>Put the device into sleep mode. The SE bit must be set beforehand, and it is recommended to clear it afterwards.</p> <h3>void sleep_disable (void ) [extern]</h3>
<p>Clear the SE (sleep enable) bit.</p> <h3>void sleep_enable (void ) [extern]</h3>
<pre>#include &lt;avr/sleep.h&gt;
</pre>
<p>Use of the SLEEP instruction can allow an application to reduce its power comsumption considerably. AVR devices can be put into different sleep modes. Refer to the datasheet for the details relating to the device you are using.</p>

<p>There are several macros provided in this header file to actually put the device into sleep mode. The simplest way is to optionally set the desired sleep mode using set_sleep_mode() (it usually defaults to idle mode where the CPU is put on sleep but all peripheral clocks are still running), and then call <b>sleep_mode()</b><b>. This macro automatically sets the sleep enable bit, goes to sleep, and clears the sleep enable bit.</b></p>

<p>Example:</p>

<pre>#include &lt;avr/sleep.h&gt;
...
  set_sleep_mode(&lt;mode&gt;);
  sleep_mode();
</pre>
<p>Note that unless your purpose is to completely lock the CPU (until a hardware reset), interrupts need to be enabled before going to sleep.</p>

<p>As the <b>sleep_mode()</b><b> macro might cause race conditions in some situations, the individual steps of manipulating the sleep enable (SE) bit, and actually issuing the </b>SLEEP<b> instruction, are provided in the macros </b><b>sleep_enable()</b><b>, </b><b>sleep_disable()</b><b>, and </b><b>sleep_cpu()</b><b>. This also allows for test-and-sleep scenarios that take care of not missing the interrupt that will awake the device from sleep.</b></p>

<p>Example:</p>

<pre>#include &lt;avr/interrupt.h&gt;
#include &lt;avr/sleep.h&gt;
...
  set_sleep_mode(&lt;mode&gt;);
  cli();
  if (some_condition)
  {
    sleep_enable();
    sei();
    sleep_cpu();
    sleep_disable();
  }
  sei();
</pre>
<p>This sequence ensures an atomic test of some_condition with interrupts being disabled. If the condition is met, sleep mode will be prepared, and the SLEEP instruction will be scheduled immediately after an SEI instruction. As the intruction right after the SEI is guaranteed to be executed before an interrupt could trigger, it is sure the device will really be put to sleep.</p>

<p>Some devices have the ability to disable the Brown Out Detector (BOD) before going to sleep. This will also reduce power while sleeping. If the specific AVR device has this ability then an additional macro is defined: <b>sleep_bod_disable()</b><b>. This macro generates inlined assembly code that will correctly implement the timed sequence for disabling the BOD before sleeping. However, there is a limited number of cycles after the BOD has been disabled that the device can be put into sleep mode, otherwise the BOD will not truly be disabled. Recommended practice is to disable the BOD (</b><b>sleep_bod_disable()</b><b>), set the interrupts (</b><b>sei()</b><b>), and then put the device to sleep (</b><b>sleep_cpu()</b><b>), like so:</b></p>

<pre>#include &lt;avr/interrupt.h&gt;
#include &lt;avr/sleep.h&gt;
...
  set_sleep_mode(&lt;mode&gt;);
  cli();
  if (some_condition)
  {
    sleep_enable();
    sleep_bod_disable();
    sei();
    sleep_cpu();
    sleep_disable();
  }
  sei();</pre>
<p>Put the device in sleep mode. How the device is brought out of sleep mode depends on the specific mode selected with the set_sleep_mode() function. See the data sheet for your device for more details.</p>

<p>Set the SE (sleep enable) bit.</p> <h3>void sleep_mode (void ) [extern]</h3>
<p>Put the device into sleep mode, taking care of setting the SE bit before, and clearing it afterwards.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
