---
title: "what(1)"
name: "what"
section: "1"
letter: "w"
url: "/docs/linux/man/1-what/"
description: "what – identify SCCS files (DEVELOPMENT)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>what – identify SCCS files (<b>DEVELOPMENT</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>what [-s] file...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>what</i> utility shall search the given files for all occurrences of the pattern that <i>get</i> (see <i><i>get</i></i>) substitutes for the %<b>Z</b>% keyword (<b>&quot;@(#)&quot;</b>) and shall write to standard output what follows until the first occurrence of one of the following:</p>
 <pre>&quot;   &gt;   newline   \   NUL</pre> <h2>OPTIONS</h2>
<p>The <i>what</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following option shall be supported:</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>Quit after finding the first occurrence of the pattern in each file.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>A pathname of a file to search.</dd>
</dl> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>The input files shall be of any file type.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>what</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The standard output shall consist of the following for each <i>file</i> operand:</p>
 <pre>&quot;%s:\n\t%s\n&quot;, &lt;<i>pathname</i>&gt;, &lt;<i>identification string</i>&gt;</pre> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt>0</dt> 
<dd>Any matches were found.</dd> 
<dt>1</dt> 
<dd>Otherwise.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The <i>what</i> utility is intended to be used in conjunction with the SCCS command <i>get</i>, which automatically inserts identifying information, but it can also be used where the information is inserted by any other means.</p>
<p>When the string <b>&quot;@(#)&quot;</b> is included in a library routine in a shared library, it might not be found in an <b>a.out</b> file using that library routine.</p> <h2>EXAMPLES</h2>
<p>If the C-language program in file <b>f.c</b> contains:</p>
 <pre>char ident[] = &quot;@(#)identification information&quot;;</pre> <p>and <b>f.c</b> is compiled to yield <b>f.o</b> and <b>a.out</b>, then the command:</p>
 <pre>what f.c f.o a.out</pre> <p>writes:</p>
 <pre>f.c:
    identification information
    ...
f.o:
    identification information
    ...
a.out:
    identification information
    ...</pre> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>get</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
