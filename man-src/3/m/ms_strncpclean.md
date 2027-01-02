---
title: "ms_strncpclean(3)"
name: "ms_strncpclean"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_strncpclean/"
description: "ms_strncpclean – Non-standard string copying"
---

<p>ms_strncpclean – Non-standard string copying</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  ms_strncpclean ( char *dest, const char *source, int length );
int  ms_strncpopen ( char *dest, const char *source, int length );</code></pre><h2>DESCRIPTION</h2>
<p><b>ms_strncpclean</b> copies up to <i>length</i> characters from <i>source</i> to <i>dest</i> while removing all spaces. The result is left justified and always NULL terminated. The destination string must have enough room for the non-space characters within <i>length</i> and the NULL terminator, a maximum of <i>length</i> + 1.</p>
<p><b>ms_strncpopen</b> copies <i>length</i> characters from <i>source</i> to <i>dest</i> padding the right side with spaces if needed and leaves the string open-ended (unterminated). The result will always be <i>length</i> characters and will never be NULL terminated.</p>
<p>These routines are useful for converting to and from known length SEED string fields.</p>
 <h2>RETURN VALUES</h2>
<p><b>ms_strncpclean</b> returns the number of characters (not including the terminating NULL) in the destination string.</p>
<p><b>ms_strncpopen</b> returns the number of characters copied from the source string.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
