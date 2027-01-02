---
title: "strvars(3)"
name: "strvars"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strvars/"
description: "strvars – expand variables in string"
---

<p>strvars – expand variables in string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
int strvars(char **res, const char *str, char *(*expand)(const char *));</code></pre><h2>DESCRIPTION</h2>
<p><i>strvars</i> will replaces references to variables in the string <i>str</i> with the values of the variables. A reference to a variable is of the form <i>$(foo)</i> or <i>$x</i> (where <i>x</i> is a single character, but not <i>$</i>). A dollar sign is expressed in the string as <i>$$</i>, and will be converted to <i>$</i> in the output. Memory for the expanded string is allocated dynamically, and <i>*res</i> is set to point to it.</p>
<p>The values of the variables are fetched using the function <i>expand</i>. It is given the name of the variable as its argument, and must return a pointer to the value, or NULL if that variable doesn't exist.</p> <h2>RETURN VALUE</h2>
<p><i>strvars</i> will return 0 if successful, or NULL if an error occurred (malformed input string, result too big, or unknown variable).</p> <h2>EXAMPLE</h2>
<p>To replace references to environment variables, one would the following.</p>

<pre>#include &lt;publib.h&gt;
#include &lt;stdlib.h&gt;
char line[1024];
char *res;
if (strvars(&amp;res, line, getenv) == NULL)
    errormsg(1, 0, &quot;strvars failed&quot;);
printf(&quot;res = &lt;%s&gt;\n&quot;, res);
</pre> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-getenv/">getenv</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
