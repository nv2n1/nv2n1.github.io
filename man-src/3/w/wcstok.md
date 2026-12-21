---
title: "wcstok(3)"
name: "wcstok"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcstok/"
description: "wcstok – split wide-character string into tokens"
---

<p>wcstok – split wide-character string into tokens</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wcstok(wchar_t *restrict wcs, const wchar_t *restrict delim,
                wchar_t **restrict ptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcstok</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strtok/">strtok</a></b>(3) function, with an added argument to make it multithread-safe. It can be used to split a wide-character string <i>wcs</i> into tokens, where a token is defined as a substring not containing any wide-characters from <i>delim</i>.</p>
<p>The search starts at <i>wcs</i>, if <i>wcs</i> is not NULL, or at <i>*ptr</i>, if <i>wcs</i> is NULL. First, any delimiter wide-characters are skipped, that is, the pointer is advanced beyond any wide-characters which occur in <i>delim</i>. If the end of the wide-character string is now reached, <b>wcstok</b>() returns NULL, to indicate that no tokens were found, and stores an appropriate value in <i>*ptr</i>, so that subsequent calls to <b>wcstok</b>() will continue to return NULL. Otherwise, the <b>wcstok</b>() function recognizes the beginning of a token and returns a pointer to it, but before doing that, it zero-terminates the token by replacing the next wide-character which occurs in <i>delim</i> with a null wide character (L'\0'), and it updates <i>*ptr</i> so that subsequent calls will continue searching after the end of recognized token.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcstok</b>() function returns a pointer to the next token, or NULL if no further token was found.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcstok ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The original <i>wcs</i> wide-character string is destructively modified during the operation.</p> <h2>EXAMPLES</h2>
<p>The following code loops over the tokens contained in a wide-character string.</p>

<pre>wchar_t *wcs = ...;
wchar_t *token;
wchar_t *state;
for (token = wcstok(wcs, L&quot; \t\n&quot;, &amp;state);
    token != NULL;
    token = wcstok(NULL, L&quot; \t\n&quot;, &amp;state)) {
    ...
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strtok/">strtok</a></b>(3), <b><a href="/docs/linux/man/3-wcschr/">wcschr</a></b>(3)</p>
