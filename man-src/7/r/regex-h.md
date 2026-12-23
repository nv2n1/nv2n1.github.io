---
title: "regex.h(7)"
name: "regex-h"
section: "7"
letter: "r"
url: "/docs/linux/man/7-regex-h/"
description: "regex.h – regular expression matching types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>regex.h – regular expression matching types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;regex.h&gt;</i> header shall define the structures and symbolic constants used by the <i>regcomp</i>(), <i>regexec</i>(), <i>regerror</i>(), and <i>regfree</i>() functions.</p>
<p>The <i>&lt;regex.h&gt;</i> header shall define the <b>regex_t</b> structure type, which shall include at least the following member:</p>
 <pre>size_t    re_nsub    Number of parenthesized subexpressions.</pre> <p>The <i>&lt;regex.h&gt;</i> header shall define the <b>size_t</b> type as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;regex.h&gt;</i> header shall define the <b>regoff_t</b> type as a signed integer type that can hold the largest value that can be stored in either a <b>ptrdiff_t</b> type or a <b>ssize_t</b> type.</p>
<p>The <i>&lt;regex.h&gt;</i> header shall define the <b>regmatch_t</b> structure type, which shall include at least the following members:</p>
 <pre>regoff_t    rm_so    Byte offset from start of string
                     to start of substring.
regoff_t    rm_eo    Byte offset from start of string of the
                     first character after the end of substring.</pre> <p>The <i>&lt;regex.h&gt;</i> header shall define the following symbolic constants for the <i>cflags</i> parameter to the <i>regcomp</i>() function:</p>
<dl> 
<dt>REG_EXTENDED</dt> 
<dd>Use Extended Regular Expressions.</dd> 
<dt>REG_ICASE</dt> 
<dd>Ignore case in match.</dd> 
<dt>REG_NOSUB</dt> 
<dd>Report only success or fail in <i>regexec</i>().</dd> 
<dt>REG_NEWLINE</dt> 
<dd>Change the handling of &lt;newline&gt;.</dd>
</dl>
<p>The <i>&lt;regex.h&gt;</i> header shall define the following symbolic constants for the <i>eflags</i> parameter to the <i>regexec</i>() function:</p>
<dl> 
<dt>REG_NOTBOL</dt> 
<dd>The &lt;circumflex&gt; character (<b>'^'</b>), when taken as a special character, does not match the beginning of <i>string</i>.</dd> 
<dt>REG_NOTEOL</dt> 
<dd>The &lt;dollar-sign&gt; (<b>'$'</b>), when taken as a special character, does not match the end of <i>string</i>.</dd>
</dl>
<p>The <i>&lt;regex.h&gt;</i> header shall define the following symbolic constants as error return values:</p>
<dl> 
<dt>REG_NOMATCH</dt> 
<dd><i>regexec</i>() failed to match.</dd> 
<dt>REG_BADPAT</dt> 
<dd>Invalid regular expression.</dd> 
<dt>REG_ECOLLATE</dt> 
<dd>Invalid collating element referenced.</dd> 
<dt>REG_ECTYPE</dt> 
<dd>Invalid character class type referenced.</dd> 
<dt>REG_EESCAPE</dt> 
<dd>Trailing &lt;backslash&gt; character in pattern.</dd> 
<dt>REG_ESUBREG</dt> 
<dd>Number in \<i>digit</i> invalid or in error.</dd> 
<dt>REG_EBRACK</dt> 
<dd><b>&quot;[]&quot;</b> imbalance.</dd> 
<dt>REG_EPAREN</dt> 
<dd><b>&quot;\(\)&quot;</b> or <b>&quot;()&quot;</b> imbalance.</dd> 
<dt>REG_EBRACE</dt> 
<dd><b>&quot;\{\}&quot;</b> imbalance.</dd> 
<dt>REG_BADBR</dt> 
<dd>Content of <b>&quot;\{\}&quot;</b> invalid: not a number, number too large, more than two numbers, first larger than second.</dd> 
<dt>REG_ERANGE</dt> 
<dd>Invalid endpoint in range expression.</dd> 
<dt>REG_ESPACE</dt> 
<dd>Out of memory.</dd> 
<dt>REG_BADRPT</dt> 
<dd><b>'?'</b>, <b>'*'</b>, or <b>'+'</b> not preceded by valid regular expression.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int    regcomp(regex_t *restrict, const char *restrict, int);
size_t regerror(int, const regex_t *restrict, char *restrict, size_t);
int    regexec(const regex_t *restrict, const char *restrict, size_t,
           regmatch_t [restrict], int);
void   regfree(regex_t *);</pre> <p>The implementation may define additional macros or constants using names beginning with REG_.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>regcomp</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
