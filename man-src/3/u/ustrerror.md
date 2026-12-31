---
title: "ustrerror(3)"
name: "ustrerror"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrerror/"
description: "ustrerror – Returns a string describing errno. Allegro game programming library."
---

<p>ustrerror – Returns a string describing errno. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
const char *ustrerror(int err);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a string that describes the error code `err', which normally comes from the variable `errno'. Example:</p>

<pre>   PACKFILE *input_file = pack_fopen(&quot;badname&quot;, &quot;r&quot;);
   if (input_file == NULL)
      allegro_message(&quot;%s\nSorry!\n&quot;, ustrerror(errno));</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a static string that should not be modified or freed. If you make subsequent calls to ustrerror(), the string will be overwritten.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>allegro_error</b>(3alleg4)</p>
