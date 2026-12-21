---
title: "cflow(1)"
name: "cflow"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cflow/"
description: "cflow – generate a C-language flowgraph (DEVELOPMENT)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>cflow – generate a C-language flowgraph (<b>DEVELOPMENT</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>cflow [-r] [-d num] [-D name[=def]]... [-i incl] [-I dir]...
    [-U dir]... file...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>cflow</i> utility shall analyze a collection of object files or assembler, C-language, <i>lex</i>, or <i>yacc</i> source files, and attempt to build a graph, written to standard output, charting the external references.</p> <h2>OPTIONS</h2>
<p>The <i>cflow</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>, except that the order of the <b>-D</b>, <b>-I</b>, and <b>-U</b> options (which are identical to their interpretation by <i>c99</i>) is significant.</p>
<p>The following options shall be supported:</p>
<dl> 
<dt><b>-d </b><i>num</i></dt> 
<dd>Indicate the depth at which the flowgraph is cut off. The application shall ensure that the argument <i>num</i> is a decimal integer. By default this is a very large number (typically greater than 32000). Attempts to set the cut-off depth to a non-positive integer shall be ignored.</dd> 
<dt><b>-i </b><i>incl</i></dt> 
<dd>Increase the number of included symbols. The <i>incl</i> option-argument is one of the following characters:</dd>
</dl> <dl> 
<dt><i>x</i></dt> 
<dd>Include external and static data symbols. The default shall be to include only functions in the flowgraph.</dd> 
<dt>_</dt> 
<dd>(Underscore) Include names that begin with an &lt;underscore&gt;. The default shall be to exclude these functions (and data if <b>-i x</b> is used).</dd>
</dl> <dl> 
<dt><b>-r</b></dt> 
<dd>Reverse the caller:callee relationship, producing an inverted listing showing the callers of each function. The listing shall also be sorted in lexicographical order by callee.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>The pathname of a file for which a graph is to be generated. Filenames suffixed by <b>.l</b> shall shall be taken to be <i>lex</i> input, <b>.y</b> as <i>yacc</i> input, <b>.c</b> as <i>c99</i> input, and <b>.i</b> as the output of <i>c99</i> <b>-E</b>. Such files shall be processed as appropriate, determined by their suffix.</dd>
</dl> <p>Files suffixed by <b>.s</b> (conventionally assembler source) may have more limited information extracted from them.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>The input files shall be object files or assembler, C-language, <i>lex</i>, or <i>yacc</i> source files.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>cflow</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_COLLATE</i></dt> 
<dd>Determine the locale for the ordering of the output when the <b>-r</b> option is used.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The flowgraph written to standard output shall be formatted as follows:</p>
 <pre>&quot;%d %s:%s\n&quot;, &lt;<i>reference number</i>&gt;, &lt;<i>global</i>&gt;, &lt;<i>definition</i>&gt;</pre> <p>Each line of output begins with a reference (that is, line) number, followed by indentation of at least one column position per level. This is followed by the name of the global, a &lt;colon&gt;, and its definition. Normally globals are only functions not defined as an external or beginning with an &lt;underscore&gt;; see the OPTIONS section for the <b>-i</b> inclusion option. For information extracted from C-language source, the definition consists of an abstract type declaration (for example, <b>char *</b>) and, delimited by angle brackets, the name of the source file and the line number where the definition was found. Definitions extracted from object files indicate the filename and location counter under which the symbol appeared (for example, <i>text</i>).</p>
<p>Once a definition of a name has been written, subsequent references to that name contain only the reference number of the line where the definition can be found. For undefined references, only <b>&quot;&lt;&gt;&quot;</b> shall be written.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Files produced by <i>lex</i> and <i>yacc</i> cause the reordering of line number declarations, and this can confuse <i>cflow</i>. To obtain proper results, the input of <i>yacc</i> or <i>lex</i> must be directed to <i>cflow</i>.</p> <h2>EXAMPLES</h2>
<p>Given the following in <b>file.c</b>:</p>
 <pre>int i;
int f();
int g();
int h();
int
main()
{
    f();
    g();
    f();
}
int
f()
{
    i = h();
}</pre> <p>The command:</p>
 <pre>cflow -i x file.c</pre> <p>produces the output:</p>
 <pre>1 main: int(), &lt;file.c 6&gt;
2    f: int(), &lt;file.c 13&gt;
3        h: &lt;&gt;
4        i: int, &lt;file.c 1&gt;
5    g: &lt;&gt;</pre> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>c99</i></i>, <i><i>lex</i></i>, <i><i>yacc</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
