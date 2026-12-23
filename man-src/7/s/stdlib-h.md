---
title: "stdlib.h(7)"
name: "stdlib-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-stdlib-h/"
description: "stdlib.h – standard library definitions"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>stdlib.h – standard library definitions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Some of the functionality described on this reference page extends the ISO C standard. Applications shall define the appropriate feature test macro (see the System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>) to enable the visibility of these symbols in this header.</p>
<p>The <i>&lt;stdlib.h&gt;</i> header shall define the following macros which shall expand to integer constant expressions:</p>
<dl> 
<dt>EXIT_FAILURE</dt> 
<dd>Unsuccessful termination for <i>exit</i>(); evaluates to a non-zero value.</dd> 
<dt>EXIT_SUCCESS</dt> 
<dd>Successful termination for <i>exit</i>(); evaluates to 0.</dd> 
<dt>{RAND_MAX}</dt> 
<dd>Maximum value returned by <i>rand</i>(); at least 32767.</dd>
</dl>
<p>The <i>&lt;stdlib.h&gt;</i> header shall define the following macro which shall expand to a positive integer expression with type <b>size_t</b>:</p>
<dl> 
<dt>{MB_CUR_MAX}</dt> 
<dd>Maximum number of bytes in a character specified by the current locale (category <i>LC_CTYPE</i>).</dd>
</dl>
<p>In the POSIX locale the value of {MB_CUR_MAX} shall be 1.</p>
<p>The <i>&lt;stdlib.h&gt;</i> header shall define NULL as described in <i>&lt;stddef.h&gt;</i>.</p>
<p>The <i>&lt;stdlib.h&gt;</i> header shall define the following data types through <b>typedef</b>:</p>
<dl> 
<dt><b>div_t</b></dt> 
<dd>Structure type returned by the <i>div</i>() function.</dd> 
<dt><b>ldiv_t</b></dt> 
<dd>Structure type returned by the <i>ldiv</i>() function.</dd> 
<dt><b>lldiv_t</b></dt> 
<dd>Structure type returned by the <i>lldiv</i>() function.</dd> 
<dt><b>size_t</b></dt> 
<dd>As described in <i>&lt;stddef.h&gt;</i>.</dd> 
<dt><b>wchar_t</b></dt> 
<dd>As described in <i>&lt;stddef.h&gt;</i>.</dd>
</dl>
<p>In addition, the <i>&lt;stdlib.h&gt;</i> header shall define the following symbolic constants and macros as described in <i>&lt;sys/wait.h&gt;</i>:</p>

<pre>WEXITSTATUS
WIFEXITED
WIFSIGNALED
WIFSTOPPED
WNOHANG
WSTOPSIG
WTERMSIG
WUNTRACED</pre>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>void          _Exit(int);
long          a64l(const char *);
void          abort(void);
int           abs(int);
int           atexit(void (*)(void));
double        atof(const char *);
int           atoi(const char *);
long          atol(const char *);
long long     atoll(const char *);
void         *bsearch(const void *, const void *, size_t, size_t,
                  int (*)(const void *, const void *));
void         *calloc(size_t, size_t);
div_t         div(int, int);
double        drand48(void);
double        erand48(unsigned short [3]);
void          exit(int);
void          free(void *);
char         *getenv(const char *);
int           getsubopt(char **, char *const *, char **);
int           grantpt(int);
char         *initstate(unsigned, char *, size_t);
long          jrand48(unsigned short [3]);
char         *l64a(long);
long          labs(long);
void          lcong48(unsigned short [7]);
ldiv_t        ldiv(long, long);
long long     llabs(long long);
lldiv_t       lldiv(long long, long long);
long          lrand48(void);
void         *malloc(size_t);
int           mblen(const char *, size_t);
size_t        mbstowcs(wchar_t *restrict, const char *restrict, size_t);
int           mbtowc(wchar_t *restrict, const char *restrict, size_t);
char         *mkdtemp(char *);
int           mkstemp(char *);
long          mrand48(void);
long          nrand48(unsigned short [3]);
int           posix_memalign(void **, size_t, size_t);
int           posix_openpt(int);
char         *ptsname(int);
int           putenv(char *);
void          qsort(void *, size_t, size_t, int (*)(const void *,
                  const void *));
int           rand(void);
int           rand_r(unsigned *);
long          random(void);
void         *realloc(void *, size_t);
char         *realpath(const char *restrict, char *restrict);
unsigned short *seed48(unsigned short [3]);
int           setenv(const char *, const char *, int);
void          setkey(const char *);
char         *setstate(char *);
void          srand(unsigned);
void          srand48(long);
void          srandom(unsigned);
double        strtod(const char *restrict, char **restrict);
float         strtof(const char *restrict, char **restrict);
long          strtol(const char *restrict, char **restrict, int);
long double   strtold(const char *restrict, char **restrict);
long long     strtoll(const char *restrict, char **restrict, int);
unsigned long strtoul(const char *restrict, char **restrict, int);
unsigned long long
              strtoull(const char *restrict, char **restrict, int);
int           system(const char *);
int           unlockpt(int);
int           unsetenv(const char *);
size_t        wcstombs(char *restrict, const wchar_t *restrict, size_t);
int           wctomb(char *, wchar_t);</pre> <p>Inclusion of the <i>&lt;stdlib.h&gt;</i> header may also make visible all symbols from <i>&lt;stddef.h&gt;</i>, <i>&lt;limits.h&gt;</i>, <i>&lt;math.h&gt;</i>, and <i>&lt;sys/wait.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;limits.h&gt;</b></i>, <i><b>&lt;math.h&gt;</b></i>, <i><b>&lt;stddef.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;sys_wait.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>, <i><i>_Exit</i>()</i>, <i><i>a64l</i>()</i>, <i><i>abort</i>()</i>, <i><i>abs</i>()</i>, <i><i>atexit</i>()</i>, <i><i>atof</i>()</i>, <i><i>atoi</i>()</i>, <i><i>atol</i>()</i>, <i><i>bsearch</i>()</i>, <i><i>calloc</i>()</i>, <i><i>div</i>()</i>, <i><i>drand48</i>()</i>, <i><i>exit</i>()</i>, <i><i>free</i>()</i>, <i><i>getenv</i>()</i>, <i><i>getsubopt</i>()</i>, <i><i>grantpt</i>()</i>, <i><i>initstate</i>()</i>, <i><i>labs</i>()</i>, <i><i>ldiv</i>()</i>, <i><i>malloc</i>()</i>, <i><i>mblen</i>()</i>, <i><i>mbstowcs</i>()</i>, <i><i>mbtowc</i>()</i>, <i><i>mkdtemp</i>()</i>, <i><i>posix_memalign</i>()</i>, <i><i>posix_openpt</i>()</i>, <i><i>ptsname</i>()</i>, <i><i>putenv</i>()</i>, <i><i>qsort</i>()</i>, <i><i>rand</i>()</i>, <i><i>realloc</i>()</i>, <i><i>realpath</i>()</i>, <i><i>setenv</i>()</i>, <i><i>setkey</i>()</i>, <i><i>strtod</i>()</i>, <i><i>strtol</i>()</i>, <i><i>strtoul</i>()</i>, <i><i>system</i>()</i>, <i><i>unlockpt</i>()</i>, <i><i>unsetenv</i>()</i>, <i><i>wcstombs</i>()</i>, <i><i>wctomb</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
