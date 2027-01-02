---
title: "strendzap(3)"
name: "strendzap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strendzap/"
description: "strendzap – remove pattern from end of str, if it is there"
---

<p>strendzap – remove pattern from end of str, if it is there</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
int strendzap(char *str, const char *pat);</code></pre><h2>DESCRIPTION</h2>
<p><i>strendzap</i> removes <i>pat</i> from the end of <i>str</i> if it is there. Otherwise, it does nothing.</p> <h2>RETURN VALUE</h2>
<p><i>strendzap</i> returns non-zero if it removed anything, 0 if not.</p> <h2>EXAMPLE</h2>
<p>To remove the suffix .c from the end of a filename, you might do this:</p>

<pre>#include &lt;publib.h&gt;
strendzap(filename, &quot;.c&quot;);
</pre> <h2>SEE ALSO</h2>
<p>publib(3), strzap(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
