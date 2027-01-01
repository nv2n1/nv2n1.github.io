---
title: "util_setbaud(3)"
name: "util_setbaud"
section: "3"
letter: "u"
url: "/docs/linux/man/3-util_setbaud/"
description: "util_setbaud – <util/setbaud.h>: Helper macros for baud rate calculations"
---

<p>util_setbaud – &lt;util/setbaud.h&gt;: Helper macros for baud rate calculations</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define BAUD_TOL 2
#define UBRR_VALUE
#define UBRRL_VALUE
#define UBRRH_VALUE
#define USE_2X 0</code></pre><h2>Detailed Description</h2>
<pre>#define F_CPU 11059200
#define BAUD 38400
#include &lt;util/setbaud.h&gt;
</pre>
<p>This header file requires that on entry values are already defined for F_CPU and BAUD. In addition, the macro BAUD_TOL will define the baud rate tolerance (in percent) that is acceptable during the calculations. The value of BAUD_TOL will default to 2 %.</p>

<p>This header file defines macros suitable to setup the UART baud rate prescaler registers of an AVR. All calculations are done using the C preprocessor. Including this header file causes no other side effects so it is possible to include this file more than once (supposedly, with different values for the BAUD parameter), possibly even within the same function.</p>

<p>Assuming that the requested BAUD is valid for the given F_CPU then the macro UBRR_VALUE is set to the required prescaler value. Two additional macros are provided for the low and high bytes of the prescaler, respectively: UBRRL_VALUE is set to the lower byte of the UBRR_VALUE and UBRRH_VALUE is set to the upper byte. An additional macro USE_2X will be defined. Its value is set to 1 if the desired BAUD rate within the given tolerance could only be achieved by setting the U2X bit in the UART configuration. It will be defined to 0 if U2X is not needed.</p>

<p>Example usage:</p>

<pre>#include &lt;avr/io.h&gt;
#define F_CPU 4000000
static void
uart_9600(void)
{
#define BAUD 9600
#include &lt;util/setbaud.h&gt;
UBRRH = UBRRH_VALUE;
UBRRL = UBRRL_VALUE;
#if USE_2X
UCSRA |= (1 &lt;&lt; U2X);
#else
UCSRA &amp;= ~(1 &lt;&lt; U2X);
#endif
}
static void
uart_38400(void)
{
#undef BAUD  // avoid compiler warning
#define BAUD 38400
#include &lt;util/setbaud.h&gt;
UBRRH = UBRRH_VALUE;
UBRRL = UBRRL_VALUE;
#if USE_2X
UCSRA |= (1 &lt;&lt; U2X);
#else
UCSRA &amp;= ~(1 &lt;&lt; U2X);
#endif
}</pre>
<p>In this example, two functions are defined to setup the UART to run at 9600 Bd, and 38400 Bd, respectively. Using a CPU clock of 4 MHz, 9600 Bd can be achieved with an acceptable tolerance without setting U2X (prescaler 25), while 38400 Bd require U2X to be set (prescaler 12).</p> <h2>Macro Definition Documentation</h2> <h3>#define BAUD_TOL 2</h3>
<p>Input and output macro for &lt;<b>util/setbaud.h</b>&gt;</p>

<p>Define the acceptable baud rate tolerance in percent. If not set on entry, it will be set to its default value of 2.</p> <h3>#define UBRR_VALUE</h3>
<p>Output macro from &lt;<b>util/setbaud.h</b>&gt;</p>

<p>Contains the calculated baud rate prescaler value for the UBRR register.</p> <h3>#define UBRRH_VALUE</h3>
<p>Output macro from &lt;<b>util/setbaud.h</b>&gt;</p>

<p>Contains the upper byte of the calculated prescaler value (UBRR_VALUE).</p> <h3>#define UBRRL_VALUE</h3>
<p>Output macro from &lt;<b>util/setbaud.h</b>&gt;</p>

<p>Contains the lower byte of the calculated prescaler value (UBRR_VALUE).</p> <h3>#define USE_2X 0</h3>
<p>Output macro from &lt;<b>util/setbaud.h</b>&gt;</p>

<p>Contains the value 1 if the desired baud rate tolerance could only be achieved by setting the U2X bit in the UART configuration. Contains 0 otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
