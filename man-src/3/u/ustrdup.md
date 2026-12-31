---
title: "ustrdup(3)"
name: "ustrdup"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrdup/"
description: "ustrdup – Duplicates a string. Allegro game programming library."
---

<p>ustrdup – Duplicates a string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrdup(const char *src)</code></pre><h2>DESCRIPTION</h2>
<p>This functions copies the null-terminated string `src' into a newly allocated area of memory, effectively duplicating it. Example:</p>

<pre>   void manipulate_string(const char *input_string)
   {
      char *temp_buffer = ustrdup(input_string);
      /* Now we can modify temp_buffer */
      ...</pre> <h2>RETURN VALUE</h2>
<p>Returns the newly allocated string. This memory must be freed by the caller. Returns NULL if it cannot allocate space for the duplicated string.</p>
 <h2>SEE ALSO</h2>
<p><b>_ustrdup</b>(3alleg4), <b>uconvert</b>(3alleg4), <b>ustrsize</b>(3alleg4), <b>ustrsizez</b>(3alleg4), <b>exconfig</b>(3alleg4)</p>
