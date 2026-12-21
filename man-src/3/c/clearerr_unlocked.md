---

title: "clearerr_unlocked(3)"
name: "clearerr_unlocked"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clearerr_unlocked/"
description: "getc_unlocked, getchar_unlocked, putc_unlocked, putchar_unlocked – nonlocking stdio functions"
---

<p>getc_unlocked, getchar_unlocked, putc_unlocked, putchar_unlocked – nonlocking stdio functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int getc_unlocked(FILE *stream);
int getchar_unlocked(void);
int putc_unlocked(int c, FILE *stream);
int putchar_unlocked(int c);
void clearerr_unlocked(FILE *stream);
int feof_unlocked(FILE *stream);
int ferror_unlocked(FILE *stream);
int fileno_unlocked(FILE *stream);
int fflush_unlocked(FILE *_Nullable stream);
int fgetc_unlocked(FILE *stream);
int fputc_unlocked(int c, FILE *stream);
size_t fread_unlocked(size_t size, size_t n;
                      void ptr[restrict size * n],
                      size_t size, size_t n,
                      FILE *restrict stream);
size_t fwrite_unlocked(size_t size, size_t n;
                      const void ptr[restrict size * n],
                      size_t size, size_t n,
                      FILE *restrict stream);
char *fgets_unlocked(int n;
                      char s[restrict n], int n, FILE *restrict stream);
int fputs_unlocked(const char *restrict s, FILE *restrict stream);
#include &lt;wchar.h&gt;
wint_t getwc_unlocked(FILE *stream);
wint_t getwchar_unlocked(void);
wint_t fgetwc_unlocked(FILE *stream);
wint_t fputwc_unlocked(wchar_t wc, FILE *stream);
wint_t putwc_unlocked(wchar_t wc, FILE *stream);
wint_t putwchar_unlocked(wchar_t wc);
wchar_t *fgetws_unlocked(int n;
                      wchar_t ws[restrict n], int n,
                      FILE *restrict stream);
int fputws_unlocked(const wchar_t *restrict ws,
                      FILE *restrict stream);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getc_unlocked(), getchar_unlocked(), putc_unlocked(), putchar_unlocked():</p><pre><code>    /* glibc &gt;= 2.24: */ _POSIX_C_SOURCE &gt;= 199309L
        || /* glibc &lt;= 2.23: */ _POSIX_C_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><p>clearerr_unlocked(), feof_unlocked(), ferror_unlocked(), fileno_unlocked(), fflush_unlocked(), fgetc_unlocked(), fputc_unlocked(), fread_unlocked(), fwrite_unlocked():</p><pre><code>    /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><p>fgets_unlocked(), fputs_unlocked(), getwc_unlocked(), getwchar_unlocked(), fgetwc_unlocked(), fputwc_unlocked(), putwchar_unlocked(), fgetws_unlocked(), fputws_unlocked():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Each of these functions has the same behavior as its counterpart without the &quot;_unlocked&quot; suffix, except that they do not use locking (they do not set locks themselves, and do not test for the presence of locks set by others) and hence are thread-unsafe. See <b><a href="/docs/linux/man/3-flockfile/">flockfile</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getc_unlocked (), putc_unlocked (), clearerr_unlocked (), fflush_unlocked (), fgetc_unlocked (), fputc_unlocked (), fread_unlocked (), fwrite_unlocked (), fgets_unlocked (), fputs_unlocked (), getwc_unlocked (), fgetwc_unlocked (), fputwc_unlocked (), putwc_unlocked (), fgetws_unlocked (), fputws_unlocked ()</td> <td>Thread safety</td> <td>MT-Safe race:stream</td> </tr> <tr> <td>getchar_unlocked (), getwchar_unlocked ()</td> <td>Thread safety</td> <td>MT-Unsafe race:stdin</td> </tr> <tr> <td>putchar_unlocked (), putwchar_unlocked ()</td> <td>Thread safety</td> <td>MT-Unsafe race:stdout</td> </tr> <tr> <td>feof_unlocked (), ferror_unlocked (), fileno_unlocked ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>getc_unlocked</b>()</dt> 
 
<dt><b>getchar_unlocked</b>()</dt> 
 
<dt><b>putc_unlocked</b>()</dt> 
 
<dt><b>putchar_unlocked</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt>Others:</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>getc_unlocked</b>()</dt> 
 
<dt><b>getchar_unlocked</b>()</dt> 
 
<dt><b>putc_unlocked</b>()</dt> 
 
<dt><b>putchar_unlocked</b>()</dt> 
<dd>POSIX.1-2001.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-flockfile/">flockfile</a></b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3)</p>
