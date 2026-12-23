---
title: "wordexp.h(7)"
name: "wordexp-h"
section: "7"
letter: "w"
url: "/docs/linux/man/7-wordexp-h/"
description: "wordexp.h – word-expansion types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>wordexp.h – word-expansion types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wordexp.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;wordexp.h&gt;</i> header shall define the structures and symbolic constants used by the <i>wordexp</i>() and <i>wordfree</i>() functions.</p>
<p>The <i>&lt;wordexp.h&gt;</i> header shall define the <b>wordexp_t</b> structure type, which shall include at least the following members:</p>
 <pre>size_t   we_wordc  Count of words matched by <i>words.</i>
char   **we_wordv  Pointer to list of expanded words.
size_t   we_offs   Slots to reserve at the beginning of <i>we_wordv.</i></pre> <p>The <i>&lt;wordexp.h&gt;</i> header shall define the following symbolic constants for use as flags for the <i>wordexp</i>() function:</p>
<dl> 
<dt>WRDE_APPEND</dt> 
<dd>Append words to those previously generated.</dd> 
<dt>WRDE_DOOFFS</dt> 
<dd>Number of null pointers to prepend to <i>we_wordv</i>.</dd> 
<dt>WRDE_NOCMD</dt> 
<dd>Fail if command substitution is requested.</dd> 
<dt>WRDE_REUSE</dt> 
<dd>The <i>pwordexp</i> argument was passed to a previous successful call to <i>wordexp</i>(), and has not been passed to <i>wordfree</i>(). The result is the same as if the application had called <i>wordfree</i>() and then called <i>wordexp</i>() without WRDE_REUSE.</dd> 
<dt>WRDE_SHOWERR</dt> 
<dd>Do not redirect <i>stderr</i> to <b>/dev/null</b>.</dd> 
<dt>WRDE_UNDEF</dt> 
<dd>Report error on an attempt to expand an undefined shell variable.</dd>
</dl>
<p>The <i>&lt;wordexp.h&gt;</i> header shall define the following symbolic constants as error return values:</p>
<dl> 
<dt>WRDE_BADCHAR</dt> 
<dd>One of the unquoted characters—&lt;newline&gt;, <b>'|'</b>, <b>'&amp;'</b>, <b>';'</b>, <b>'&lt;'</b>, <b>'&gt;'</b>, <b>'('</b>, <b>')'</b>, <b>'{'</b>, <b>'}'</b>—appears in <i>words</i> in an inappropriate context.</dd> 
<dt>WRDE_BADVAL</dt> 
<dd>Reference to undefined shell variable when WRDE_UNDEF is set in <i>flags</i>.</dd> 
<dt>WRDE_CMDSUB</dt> 
<dd>Command substitution requested when WRDE_NOCMD was set in <i>flags</i>.</dd> 
<dt>WRDE_NOSPACE</dt> 
<dd>Attempt to allocate memory failed.</dd> 
<dt>WRDE_SYNTAX</dt> 
<dd>Shell syntax error, such as unbalanced parentheses or unterminated string.</dd>
</dl>
<p>The <i>&lt;wordexp.h&gt;</i> header shall define the <b>size_t</b> type as described in <i>&lt;stddef.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int  wordexp(const char *restrict, wordexp_t *restrict, int);
void wordfree(wordexp_t *);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;stddef.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i>Section 2.6</i>, <i>Word Expansions</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
