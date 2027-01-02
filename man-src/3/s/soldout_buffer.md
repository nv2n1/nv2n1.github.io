---
title: "soldout_buffer(3)"
name: "soldout_buffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soldout_buffer/"
description: "soldout_buffer, bufcasecmp, bufcmp, bufcmps, bufdup, bufgrow, bufnew, bufnullterm, bufprintf, bufput, bufputs, bufputc, bufrelease, bufreset, bufset, bufslurp, buftoi, vbufprintf – buffer handling functions for soldout"
---

<p><code>soldout_buffer</code>, <code>bufcasecmp</code>, <code>bufcmp</code>, <code>bufcmps</code>, <code>bufdup</code>, <code>bufgrow</code>, <code>bufnew</code>, <code>bufnullterm</code>, <code>bufprintf</code>, <code>bufput</code>, <code>bufputs</code>, <code>bufputc</code>, <code>bufrelease</code>, <code>bufreset</code>, <code>bufset</code>, <code>bufslurp</code>, <code>buftoi</code>, <code>vbufprintf</code> – buffer handling functions for soldout</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;buffer.h&gt;
#define CONST_BUF(name, string)
#define VOLATILE_BUF(name, strname)
#define BUFPUTSL(output, literal)
int
bufcasecmp(const struct buf *a, const struct buf *b);
int
bufcmp(const struct buf *a, const struct buf *b);
int
bufcmps(const struct buf *a, const char *b);
struct buf *
bufdup(const struct buf *src, size_t dupunit);
int
bufgrow(struct buf *buf, size_t sz);
struct buf *
bufnew(size_t unit);
void
bufnullterm(struct buf *buf);
void
bufprintf(struct buf *buf, const char *fmt, ...);
void
bufput(struct buf *buf, const void *data, size_t len);
void
bufputs(struct buf *buf, const char *str);
void
bufputc(struct buf *buf, char c);
void
bufrelease(struct buf *buf);
void
bufreset(struct buf *buf);
void
bufset(struct buf **dest, struct buf *src);
void
bufslurp(struct buf *buf, size_t len);
int
buftoi(struct buf *buf, size_t offset_i, size_t *offset_o);
void
vbufprintf(struct buf *buf, const char *fmt, va_list ap);
extern long buffer_stat_nb;
extern size_t buffer_stat_alloc_bytes;</code></pre><h2>DESCRIPTION</h2> <h3>Variables</h3>
<p>Compile time options. Statistics are kept about memory usage.</p>
<dl> 
<dt><var>buffer_stat_nb</var></dt> 
<dd>show how many buffers were created.</dd> 
<dt><var>buffer_stat_alloc_bytes</var></dt> 
<dd>show how many bytes were allocated.</dd>
</dl> <h3>Types</h3>
<dl> 
<dt><var>struct buf</var></dt> 
<dd>character array buffer. Consists of the following fields: <dl> 
<dt><var>char *</var> <var>data</var></dt> 
<dd>actual character data.</dd> 
<dt><var>size_t</var> <var>size</var></dt> 
<dd>size of the string.</dd> 
<dt><var>size_t</var> <var>asize</var></dt> 
<dd>allocated size (0 = volatile buffer).</dd> 
<dt><var>size_t</var> <var>unit</var></dt> 
<dd>reallocation unit size (0 = read-only buffer).</dd> 
<dt><var>int</var> <var>ref</var></dt> 
<dd>reference count.</dd> </dl> </dd>
</dl> <h3>Macros</h3>
<dl> 
<dt><code>CONST_BUF</code></dt> 
<dd>create a global buffer <var>name</var> from a string literal <var>string</var>.</dd> 
<dt><code>VOLATILE_BUF</code></dt> 
<dd>create a volatile buffer <var>name</var> on the stack from a string <var>strname</var>.</dd> 
<dt><code>BUFPUTSL</code></dt> 
<dd>optimized <code>bufputs</code>() of a string literal.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><code>bufcasecmp</code>()</dt> 
<dd>compare two buffers ignoring case.</dd> 
<dt><code>bufcmp</code>()</dt> 
<dd>compare two buffers.</dd> 
<dt><code>bufcmps</code>()</dt> 
<dd>compare a buffer to a string.</dd> 
<dt><code>bufdup</code>()</dt> 
<dd>duplicate a buffer <var>src</var>.</dd> 
<dt><code>bufgrow</code>()</dt> 
<dd>increase the allocated size to the given value.</dd> 
<dt><code>bufnew</code>()</dt> 
<dd>create a new buffer.</dd> 
<dt><code>bufnullterm</code>()</dt> 
<dd>terminate the string array by NUL (making a C-string).</dd> 
<dt><code>bufprintf</code>()</dt> 
<dd>print formatted output to a buffer <var>buf</var>.</dd> 
<dt><code>bufput</code>()</dt> 
<dd>append raw data to a buffer <var>buf</var>.</dd> 
<dt><code>bufputs</code>()</dt> 
<dd>append a NUL-terminated string <var>str</var> to a buffer <var>buf</var>.</dd> 
<dt><code>bufputc</code>()</dt> 
<dd>append a single char <var>c</var> to a buffer <var>buf</var>.</dd> 
<dt><code>bufrelease</code>()</dt> 
<dd>decrease the reference count and free the buffer <var>buf</var> if needed.</dd> 
<dt><code>bufreset</code>()</dt> 
<dd>free internal data of the buffer <var>buf</var>.</dd> 
<dt><code>bufset</code>()</dt> 
<dd>safely assign a buffer to another.</dd> 
<dt><code>bufslurp</code>()</dt> 
<dd>remove a given number of bytes from the head of the array.</dd> 
<dt><code>buftoi</code>()</dt> 
<dd>convert the numbers at the beginning of the buffer <var>buf</var> into an <var>int</var>.</dd> 
<dt><code>vbufprintf</code>()</dt> 
<dd><a href="/docs/linux/man/3-stdarg/">stdarg</a>(3) variant of formatted printing into a buffer <var>buf</var>.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>bufcasecmp</code>(), <code>bufcmp</code>() and <code>bufcmps</code>() functions return an integer less than, equal to, or greater than zero if <var>a</var> is found, respectively, to be less than, to match, or be greater than <var>b</var>.</p>
<p>The <code>bufdup</code>() and <code>bufnew</code>() functions return a <var>struct buf *</var> on success; on error they return <code>NULL</code>.</p>
<p>The <code>bufgrow</code>() function returns on success 1; on error - 0.</p>
<p>The <code>bufnullterm</code>(), <code>bufprintf</code>(), <code>bufput</code>(), <code>bufputs</code>(), <code>bufputc</code>(), <code>bufrelease</code>(), <code>bufreset</code>(), <code>bufset</code>(), <code>bufslurp</code>() and <code>vbufprintf</code>() functions do not return a value.</p>
<p>The <code>buftoi</code>() function return the converted value.</p> <h2>SEE ALSO</h2>
<p>soldout(3), <a href="/docs/linux/man/3-stdarg/">stdarg</a>(3)</p> <h2>AUTHORS</h2>
<p>The <code>soldout</code> library was written by Natasha &quot;Kerensikova&quot; Porte &lt;<a href="mailto:natacha@instinctive.eu">natacha@instinctive.eu</a>&gt;. Manual page was originally written by Massimo Manghi &lt;<a href="mailto:mxmanghi@apache.org">mxmanghi@apache.org</a>&gt;, and rewritten to mdoc format by Svyatoslav Mishyn &lt;<a href="mailto:juef@openmailbox.org">juef@openmailbox.org</a>&gt;.</p>
