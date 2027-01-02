---
title: "strbuf(3)"
name: "strbuf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strbuf/"
description: "strbuf, sbnew, sbcpy, sbncpy, sbcat, sbncat, sbstr, sblen, sbmax, sbgrow, sbfree – Unidata string-buffer"
---

<p>strbuf, sbnew, sbcpy, sbncpy, sbcat, sbncat, sbstr, sblen, sbmax, sbgrow, sbfree – Unidata string-buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include "udposix.h"
#include &lt;stddef.h&gt;	/* for "size_t" */
#include "strbuf.h"
Strbuf	*sbnew(size_t max)
Strbuf	*sbensure(Strbuf *sb, size_t max)
Strbuf	*sbcpy(Strbuf *sb, const char *string)
Strbuf	*sbncpy(Strbuf *sb, const char *string, size_t len)
Strbuf	*sbcat(Strbuf *sb, const char *string)
Strbuf	*sbncat(Strbuf *sb, const char *string, size_t len)
char	*sbstr(const Strbuf *sb)
size_t	sblen(const Strbuf *sb)
size_t	sbmax(const Strbuf *sb)
Strbuf	*sbgrow(Strbuf *sb)
Strbuf	*sbfree(Strbuf *sb)</code></pre><h2>DESCRIPTION</h2>
<p>These routines define the Unidata string-buffer abstraction. This abstraction permits operating on strings without concern for size (e.g. arbitrary concatenation).</p>
<p><b>sbnew()</b> creates a new instance of a string buffer. <i>max</i> is the initial maximum size of the string buffer, which is the number of characters the buffer may hold, excluding the terminating <b>´\0´</b> character. Although the buffer will grow beyond this size if necessary, it is in the user's interest to set <i>max</i> to an appropriate value (e.g. sufficient to hold 90% of it's potential population). This function returns the new string-buffer or NULL if an error occurs.</p>
<p><b>sbensure()</b> ensure that the string buffer will be able to contain a string having <i>max</i> characters (excluding the terminating <b>´\0´</b>). This function returns the new string-buffer or NULL if an error occurs.</p>
<p><b>sbcpy()</b> sets the string-buffer to <i>string</i>, which must be 0-terminated. If successful, this function returns the original string-buffer. If an error occurs, this function returns NULL and the string-buffer is unchanged.</p>
<p><b>sbncpy()</b> sets the string-buffer to <i>string</i>. <i>len</i> is the number of characters in <i>string</i> to use and should exclude any terminating <b>\'0´</b> character. If successful, this function returns the original string-buffer. If an error occurs, this function returns NULL and the string-buffer is unchanged.</p>
<p><b>sbcat()</b> appends <i>string</i>, which must be 0-terminated, to the contents of the string-buffer. If the string-buffer has not been set via an earlier call to <b>sbcpy()</b> or <b>sbncpy()</b>, then the result is the same as <b>sbcpy(</b><i>sb</i><b>, </b><i>string</i><b>)</b>. If successful, this function returns the original string-buffer. If an error occurs, this function returns NULL and the string-buffer is unchanged.</p>
<p><b>sbncat()</b> appends <i>string</i> to the contents of the string-buffer. <i>len</i> is the number of characters to append and should exclude any terminating <b>\'0´</b> character. If the string-buffer has not been set via an earlier call to <b>sbcpy()</b> or <b>sbncpy()</b>, then the result is the same as <b>sbcpy(</b><i>sb</i><b>, </b><i>string</i><b>)</b>. If successful, this function returns the original string-buffer. If an error occurs, this function returns NULL and the string-buffer is unchanged.</p>
<p><b>sbstr()</b> returns a pointer to the <b>´\0´</b>-terminated string in the string-buffer. If the string buffer has not been set, then the pointed-to string is empty (NB: the pointer is not NULL). The returned string pointer may be used like any other string pointer provided the user has ensured the size of the string-buffer via a call to <b>sbensure()</b>, if appropriate. For example:</p>
 <pre>(void) sbensure(sb, strlen(string));
(void) strcpy(sbstr(sb), string);</pre> <p>When string buffers are used this way, the calling application is responsible for ensuring proper <b>´\0´</b>-termination.</p>
<p><b>sblen()</b> returns the number of characters in the string-buffer, excluding the terminating <b>´\0´</b> character. If the string-buffer has not been set, then the returned length is zero.</p>
<p><b>sbmax()</b> returns the maximum number of characters that the string-buffer can currently hold, excluding the terminating <b>´\0´</b> character.</p>
<p><b>sbgrow()</b> increases the size of the string buffer. This is useful when there is no a priori knowledge of how large the string buffer should be.</p>
<p><b>sbfree()</b> releases the resources used by the string-buffer back to the operating-system and should be called when the string-buffer is no longer needed. It always returns <b>(Strbuf*)NULL</b>.</p>
<p>This package uses the UDPOSIX programming environment and the udalloc(3) memory allocation package.</p> <h2>MAINTAINER</h2>
<p>Steve Emmerson &lt;steve@unidata.ucar.edu&gt;.</p> <h2>SEE ALSO</h2>
<p><b>udalloc</b>(3), <b>udposix</b>(3).</p>
