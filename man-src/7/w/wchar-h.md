---
title: "wchar.h(7)"
name: "wchar-h"
section: "7"
letter: "w"
url: "/docs/linux/man/7-wchar-h/"
description: "wchar.h – wide-character handling"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>wchar.h – wide-character handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Some of the functionality described on this reference page extends the ISO C standard. Applications shall define the appropriate feature test macro (see the System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>) to enable the visibility of these symbols in this header.</p>
<p>The <i>&lt;wchar.h&gt;</i> header shall define the following types:</p>
<dl> 
<dt><b>FILE</b></dt> 
<dd>As described in <i>&lt;stdio.h&gt;</i>.</dd> 
<dt><b>locale_t</b></dt> 
<dd>As described in <i>&lt;locale.h&gt;</i>.</dd> 
<dt><b>mbstate_t</b></dt> 
<dd>An object type other than an array type that can hold the conversion state information necessary to convert between sequences of (possibly multi-byte) characters and wide characters. If a codeset is being used such that an <b>mbstate_t</b> needs to preserve more than two levels of reserved state, the results are unspecified.</dd> 
<dt><b>size_t</b></dt> 
<dd>As described in <i>&lt;stddef.h&gt;</i>.</dd> 
<dt><b>va_list</b></dt> 
<dd>As described in <i>&lt;stdarg.h&gt;</i>.</dd> 
<dt><b>wchar_t</b></dt> 
<dd>As described in <i>&lt;stddef.h&gt;</i>.</dd> 
<dt><b>wctype_t</b></dt> 
<dd>A scalar type of a data object that can hold values which represent locale-specific character classification.</dd> 
<dt><b>wint_t</b></dt> 
<dd>An integer type capable of storing any valid value of <b>wchar_t</b> or WEOF.</dd>
</dl>
<p>The tag <b>tm</b> shall be declared as naming an incomplete structure type, the contents of which are described in the <i>&lt;time.h&gt;</i> header.</p>
<p>The implementation shall support one or more programming environments in which the width of <b>wint_t</b> is no greater than the width of type <b>long</b>. The names of these programming environments can be obtained using the <i>confstr</i>() function or the <i>getconf</i> utility.</p>
<p>The <i>&lt;wchar.h&gt;</i> header shall define the following macros:</p>
<dl> 
<dt>WCHAR_MAX</dt> 
<dd>As described in <i>&lt;stdint.h&gt;</i>.</dd> 
<dt>WCHAR_MIN</dt> 
<dd>As described in <i>&lt;stdint.h&gt;</i>.</dd> 
<dt>WEOF</dt> 
<dd>Constant expression of type <b>wint_t</b> that is returned by several WP functions to indicate end-of-file.</dd> 
<dt>NULL</dt> 
<dd>As described in <i>&lt;stddef.h&gt;</i>.</dd>
</dl>
<p>Inclusion of the <i>&lt;wchar.h&gt;</i> header may make visible all symbols from the headers <i>&lt;ctype.h&gt;</i>, <i>&lt;string.h&gt;</i>, <i>&lt;stdarg.h&gt;</i>, <i>&lt;stddef.h&gt;</i>, <i>&lt;stdio.h&gt;</i>, <i>&lt;stdlib.h&gt;</i>, and <i>&lt;time.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided for use with ISO C standard compilers. Arguments to functions in this list can point to arrays containing <b>wchar_t</b> values that do not correspond to members of the character set of the current locale. Such values shall be processed according to the specified semantics, unless otherwise stated.</p>
 <pre>wint_t        btowc(int);
wint_t        fgetwc(FILE *);
wchar_t      *fgetws(wchar_t *restrict, int, FILE *restrict);
wint_t        fputwc(wchar_t, FILE *);
int           fputws(const wchar_t *restrict, FILE *restrict);
int           fwide(FILE *, int);
int           fwprintf(FILE *restrict, const wchar_t *restrict, ...);
int           fwscanf(FILE *restrict, const wchar_t *restrict, ...);
wint_t        getwc(FILE *);
wint_t        getwchar(void);
int           iswalnum(wint_t);
int           iswalpha(wint_t);
int           iswcntrl(wint_t);
int           iswctype(wint_t, wctype_t);
int           iswdigit(wint_t);
int           iswgraph(wint_t);
int           iswlower(wint_t);
int           iswprint(wint_t);
int           iswpunct(wint_t);
int           iswspace(wint_t);
int           iswupper(wint_t);
int           iswxdigit(wint_t);
size_t        mbrlen(const char *restrict, size_t, mbstate_t *restrict);
size_t        mbrtowc(wchar_t *restrict, const char *restrict, size_t,
                  mbstate_t *restrict);
int           mbsinit(const mbstate_t *);
size_t        mbsnrtowcs(wchar_t *restrict, const char **restrict,
                  size_t, size_t, mbstate_t *restrict);
