---
title: "unvis(3)"
name: "unvis"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unvis/"
description: "unvis, strunvis, strnunvis, strunvisx, strnunvisx – decode a visual representation of characters"
---

<p><code>unvis</code>, <code>strunvis</code>, <code>strnunvis</code>, <code>strunvisx</code>, <code>strnunvisx</code> – decode a visual representation of characters</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vis.h&gt;
    (See libbsd(7) for include usage.)
  
  int
  
  unvis(char
    *cp, int c,
    int *astate,
    int flag);
int
  
  strunvis(char
    *dst, const char
    *src);
int
  
  strnunvis(char
    *dst, size_t dlen,
    const char *src);
int
  
  strunvisx(char
    *dst, const char
    *src, int
  flag);
int
  
  strnunvisx(char
    *dst, size_t dlen,
    const char *src,
    int flag);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>unvis</code>(), <code>strunvis</code>() and <code>strunvisx</code>() functions are used to decode a visual representation of characters, as produced by the <a href="/docs/linux/man/3-vis/">vis</a>(3bsd) function, back into the original form.</p>
<p>The <code>unvis</code>() function is called with successive characters in <var>c</var> until a valid sequence is recognized, at which time the decoded character is available at the character pointed to by <var>cp</var>.</p>
<p>The <code>strunvis</code>() function decodes the characters pointed to by <var>src</var> into the buffer pointed to by <var>dst</var>. The <code>strunvis</code>() function simply copies <var>src</var> to <var>dst</var>, decoding any escape sequences along the way, and returns the number of characters placed into <var>dst</var>, or -1 if an invalid escape sequence was detected. The size of <var>dst</var> should be equal to the size of <var>src</var> (that is, no expansion takes place during decoding).</p>
<p>The <code>strunvisx</code>() function does the same as the <code>strunvis</code>() function, but it allows you to add a flag that specifies the style the string <var>src</var> is encoded with. Currently, the supported flags are: <code>VIS_HTTPSTYLE</code> and <code>VIS_MIMESTYLE</code>.</p>
<p>The <code>unvis</code>() function implements a state machine that can be used to decode an arbitrary stream of bytes. All state associated with the bytes being decoded is stored outside the <code>unvis</code>() function (that is, a pointer to the state is passed in), so calls decoding different streams can be freely intermixed. To start decoding a stream of bytes, first initialize an integer to zero. Call <code>unvis</code>() with each successive byte, along with a pointer to this integer, and a pointer to a destination character. The <code>unvis</code>() function has several return codes that must be handled properly. They are:</p>
<dl> 
<dt><code>0</code> (zero)</dt> 
<dd>Another character is necessary; nothing has been recognized yet.</dd> 
<dt><code>UNVIS_VALID</code></dt> 
<dd>A valid character has been recognized and is available at the location pointed to by <var>cp</var>.</dd> 
<dt><code>UNVIS_VALIDPUSH</code></dt> 
<dd>A valid character has been recognized and is available at the location pointed to by <var>cp</var>; however, the character currently passed in should be passed in again.</dd> 
<dt><code>UNVIS_NOCHAR</code></dt> 
<dd>A valid sequence was detected, but no character was produced. This return code is necessary to indicate a logical break between characters.</dd> 
<dt><code>UNVIS_SYNBAD</code></dt> 
<dd>An invalid escape sequence was detected, or the decoder is in an unknown state. The decoder is placed into the starting state.</dd>
</dl>
<p>When all bytes in the stream have been processed, call <code>unvis</code>() one more time with flag set to <code>UNVIS_END</code> to extract any remaining character (the character passed in is ignored).</p>
<p>The <var>flag</var> argument is also used to specify the encoding style of the source. If set to <code>VIS_HTTPSTYLE</code> or <code>VIS_HTTP1808</code>, <code>unvis</code>() will decode URI strings as specified in RFC 1808. If set to <code>VIS_HTTP1866</code>, <code>unvis</code>() will decode entity references and numeric character references as specified in RFC 1866. If set to <code>VIS_MIMESTYLE</code>, <code>unvis</code>() will decode MIME Quoted-Printable strings as specified in RFC 2045. If set to <code>VIS_NOESCAPE</code>, <code>unvis</code>() will not decode ‘<code>\</code>’ quoted characters.</p>
<p>The following code fragment illustrates a proper use of <code>unvis</code>().</p> <pre>int state = 0;
char out;

while ((ch = getchar()) != EOF) {
again:
	switch(unvis(&amp;out, ch, &amp;state, 0)) {
	case 0:
	case UNVIS_NOCHAR:
		break;
	case UNVIS_VALID:
		(void)putchar(out);
		break;
	case UNVIS_VALIDPUSH:
		(void)putchar(out);
		goto again;
	case UNVIS_SYNBAD:
		errx(EXIT_FAILURE, &quot;Bad character sequence!&quot;);
	}
}
if (unvis(&amp;out, '\0', &amp;state, UNVIS_END) == UNVIS_VALID)
	(void)putchar(out);</pre> <h2>ERRORS</h2>
<p>The functions <code>strunvis</code>(), <code>strnunvis</code>(), <code>strunvisx</code>(), and <code>strnunvisx</code>() will return -1 on error and set <var>errno</var> to:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid escape sequence was detected, or the decoder is in an unknown state.</dd>
</dl>
<p>In addition the functions <code>strnunvis</code>() and <code>strnunvisx</code>() will can also set <var>errno</var> on error to:</p>
<dl> 
<dt>[<code>ENOSPC</code>]</dt> 
<dd>Not enough space to perform the conversion.</dd>
</dl> <h2>SEE ALSO</h2>
<p>unvis(1), vis(1), <a href="/docs/linux/man/3-vis/">vis</a>(3bsd)</p>
<p><cite>R. Fielding, Relative Uniform Resource Locators, RFC1808.</cite></p> <h2>HISTORY</h2>
<p>The <code>unvis</code>() function first appeared in 4.4BSD. The <code>strnunvis</code>() and <code>strnunvisx</code>() functions appeared in NetBSD 6.0.</p> <h2>BUGS</h2>
<p>The names <code>VIS_HTTP1808</code> and <code>VIS_HTTP1866</code> are wrong. Percent-encoding was defined in RFC 1738, the original RFC for URL. RFC 1866 defines HTML 2.0, an application of SGML, from which it inherits concepts of numeric character references and entity references.</p>
