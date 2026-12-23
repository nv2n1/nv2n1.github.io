---
title: "string.h(7)"
name: "string-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-string-h/"
description: "string.h – string operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>string.h – string operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Some of the functionality described on this reference page extends the ISO C standard. Applications shall define the appropriate feature test macro (see the System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>) to enable the visibility of these symbols in this header.</p>
<p>The <i>&lt;string.h&gt;</i> header shall define NULL and <b>size_t</b> as described in <i>&lt;stddef.h&gt;</i>.</p>
<p>The <i>&lt;string.h&gt;</i> header shall define the <b>locale_t</b> type as described in <i>&lt;locale.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided for use with ISO C standard compilers.</p>
 <pre>void    *memccpy(void *restrict, const void *restrict, int, size_t);
void    *memchr(const void *, int, size_t);
int      memcmp(const void *, const void *, size_t);
void    *memcpy(void *restrict, const void *restrict, size_t);
void    *memmove(void *, const void *, size_t);
void    *memset(void *, int, size_t);
char    *stpcpy(char *restrict, const char *restrict);
char    *stpncpy(char *restrict, const char *restrict, size_t);
char    *strcat(char *restrict, const char *restrict);
char    *strchr(const char *, int);
int      strcmp(const char *, const char *);
int      strcoll(const char *, const char *);
int      strcoll_l(const char *, const char *, locale_t);
char    *strcpy(char *restrict, const char *restrict);
size_t   strcspn(const char *, const char *);
char    *strdup(const char *);
char    *strerror(int);
char    *strerror_l(int, locale_t);
int      strerror_r(int, char *, size_t);
size_t   strlen(const char *);
char    *strncat(char *restrict, const char *restrict, size_t);
int      strncmp(const char *, const char *, size_t);
char    *strncpy(char *restrict, const char *restrict, size_t);
char    *strndup(const char *, size_t);
size_t   strnlen(const char *, size_t);
char    *strpbrk(const char *, const char *);
char    *strrchr(const char *, int);
char    *strsignal(int);
size_t   strspn(const char *, const char *);
char    *strstr(const char *, const char *);
char    *strtok(char *restrict, const char *restrict);
char    *strtok_r(char *restrict, const char *restrict, char **restrict);
size_t   strxfrm(char *restrict, const char *restrict, size_t);
size_t   strxfrm_l(char *restrict, const char *restrict,
             size_t, locale_t);</pre> <p>Inclusion of the <i>&lt;string.h&gt;</i> header may also make visible all symbols from <i>&lt;stddef.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;locale.h&gt;</b></i>, <i><b>&lt;stddef.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>, <i><i>memccpy</i>()</i>, <i><i>memchr</i>()</i>, <i><i>memcmp</i>()</i>, <i><i>memcpy</i>()</i>, <i><i>memmove</i>()</i>, <i><i>memset</i>()</i>, <i><i>strcat</i>()</i>, <i><i>strchr</i>()</i>, <i><i>strcmp</i>()</i>, <i><i>strcoll</i>()</i>, <i><i>strcpy</i>()</i>, <i><i>strcspn</i>()</i>, <i><i>strdup</i>()</i>, <i><i>strerror</i>()</i>, <i><i>strlen</i>()</i>, <i><i>strncat</i>()</i>, <i><i>strncmp</i>()</i>, <i><i>strncpy</i>()</i>, <i><i>strpbrk</i>()</i>, <i><i>strrchr</i>()</i>, <i><i>strsignal</i>()</i>, <i><i>strspn</i>()</i>, <i><i>strstr</i>()</i>, <i><i>strtok</i>()</i>, <i><i>strxfrm</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
