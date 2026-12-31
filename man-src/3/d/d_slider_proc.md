---

title: "d_slider_proc(3)"
name: "d_slider_proc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-d_slider_proc/"
description: "d_slider_proc – Dialog procedure implementing a slider control object. Allegro game programming library."
---

<p>d_slider_proc – Dialog procedure implementing a slider control object. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int d_slider_proc(int msg, DIALOG *d, int c);</code></pre><h2>DESCRIPTION</h2>
<p>A slider control object. This object holds a value in d2, in the range from 0 to d1. It will display as a vertical slider if h is greater than or equal to w, otherwise it will display as a horizontal slider. The dp field can contain an optional bitmap to use for the slider handle, and dp2 can contain an optional callback function, which is called each time d2 changes. The callback function should have the following prototype:</p>

<pre>   int function(void *dp3, int d2);
   </pre><p>The d_slider_proc object will return the value of the callback function.</p> <h2>SEE ALSO</h2>
<p><b>exgui</b>(3alleg4), <b>exrgbhsv</b>(3alleg4)</p>
