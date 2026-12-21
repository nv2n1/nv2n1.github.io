---

title: "gencat(1)"
name: "gencat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gencat/"
description: "gencat – generate a formatted message catalog"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>gencat – generate a formatted message catalog</p> <h2>SYNOPSIS</h2>
<pre><code>gencat catfile msgfile...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>gencat</i> utility shall merge the message text source file <i>msgfile</i> into a formatted message catalog <i>catfile</i>. The file <i>catfile</i> shall be created if it does not already exist. If <i>catfile</i> does exist, its messages shall be included in the new <i>catfile</i>. If set and message numbers collide, the new message text defined in <i>msgfile</i> shall replace the old message text currently contained in <i>catfile</i>.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>catfile</i></dt> 
<dd>A pathname of the formatted message catalog. If <b>'-'</b> is specified, standard output shall be used. The format of the message catalog produced is unspecified.</dd> 
<dt><i>msgfile</i></dt> 
<dd>A pathname of a message text source file. If <b>'-'</b> is specified for an instance of <i>msgfile</i>, standard input shall be used. The format of message text source files is defined in the EXTENDED DESCRIPTION section.</dd>
</dl> <h2>STDIN</h2>
<p>The standard input shall not be used unless a <i>msgfile</i> operand is specified as <b>'-'</b>.</p> <h2>INPUT FILES</h2>
<p>The input files shall be text files.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>gencat</i>:</p>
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
<p>The standard output shall not be used unless the <i>catfile</i> operand is specified as <b>'-'</b>.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>The content of a message text file shall be in the format defined as follows. Note that the fields of a message text source line are separated by a single &lt;blank&gt; character. Any other &lt;blank&gt; characters are considered to be part of the subsequent field.</p>
<dl> 
<dt><b>$set </b><i>n comment</i></dt> 
<dd>This line specifies the set identifier of the following messages until the next <b>$set</b> or end-of-file appears. The <i>n</i> denotes the set identifier, which is defined as a number in the range [1, {NL_SETMAX}] (see the <i>&lt;limits.h&gt;</i> header defined in the Base Definitions volume of POSIX.1‐2017). The application shall ensure that set identifiers are presented in ascending order within a single source file, but need not be contiguous. Any string following the set identifier shall be treated as a comment. If no <b>$set</b> directive is specified in a message text source file, all messages shall be located in an implementation-defined default message set NL_SETD (see the <i>&lt;nl_types.h&gt;</i> header defined in the Base Definitions volume of POSIX.1‐2017).</dd> 
<dt><b>$delset </b><i>n comment</i></dt> 
<dd>This line deletes message set <i>n</i> from an existing message catalog. The <i>n</i> denotes the set number [1, {NL_SETMAX}]. Any string following the set number shall be treated as a comment.</dd> 
<dt><b>$ </b><i>comment</i></dt> 
<dd>A line beginning with <b>'$'</b> followed by a &lt;blank&gt; shall be treated as a comment.</dd> 
<dt><i>m message-text</i></dt> 
<dd>The <i>m</i> denotes the message identifier, which is defined as a number in the range [1, {NL_MSGMAX}] (see the <i>&lt;limits.h&gt;</i> header). The <i>message-text</i> shall be stored in the message catalog with the set identifier specified by the last <b>$set</b> directive, and with message identifier <i>m</i>. If the <i>message-text</i> is empty, and a &lt;blank&gt; field separator is present, an empty string shall be stored in the message catalog. If a message source line has a message number, but neither a field separator nor <i>message-text</i>, the existing message with that number (if any) shall be deleted from the catalog. The application shall ensure that message identifiers are in ascending order within a single set, but need not be contiguous. The application shall ensure that the length of <i>message-text</i> is in the range [0, {NL_TEXTMAX}] (see the <i>&lt;limits.h&gt;</i> header).</dd> 
<dt><b>$quote </b><i>n</i></dt> 
<dd>This line specifies an optional quote character <i>c</i>, which can be used to surround <i>message-text</i> so that trailing &lt;space&gt; characters or null (empty) messages are visible in a message source line. By default, or if an empty <b>$quote</b> directive is supplied, no quoting of <i>message-text</i> shall be recognized.</dd>
</dl>
<p>Empty lines in a message text source file shall be ignored. The effects of lines starting with any character other than those defined above are implementation-defined.</p>
<p>Text strings can contain the special characters and escape sequences defined in the following table:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Description</b></td> <td style="text-align: center; border-right-style: solid;"><b>Symbol</b></td> <td style="text-align: center;"><b>Sequence</b></td> </tr> <tr> <td style="border-right-style: solid;">&lt;newline&gt;</td> <td style="border-right-style: solid;">NL(LF)</td> <td>\n</td> </tr> <tr> <td style="border-right-style: solid;">Horizontal-tab</td> <td style="border-right-style: solid;">HT</td> <td>\t</td> </tr> <tr> <td style="border-right-style: solid;">&lt;vertical-tab&gt;</td> <td style="border-right-style: solid;">VT</td> <td>\v</td> </tr> <tr> <td style="border-right-style: solid;">&lt;backspace&gt;</td> <td style="border-right-style: solid;">BS</td> <td>\b</td> </tr> <tr> <td style="border-right-style: solid;">&lt;carriage-return&gt;</td> <td style="border-right-style: solid;">CR</td> <td>\r</td> </tr> <tr> <td style="border-right-style: solid;">&lt;form-feed&gt;</td> <td style="border-right-style: solid;">FF</td> <td>\f</td> </tr> <tr> <td style="border-right-style: solid;">Backslash</td> <td style="border-right-style: solid;">\</td> <td>\\</td> </tr> <tr> <td style="border-right-style: solid;">Bit pattern</td> <td style="border-right-style: solid;">ddd</td> <td>\ddd</td> </tr>
</table>
<p>The escape sequence <b>&quot;\ddd&quot;</b> consists of &lt;backslash&gt; followed by one, two, or three octal digits, which shall be taken to specify the value of the desired character. If the character following a &lt;backslash&gt; is not one of those specified, the &lt;backslash&gt; shall be ignored.</p>
<p>A &lt;backslash&gt; followed by a &lt;newline&gt; is also used to continue a string on the following line. Thus, the following two lines describe a single message string:</p>
 <pre>1 This line continues \
to the next line</pre> <p>which shall be equivalent to:</p>
 <pre>1 This line continues to the next line</pre> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Message catalogs produced by <i>gencat</i> are binary encoded, meaning that their portability cannot be guaranteed between different types of machine. Thus, just as C programs need to be recompiled for each type of machine, so message catalogs must be recreated via <i>gencat</i>.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>iconv</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i><b>&lt;limits.h&gt;</b></i>, <i><b>&lt;nl_types.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