size_t        mbsrtowcs(wchar_t *restrict, const char **restrict, size_t,
                  mbstate_t *restrict);
FILE         *open_wmemstream(wchar_t **, size_t *);
wint_t        putwc(wchar_t, FILE *);
wint_t        putwchar(wchar_t);
int           swprintf(wchar_t *restrict, size_t,
                  const wchar_t *restrict, ...);
int           swscanf(const wchar_t *restrict,
                  const wchar_t *restrict, ...);
wint_t        towlower(wint_t);
wint_t        towupper(wint_t);
wint_t        ungetwc(wint_t, FILE *);
int           vfwprintf(FILE *restrict, const wchar_t *restrict, va_list);
int           vfwscanf(FILE *restrict, const wchar_t *restrict, va_list);
int           vswprintf(wchar_t *restrict, size_t,
                  const wchar_t *restrict, va_list);
int           vswscanf(const wchar_t *restrict, const wchar_t *restrict,
                  va_list);
int           vwprintf(const wchar_t *restrict, va_list);
int           vwscanf(const wchar_t *restrict, va_list);
wchar_t      *wcpcpy(wchar_t *restrict, const wchar_t *restrict);
wchar_t      *wcpncpy(wchar_t *restrict, const wchar_t *restrict, size_t);
size_t        wcrtomb(char *restrict, wchar_t, mbstate_t *restrict);
int           wcscasecmp(const wchar_t *, const wchar_t *);
int           wcscasecmp_l(const wchar_t *, const wchar_t *, locale_t);
wchar_t      *wcscat(wchar_t *restrict, const wchar_t *restrict);
wchar_t      *wcschr(const wchar_t *, wchar_t);
int           wcscmp(const wchar_t *, const wchar_t *);
int           wcscoll(const wchar_t *, const wchar_t *);
int           wcscoll_l(const wchar_t *, const wchar_t *, locale_t);
wchar_t      *wcscpy(wchar_t *restrict, const wchar_t *restrict);
size_t        wcscspn(const wchar_t *, const wchar_t *);
wchar_t      *wcsdup(const wchar_t *);
size_t        wcsftime(wchar_t *restrict, size_t,
                  const wchar_t *restrict, const struct tm *restrict);
size_t        wcslen(const wchar_t *);
int           wcsncasecmp(const wchar_t *, const wchar_t *, size_t);
int           wcsncasecmp_l(const wchar_t *, const wchar_t *, size_t,
                  locale_t);
wchar_t      *wcsncat(wchar_t *restrict, const wchar_t *restrict, size_t);
int           wcsncmp(const wchar_t *, const wchar_t *, size_t);
wchar_t      *wcsncpy(wchar_t *restrict, const wchar_t *restrict, size_t);
size_t        wcsnlen(const wchar_t *, size_t);
size_t        wcsnrtombs(char *restrict, const wchar_t **restrict, size_t,
                  size_t, mbstate_t *restrict);
wchar_t      *wcspbrk(const wchar_t *, const wchar_t *);
wchar_t      *wcsrchr(const wchar_t *, wchar_t);
size_t        wcsrtombs(char *restrict, const wchar_t **restrict,
                  size_t, mbstate_t *restrict);
size_t        wcsspn(const wchar_t *, const wchar_t *);
wchar_t      *wcsstr(const wchar_t *restrict, const wchar_t *restrict);
double        wcstod(const wchar_t *restrict, wchar_t **restrict);
float         wcstof(const wchar_t *restrict, wchar_t **restrict);
wchar_t      *wcstok(wchar_t *restrict, const wchar_t *restrict,
                  wchar_t **restrict);
long          wcstol(const wchar_t *restrict, wchar_t **restrict, int);
long double   wcstold(const wchar_t *restrict, wchar_t **restrict);
long long     wcstoll(const wchar_t *restrict, wchar_t **restrict, int);
unsigned long wcstoul(const wchar_t *restrict, wchar_t **restrict, int);
unsigned long long
              wcstoull(const wchar_t *restrict, wchar_t **restrict, int);
int           wcswidth(const wchar_t *, size_t);
size_t        wcsxfrm(wchar_t *restrict, const wchar_t *restrict, size_t);
size_t        wcsxfrm_l(wchar_t *restrict, const wchar_t *restrict,
                  size_t, locale_t);
