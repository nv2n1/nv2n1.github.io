---
title: "mchars_alloc(3)"
name: "mchars_alloc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchars_alloc/"
description: "mchars_alloc, mchars_free, mchars_num2char, mchars_num2uc, mchars_spec2cp, mchars_spec2str, mchars_uc2str – character table for mandoc"
---

<p><code>mchars_alloc</code>, <code>mchars_free</code>, <code>mchars_num2char</code>, <code>mchars_num2uc</code>, <code>mchars_spec2cp</code>, <code>mchars_spec2str</code>, <code>mchars_uc2str</code> – character table for mandoc</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;mandoc.h&gt;
void
mchars_alloc(void);
void
mchars_free(void);
char
mchars_num2char(const char *decimal, size_t sz);
int
mchars_num2uc(const char *hexadecimal, size_t sz);
int
mchars_spec2cp(const char *name, size_t sz);
const char *
mchars_spec2str(const char *name, size_t sz, size_t *rsz);
const char *
mchars_uc2str(int codepoint);</code></pre><h2>DESCRIPTION</h2>
<p>These functions translate Unicode character numbers and <a href="/docs/linux/man/7-roff/">roff</a>(7) character names into glyphs. See <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7) for a list of <a href="/docs/linux/man/7-roff/">roff</a>(7) special characters. These functions are intended for external use by programs formatting <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) pages for output, for example the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) output formatter modules and <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8). The <var>decimal</var>, <var>hexadecimal</var>, <var>name</var>, and <var>size</var> input arguments are usually obtained from the mandoc_escape(3) parser function.</p>
<p>The function <code>mchars_num2char</code>() converts a <var>decimal</var> string representation of a character number consisting of <var>sz</var> digits into a printable ASCII character. If the input string is non-numeric or does not represent a printable ASCII character, the NUL character (‘\0’) is returned. For example, the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) <code>-Tascii</code>, <code>-Tutf8</code>, and <code>-Thtml</code> output modules use this function to render <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>\N</code> escape sequences.</p>
<p>The function <code>mchars_num2uc</code>() converts a <var>hexadecimal</var> string representation of a Unicode codepoint consisting of <var>sz</var> digits into an integer representation. If the input string is non-numeric or represents an ASCII character, the NUL character (‘\0’) is returned. For example, the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) <code>-Tutf8</code> and <code>-Thtml</code> output modules use this function to render <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>\[u</code><var>XXXX</var><code>]</code> and <code>\C'u</code><var>XXXX</var><code>'</code> escape sequences.</p>
<p>The function <code>mchars_alloc</code>() initializes a static <var>struct ohash</var> object for subsequent use by the following two lookup functions. When no longer needed, this object can be destroyed with <code>mchars_free</code>().</p>
<p>The function <code>mchars_spec2cp</code>() looks up a <a href="/docs/linux/man/7-roff/">roff</a>(7) special character <var>name</var> consisting of <var>sz</var> characters and returns the corresponding Unicode codepoint. If the <var>name</var> is not recognized, -1 is returned. For example, the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) <code>-Tutf8</code> and <code>-Thtml</code> output modules use this function to render <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>\[</code><var>name</var><code>]</code> and <code>\C'</code><var>name</var><code>'</code> escape sequences.</p>
<p>The function <code>mchars_spec2str</code>() looks up a <a href="/docs/linux/man/7-roff/">roff</a>(7) special character <var>name</var> consisting of <var>sz</var> characters and returns an ASCII string representation. The length of the representation is returned in <var>rsz</var>. In many cases, the meaning of such ASCII representations is not quite obvious, so using <a href="/docs/linux/man/7-roff/">roff</a>(7) special characters in documents intended for ASCII rendering is usually a bad idea. If the <var>name</var> is not recognized, <code>NULL</code> is returned. For example, <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8) and the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) <code>-Tascii</code> output module use this function to render <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>\[</code><var>name</var><code>]</code> and <code>\C'</code><var>name</var><code>'</code> escape sequences.</p>
<p>The function <code>mchars_uc2str</code>() performs a reverse lookup of the Unicode <var>codepoint</var> and returns an ASCII string representation, or the string &quot;&lt;?&gt;&quot; if none is available.</p> <h2>FILES</h2>
<p>These funtions are implemented in the file chars.c.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), mandoc_escape(3), ohash_init(3), <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7), <a href="/docs/linux/man/7-roff/">roff</a>(7)</p> <h2>HISTORY</h2>
<p>These functions and their predecessors have been available since the following mandoc versions:</p>
<table> <tr> <td><b>function</b></td> <td>since</td> <td><b>predecessor</b></td> <td>since</td> </tr> <tr> <td><code>mchars_alloc</code>()</td> <td>1.11.3</td> <td><code>ascii2htab</code>()</td> <td>1.5.3</td> </tr> <tr> <td><code>mchars_free</code>()</td> <td>1.11.2</td> <td><code>asciifree</code>()</td> <td>1.6.0</td> </tr> <tr> <td><code>mchars_num2char</code>()</td> <td>1.11.2</td> <td><code>chars_num2char</code>()</td> <td>1.10.10</td> </tr> <tr> <td><code>mchars_num2uc</code>()</td> <td>1.11.3</td> <td>—</td> <td>—</td> </tr> <tr> <td><code>mchars_spec2cp</code>()</td> <td>1.11.2</td> <td><code>chars_spec2cp</code>()</td> <td>1.10.5</td> </tr> <tr> <td><code>mchars_spec2str</code>()</td> <td>1.11.2</td> <td><code>a2ascii</code>()</td> <td>1.5.3</td> </tr> <tr> <td><code>mchars_uc2str</code>()</td> <td>1.13.2</td> <td>—</td> <td>—</td> </tr>
</table> <h2>AUTHORS</h2>
<p>Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt; <br/> Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;</p>
