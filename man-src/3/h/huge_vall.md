---
title: "huge_vall(3)"
name: "huge_vall"
section: "3"
letter: "h"
url: "/docs/linux/man/3-huge_vall/"
description: "INFINITY, NAN, HUGE_VAL, HUGE_VALF, HUGE_VALL – floating-point constants"
---

<p>INFINITY, NAN, HUGE_VAL, HUGE_VALF, HUGE_VALL – floating-point constants</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _ISOC99_SOURCE      /* See feature_test_macros(7) */
#include &lt;math.h&gt;
INFINITY
NAN
HUGE_VAL
HUGE_VALF
HUGE_VALL</code></pre><h2>DESCRIPTION</h2>
<p>The macro <b>INFINITY</b> expands to a <i>float</i> constant representing positive infinity.</p>
<p>The macro <b>NAN</b> expands to a <i>float</i> constant representing a quiet NaN (when supported). A <i>quiet</i> NaN is a NaN (&quot;not-a-number&quot;) that does not raise exceptions when it is used in arithmetic. The opposite is a <i>signaling</i> NaN. See IEC 60559:1989.</p>
<p>The macros <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, <b>HUGE_VALL</b> expand to constants of types <i>double</i>, <i>float</i>, and <i>long double</i>, respectively, that represent a large positive value, possibly positive infinity.</p> <h2>STANDARDS</h2>
<p>C11.</p> <h2>HISTORY</h2>
<p>C99.</p>
<p>On a glibc system, the macro <b>HUGE_VAL</b> is always available. Availability of the <b>NAN</b> macro can be tested using <b>#ifdef NAN</b>, and similarly for <b>INFINITY</b>, <b>HUGE_VALF</b>, <b>HUGE_VALL</b>. They will be defined by <i>&lt;math.h&gt;</i> if <b>_ISOC99_SOURCE</b> or <b>_GNU_SOURCE</b> is defined, or <b>__STDC_VERSION__</b> is defined and has a value not less than 199901L.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fpclassify/">fpclassify</a></b>(3), <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7)</p>
