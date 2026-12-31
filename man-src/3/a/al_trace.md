---

title: "al_trace(3)"
name: "al_trace"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_trace/"
description: "al_trace – Outputs a debugging trace message. Allegro game programming library."
---

<p>al_trace – Outputs a debugging trace message. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void al_trace(const char *msg, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Outputs a debugging trace message, using a printf() format string given in ASCII. If you have installed a custom trace handler it uses that, or if the environment variable ALLEGRO_TRACE is set it writes into the file specified by the environment, otherwise it writes the message to &quot;allegro.log&quot; in the current directory. You will usually want to use the TRACE() macro instead of calling this function directly.</p>

 <h2>SEE ALSO</h2>
<p><b>TRACE</b>(3alleg4), <b>al_assert</b>(3alleg4), <b>register_trace_handler</b>(3alleg4)</p>