int           wctob(wint_t);
wctype_t      wctype(const char *);
int           wcwidth(wchar_t);
wchar_t      *wmemchr(const wchar_t *, wchar_t, size_t);
int           wmemcmp(const wchar_t *, const wchar_t *, size_t);
wchar_t      *wmemcpy(wchar_t *restrict, const wchar_t *restrict, size_t);
wchar_t      *wmemmove(wchar_t *, const wchar_t *, size_t);
wchar_t      *wmemset(wchar_t *, wchar_t, size_t);
int           wprintf(const wchar_t *restrict, ...);
int           wscanf(const wchar_t *restrict, ...);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The <i>iswblank</i>() function was a late addition to the ISO C standard and was introduced at the same time as the ISO C standard introduced <i>&lt;wctype.h&gt;</i>, which contains all of the <i>isw*</i>() functions. The Open Group Base Specifications had previously aligned with the MSE working draft and had introduced the rest of the <i>isw*</i>() functions into <i>&lt;wchar.h&gt;</i>. For backwards-compatibility, the original set of <i>isw*</i>() functions, without <i>iswblank</i>(), are permitted (as part of the XSI option) in <i>&lt;wchar.h&gt;</i>. For maximum portability, applications should include <i>&lt;wctype.h&gt;</i> in order to obtain declarations for the <i>isw*</i>() functions. This compatibility has been made obsolescent.</p> <h2>RATIONALE</h2>
<p>In the ISO C standard, the symbols referenced as XSI extensions are in <i>&lt;wctype.h&gt;</i>. Their presence here is thus an extension.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;ctype.h&gt;</b></i>, <i><b>&lt;locale.h&gt;</b></i>, <i><b>&lt;stdarg.h&gt;</b></i>, <i><b>&lt;stddef.h&gt;</b></i>, <i><b>&lt;stdint.h&gt;</b></i>, <i><b>&lt;stdio.h&gt;</b></i>, <i><b>&lt;stdlib.h&gt;</b></i>, <i><b>&lt;string.h&gt;</b></i>, <i><b>&lt;time.h&gt;</b></i>, <i><b>&lt;wctype.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>, <i><i>btowc</i>()</i>, <i><i>confstr</i>()</i>, <i><i>fgetwc</i>()</i>, <i><i>fgetws</i>()</i>, <i><i>fputwc</i>()</i>, <i><i>fputws</i>()</i>, <i><i>fwide</i>()</i>, <i><i>fwprintf</i>()</i>, <i><i>fwscanf</i>()</i>, <i><i>getwc</i>()</i>, <i><i>getwchar</i>()</i>, <i><i>iswalnum</i>()</i>, <i><i>iswalpha</i>()</i>, <i><i>iswcntrl</i>()</i>, <i><i>iswctype</i>()</i>, <i><i>iswdigit</i>()</i>, <i><i>iswgraph</i>()</i>, <i><i>iswlower</i>()</i>, <i><i>iswprint</i>()</i>, <i><i>iswpunct</i>()</i>, <i><i>iswspace</i>()</i>, <i><i>iswupper</i>()</i>, <i><i>iswxdigit</i>()</i>, <i><i>mbrlen</i>()</i>, <i><i>mbrtowc</i>()</i>, <i><i>mbsinit</i>()</i>, <i><i>mbsrtowcs</i>()</i>, <i><i>open_memstream</i>()</i>, <i><i>putwc</i>()</i>, <i><i>putwchar</i>()</i>, <i><i>towlower</i>()</i>, <i><i>towupper</i>()</i>, <i><i>ungetwc</i>()</i>, <i><i>vfwprintf</i>()</i>, <i><i>vfwscanf</i>()</i>, <i><i>wcrtomb</i>()</i>, <i><i>wcscasecmp</i>()</i>, <i><i>wcscat</i>()</i>, <i><i>wcschr</i>()</i>, <i><i>wcscmp</i>()</i>, <i><i>wcscoll</i>()</i>, <i><i>wcscpy</i>()</i>, <i><i>wcscspn</i>()</i>, <i><i>wcsdup</i>()</i>, <i><i>wcsftime</i>()</i>, <i><i>wcslen</i>()</i>, <i><i>wcsncat</i>()</i>, <i><i>wcsncmp</i>()</i>, <i><i>wcsncpy</i>()</i>, <i><i>wcspbrk</i>()</i>, <i><i>wcsrchr</i>()</i>, <i><i>wcsrtombs</i>()</i>, <i><i>wcsspn</i>()</i>, <i><i>wcsstr</i>()</i>, <i><i>wcstod</i>()</i>, <i><i>wcstok</i>()</i>, <i><i>wcstol</i>()</i>, <i><i>wcstoul</i>()</i>, <i><i>wcswidth</i>()</i>, <i><i>wcsxfrm</i>()</i>, <i><i>wctob</i>()</i>, <i><i>wctype</i>()</i>, <i><i>wcwidth</i>()</i>, <i><i>wmemchr</i>()</i>, <i><i>wmemcmp</i>()</i>, <i><i>wmemcpy</i>()</i>, <i><i>wmemmove</i>()</i>, <i><i>wmemset</i>()</i></p>
<p>The Shell and Utilities volume of POSIX.1‐2017, <i><i>getconf</i></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
