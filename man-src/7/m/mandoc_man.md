---
title: "mandoc_man(7)"
name: "mandoc_man"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mandoc_man/"
description: "man – legacy formatting language for manual pages"
---

<p><code>man</code> – legacy formatting language for manual pages</p> <h2>DESCRIPTION</h2>
<p>The <code>man</code> language was the standard formatting language for AT&amp;T UNIX manual pages from 1979 to 1989. Do not use it to write new manual pages: it is a purely presentational language and lacks support for semantic markup. Use the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) language, instead.</p>
<p>In a <code>man</code> document, lines beginning with the control character ‘.’ are called “macro lines”. The first word is the macro name. It usually consists of two capital letters. For a list of portable macros, see MACRO OVERVIEW. The words following the macro name are arguments to the macro.</p>
<p>Lines not beginning with the control character are called “text lines”. They provide free-form text to be printed; the formatting of the text depends on the respective processing context:</p> <pre>.SH Macro lines change control state.
Text lines are interpreted within the current state.</pre> <p>Many aspects of the basic syntax of the <code>man</code> language are based on the <a href="/docs/linux/man/7-roff/">roff</a>(7) language; see the <i>LANGUAGE SYNTAX</i> and <i>MACRO SYNTAX</i> sections in the <a href="/docs/linux/man/7-roff/">roff</a>(7) manual for details, in particular regarding comments, escape sequences, whitespace, and quoting.</p>
<p>Each <code>man</code> document starts with the <code>TH</code> macro specifying the document's name and section, followed by the NAME section formatted as follows:</p> <pre>.TH PROGNAME 1 1979-01-10
.SH NAME
\fBprogname\fR \(en one line about what it does</pre> <h2>MACRO OVERVIEW</h2>
<p>This overview is sorted such that macros of similar purpose are listed together. Deprecated and non-portable macros are not included in the overview, but can be found in the alphabetical reference below.</p> <h3>Page header and footer meta-data</h3>
<table> <tr> <td><code>TH</code></td> <td>set the title: <var>name section date</var> [<var>source</var> [<var>volume</var>]]</td> </tr> <tr> <td><code>AT</code></td> <td>display AT&amp;T UNIX version in the page footer (&lt;= 1 argument)</td> </tr> <tr> <td><code>UC</code></td> <td>display BSD version in the page footer (&lt;= 1 argument)</td> </tr>
</table> <h3>Sections and paragraphs</h3>
<table> <tr> <td><code>SH</code></td> <td>section header (one line)</td> </tr> <tr> <td><code>SS</code></td> <td>subsection header (one line)</td> </tr> <tr> <td><code>PP</code></td> <td>start an undecorated paragraph (no arguments)</td> </tr> <tr> <td><code>RS</code>, <code>RE</code></td> <td>reset the left margin: [<var>width</var>]</td> </tr> <tr> <td><code>IP</code></td> <td>indented paragraph: [<var>head</var> [<var>width</var>]]</td> </tr> <tr> <td><code>TP</code></td> <td>tagged paragraph: [<var>width</var>]</td> </tr> <tr> <td><code>PD</code></td> <td>set vertical paragraph distance: [<var>height</var>]</td> </tr> <tr> <td><code>in</code></td> <td>additional indent: [<var>width</var>]</td> </tr>
</table> <h3>Physical markup</h3>
<table> <tr> <td><code>B</code></td> <td>boldface font</td> </tr> <tr> <td><code>I</code></td> <td>italic font</td> </tr> <tr> <td><code>SB</code></td> <td>small boldface font</td> </tr> <tr> <td><code>SM</code></td> <td>small roman font</td> </tr> <tr> <td><code>BI</code></td> <td>alternate between boldface and italic fonts</td> </tr> <tr> <td><code>BR</code></td> <td>alternate between boldface and roman fonts</td> </tr> <tr> <td><code>IB</code></td> <td>alternate between italic and boldface fonts</td> </tr> <tr> <td><code>IR</code></td> <td>alternate between italic and roman fonts</td> </tr> <tr> <td><code>RB</code></td> <td>alternate between roman and boldface fonts</td> </tr> <tr> <td><code>RI</code></td> <td>alternate between roman and italic fonts</td> </tr>
</table> <h2>MACRO REFERENCE</h2>
<p>This section is a canonical reference to all macros, arranged alphabetically. For the scoping of individual macros, see MACRO SYNTAX.</p>
<dl> 
<dt><code>AT</code></dt> 
<dd>Sets the volume for the footer for compatibility with man pages from AT&amp;T UNIX releases. The optional arguments specify which release it is from. This macro is an extension that first appeared in 4.3BSD.</dd> 
<dt><code>B</code></dt> 
<dd>Text is rendered in bold face.</dd> 
<dt><code>BI</code></dt> 
<dd>Text is rendered alternately in bold face and italic. Thus, ‘.BI this word and that’ causes ‘this’ and ‘and’ to render in bold face, while ‘word’ and ‘that’ render in italics. Whitespace between arguments is omitted in output. <p>Example:</p>  <p><code>.BI bold italic bold italic</code></p> </dd> 
<dt><code>BR</code></dt> 
<dd>Text is rendered alternately in bold face and roman (the default font). Whitespace between arguments is omitted in output. See also <code>BI</code>.</dd> 
<dt><code>DT</code></dt> 
<dd>Restore the default tabulator positions. They are at intervals of 0.5 inches. This has no effect unless the tabulator positions were changed with the <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>ta</code> request.</dd> 
<dt><code>EE</code></dt> 
<dd>This is a non-standard Version 9 AT&amp;T UNIX extension later adopted by GNU. In <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), it does the same as the <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>fi</code> request (switch to fill mode).</dd> 
<dt><code>EX</code></dt> 
<dd>This is a non-standard Version 9 AT&amp;T UNIX extension later adopted by GNU. In <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), it does the same as the <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>nf</code> request (switch to no-fill mode).</dd> 
<dt><code>HP</code></dt> 
<dd>Begin a paragraph whose initial output line is left-justified, but subsequent output lines are indented, with the following syntax:  <p>.<code>HP</code> [<var>width</var>]</p> <p>The <var>width</var> argument is a <a href="/docs/linux/man/7-roff/">roff</a>(7) scaling width. If specified, it's saved for later paragraph left margins; if unspecified, the saved or default width is used.</p> <p>This macro is portable, but deprecated because it has no good representation in HTML output, usually ending up indistinguishable from <code>PP</code>.</p> </dd> 
<dt><code>I</code></dt> 
<dd>Text is rendered in italics.</dd> 
<dt><code>IB</code></dt> 
<dd>Text is rendered alternately in italics and bold face. Whitespace between arguments is omitted in output. See also <code>BI</code>.</dd> 
<dt><code>IP</code></dt> 
<dd>Begin an indented paragraph with the following syntax:  <p>.<code>IP</code> [<var>head</var> [<var>width</var>]]</p> <p>The <var>width</var> argument is a <a href="/docs/linux/man/7-roff/">roff</a>(7) scaling width defining the left margin. It's saved for later paragraph left-margins; if unspecified, the saved or default width is used.</p> <p>The <var>head</var> argument is used as a leading term, flushed to the left margin. This is useful for bulleted paragraphs and so on.</p> </dd> 
<dt><code>IR</code></dt> 
<dd>Text is rendered alternately in italics and roman (the default font). Whitespace between arguments is omitted in output. See also <code>BI</code>.</dd> 
<dt><code>LP</code></dt> 
<dd>A synonym for <code>PP</code>.</dd> 
<dt><code>ME</code></dt> 
<dd>End a mailto block started with <code>MT</code>. This is a non-standard GNU extension.</dd> 
<dt><code>MT</code></dt> 
<dd>Begin a mailto block. This is a non-standard GNU extension. It has the following syntax: <pre>.<code>MT</code> <var>address</var>
link description to be shown
.<code>ME</code></pre> </dd> 
<dt><code>OP</code></dt> 
<dd>Optional command-line argument. This is a non-standard DWB extension. It has the following syntax:  <p>.<code>OP</code> <var>key</var> [<var>value</var>]</p> <p>The <var>key</var> is usually a command-line flag and <var>value</var> its argument.</p> </dd> 
<dt><code>P</code></dt> 
<dd>This synonym for <code>PP</code> is an AT&amp;T System III UNIX extension later adopted by 4.3BSD.</dd> 
<dt><code>PD</code></dt> 
<dd>Specify the vertical space to be inserted before each new paragraph. <br/> The syntax is as follows:  <p>.<code>PD</code> [<var>height</var>]</p> <p>The <var>height</var> argument is a <a href="/docs/linux/man/7-roff/">roff</a>(7) scaling width. It defaults to <code>1v</code>. If the unit is omitted, <code>v</code> is assumed.</p> <p>This macro affects the spacing before any subsequent instances of <code>HP</code>, <code>IP</code>, <code>LP</code>, <code>P</code>, <code>PP</code>, <code>SH</code>, <code>SS</code>, <code>SY</code>, and <code>TP</code>.</p> </dd> 
<dt><code>PP</code></dt> 
<dd>Begin an undecorated paragraph. The scope of a paragraph is closed by a subsequent paragraph, sub-section, section, or end of file. The saved paragraph left-margin width is reset to the default.</dd> 
<dt><code>RB</code></dt> 
<dd>Text is rendered alternately in roman (the default font) and bold face. Whitespace between arguments is omitted in output. See also <code>BI</code>.</dd> 
<dt><code>RE</code></dt> 
<dd>Explicitly close out the scope of a prior <code>RS</code>. The default left margin is restored to the state before that <code>RS</code> invocation. <p>The syntax is as follows:</p>  <p>.<code>RE</code> [<var>level</var>]</p> <p>Without an argument, the most recent <code>RS</code> block is closed out. If <var>level</var> is 1, all open <code>RS</code> blocks are closed out. Otherwise, <var>level</var> − 1 nested <code>RS</code> blocks remain open.</p> </dd> 
<dt><code>RI</code></dt> 
<dd>Text is rendered alternately in roman (the default font) and italics. Whitespace between arguments is omitted in output. See also <code>BI</code>.</dd> 
<dt><code>RS</code></dt> 
<dd>Temporarily reset the default left margin. This has the following syntax:  <p>.<code>RS</code> [<var>width</var>]</p> <p>The <var>width</var> argument is a <a href="/docs/linux/man/7-roff/">roff</a>(7) scaling width. If not specified, the saved or default width is used.</p> <p>See also <code>RE</code>.</p> </dd> 
<dt><code>SB</code></dt> 
<dd>Text is rendered in small size (one point smaller than the default font) bold face. This macro is an extension that probably first appeared in SunOS 4.0 and was later adopted by GNU and by 4.4BSD.</dd> 
<dt><code>SH</code></dt> 
<dd>Begin a section. The scope of a section is only closed by another section or the end of file. The paragraph left-margin width is reset to the default.</dd> 
<dt><code>SM</code></dt> 
<dd>Text is rendered in small size (one point smaller than the default font).</dd> 
<dt><code>SS</code></dt> 
<dd>Begin a sub-section. The scope of a sub-section is closed by a subsequent sub-section, section, or end of file. The paragraph left-margin width is reset to the default.</dd> 
<dt><code>SY</code></dt> 
<dd>Begin a synopsis block with the following syntax: <pre>.<code>SY</code> <var>command</var>
<var>arguments</var>
.<code>YS</code></pre> <p>This is a non-standard GNU extension and very rarely used even in GNU manual pages. Formatting is similar to <code>IP</code>.</p> </dd> 
<dt><code>TH</code></dt> 
<dd>Set the name of the manual page for use in the page header and footer with the following syntax:  <p>.<code>TH</code> <var>name section date</var> [<var>source</var> [<var>volume</var>]]</p> <p>Conventionally, the document <var>name</var> is given in all caps. The <var>section</var> is usually a single digit, in a few cases followed by a letter. The recommended <var>date</var> format is <b>YYYY-MM-DD</b> as specified in the ISO-8601 standard; if the argument does not conform, it is printed verbatim. If the <var>date</var> is empty or not specified, the current date is used. The optional <var>source</var> string specifies the organisation providing the utility. When unspecified, <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) uses its <code>-Ios</code> argument. The <var>volume</var> string replaces the default volume title of the <var>section</var>.</p> <p>Examples:</p>  <p><code>.TH CVS 5 1992-02-12 GNU</code></p> </dd> 
<dt><code>TP</code></dt> 
<dd>Begin a paragraph where the head, if exceeding the indentation width, is followed by a newline; if not, the body follows on the same line after advancing to the indentation width. Subsequent output lines are indented. The syntax is as follows: <pre>.<code>TP</code> [<var>width</var>]
<var>head</var> \&quot; one line
<var>body</var></pre> <p>The <var>width</var> argument is a <a href="/docs/linux/man/7-roff/">roff</a>(7) scaling width. If specified, it's saved for later paragraph left-margins; if unspecified, the saved or default width is used.</p> </dd> 
<dt><code>TQ</code></dt> 
<dd>Like <code>TP</code>, except that no vertical spacing is inserted before the paragraph. This is a non-standard GNU extension and very rarely used even in GNU manual pages.</dd> 
<dt><code>UC</code></dt> 
<dd>Sets the volume for the footer for compatibility with man pages from BSD releases. The optional first argument specifies which release it is from. This macro is an extension that first appeared in 3BSD.</dd> 
<dt><code>UE</code></dt> 
<dd>End a uniform resource identifier block started with <code>UR</code>. This is a non-standard GNU extension.</dd> 
<dt><code>UR</code></dt> 
<dd>Begin a uniform resource identifier block. This is a non-standard GNU extension. It has the following syntax: <pre>.<code>UR</code> <var>uri</var>
link description to be shown
.<code>UE</code></pre> </dd> 
<dt><code>YS</code></dt> 
<dd>End a synopsis block started with <code>SY</code>. This is a non-standard GNU extension.</dd> 
<dt><code>in</code></dt> 
<dd>Indent relative to the current indentation:  <p>.<code>in</code> [<var>width</var>]</p> <p>If <var>width</var> is signed, the new offset is relative. Otherwise, it is absolute. This value is reset upon the next paragraph, section, or sub-section.</p> </dd>
</dl> <h2>MACRO SYNTAX</h2>
<p>The <code>man</code> macros are classified by scope: line scope or block scope. Line macros are only scoped to the current line (and, in some situations, the subsequent line). Block macros are scoped to the current line and subsequent lines until closed by another block macro.</p> <h3>Line Macros</h3>
<p>Line macros are generally scoped to the current line, with the body consisting of zero or more arguments. If a macro is scoped to the next line and the line arguments are empty, the next line, which must be text, is used instead. Thus:</p> <pre>.I
foo</pre> <p>is equivalent to ‘.I foo’. If next-line macros are invoked consecutively, only the last is used. If a next-line macro is followed by a non-next-line macro, an error is raised.</p>
<p>The syntax is as follows:</p> <pre>.YO [body...]
[body...]</pre> <table> <tr> <td><i>Macro</i></td> <td><i>Arguments</i></td> <td><i>Scope</i></td> <td><i>Notes</i></td> </tr> <tr> <td><code>AT</code></td> <td>&lt;=1</td> <td>current</td> <td></td> </tr> <tr> <td><code>B</code></td> <td>n</td> <td>next-line</td> <td></td> </tr> <tr> <td><code>BI</code></td> <td>n</td> <td>current</td> <td></td> </tr> <tr> <td><code>BR</code></td> <td>n</td> <td>current</td> <td></td> </tr> <tr> <td><code>DT</code></td> <td>0</td> <td>current</td> <td></td> </tr> <tr> <td><code>EE</code></td> <td>0</td> <td>current</td> <td>Version 9 AT&amp;T UNIX</td> </tr> <tr> <td><code>EX</code></td> <td>0</td> <td>current</td> <td>Version 9 AT&amp;T UNIX</td> </tr> <tr> <td><code>I</code></td> <td>n</td> <td>next-line</td> <td></td> </tr> <tr> <td><code>IB</code></td> <td>n</td> <td>current</td> <td></td> </tr> <tr> <td><code>IR</code></td> <td>n</td> <td>current</td> <td></td> </tr> <tr> <td><code>OP</code></td> <td>&gt;=1</td> <td>current</td> <td>DWB</td> </tr> <tr> <td><code>PD</code></td> <td>1</td> <td>current</td> <td></td> </tr> <tr> <td><code>RB</code></td> <td>n</td> <td>current</td> <td></td> </tr> <tr> <td><code>RI</code></td> <td>n</td> <td>current</td> <td></td> </tr> <tr> <td><code>SB</code></td> <td>n</td> <td>next-line</td> <td></td> </tr> <tr> <td><code>SM</code></td> <td>n</td> <td>next-line</td> <td></td> </tr> <tr> <td><code>TH</code></td> <td>&gt;1, &lt;6</td> <td>current</td> <td></td> </tr> <tr> <td><code>UC</code></td> <td>&lt;=1</td> <td>current</td> <td></td> </tr> <tr> <td><code>in</code></td> <td>1</td> <td>current</td> <td><a href="/docs/linux/man/7-roff/">roff</a>(7)</td> </tr>
</table> <h3>Block Macros</h3>
<p>Block macros comprise a head and body. As with in-line macros, the head is scoped to the current line and, in one circumstance, the next line (the next-line stipulations as in Line Macros apply here as well).</p>
<p>The syntax is as follows:</p> <pre>.YO [head...]
[head...]
[body...]</pre> <p>The closure of body scope may be to the section, where a macro is closed by <code>SH</code>; sub-section, closed by a section or <code>SS</code>; or paragraph, closed by a section, sub-section, <code>HP</code>, <code>IP</code>, <code>LP</code>, <code>P</code>, <code>PP</code>, <code>RE</code>, <code>SY</code>, or <code>TP</code>. No closure refers to an explicit block closing macro.</p>
<p>As a rule, block macros may not be nested; thus, calling a block macro while another block macro scope is open, and the open scope is not implicitly closed, is syntactically incorrect.</p>
<table> <tr> <td><i>Macro</i></td> <td><i>Arguments</i></td> <td><i>Head Scope</i></td> <td><i>Body Scope</i></td> <td><i>Notes</i></td> </tr> <tr> <td><code>HP</code></td> <td>&lt;2</td> <td>current</td> <td>paragraph</td> <td></td> </tr> <tr> <td><code>IP</code></td> <td>&lt;3</td> <td>current</td> <td>paragraph</td> <td></td> </tr> <tr> <td><code>LP</code></td> <td>0</td> <td>current</td> <td>paragraph</td> <td></td> </tr> <tr> <td><code>ME</code></td> <td>0</td> <td>none</td> <td>none</td> <td>GNU</td> </tr> <tr> <td><code>MT</code></td> <td>1</td> <td>current</td> <td>to ME</td> <td>GNU</td> </tr> <tr> <td><code>P</code></td> <td>0</td> <td>current</td> <td>paragraph</td> <td></td> </tr> <tr> <td><code>PP</code></td> <td>0</td> <td>current</td> <td>paragraph</td> <td></td> </tr> <tr> <td><code>RE</code></td> <td>&lt;=1</td> <td>current</td> <td>none</td> <td></td> </tr> <tr> <td><code>RS</code></td> <td>1</td> <td>current</td> <td>to RE</td> <td></td> </tr> <tr> <td><code>SH</code></td> <td>&gt;0</td> <td>next-line</td> <td>section</td> <td></td> </tr> <tr> <td><code>SS</code></td> <td>&gt;0</td> <td>next-line</td> <td>sub-section</td> <td></td> </tr> <tr> <td><code>SY</code></td> <td>1</td> <td>current</td> <td>to YS</td> <td>GNU</td> </tr> <tr> <td><code>TP</code></td> <td>n</td> <td>next-line</td> <td>paragraph</td> <td></td> </tr> <tr> <td><code>TQ</code></td> <td>n</td> <td>next-line</td> <td>paragraph</td> <td>GNU</td> </tr> <tr> <td><code>UE</code></td> <td>0</td> <td>current</td> <td>none</td> <td>GNU</td> </tr> <tr> <td><code>UR</code></td> <td>1</td> <td>current</td> <td>part</td> <td>GNU</td> </tr> <tr> <td><code>YS</code></td> <td>0</td> <td>none</td> <td>none</td> <td>GNU</td> </tr>
</table>
<p>If a block macro is next-line scoped, it may only be followed by in-line macros for decorating text.</p> <h3>Font handling</h3>
<p>In <code>man</code> documents, both Physical markup macros and <a href="/docs/linux/man/7-roff/">roff</a>(7) ‘<code>\f</code>’ font escape sequences can be used to choose fonts. In text lines, the effect of manual font selection by escape sequences only lasts until the next macro invocation; in macro lines, it only lasts until the end of the macro scope. Note that macros like <code>BR</code> open and close a font scope for each argument.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-man/">man</a>(1), <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), eqn(7), mandoc_char(7), <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7), <a href="/docs/linux/man/7-roff/">roff</a>(7), tbl(7)</p> <h2>HISTORY</h2>
<p>The <code>man</code> language first appeared as a macro package for the roff typesetting system in Version 7 AT&amp;T UNIX.</p>
<p>The stand-alone implementation that is part of the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) utility first appeared in OpenBSD 4.6.</p> <h2>AUTHORS</h2>
<p>Douglas McIlroy &lt;<a href="mailto:m.douglas.mcilroy@dartmouth.edu">m.douglas.mcilroy@dartmouth.edu</a>&gt; designed and implemented the original version of these macros, wrote the original version of this manual page, and was the first to use them when he edited volume 1 of the Version 7 AT&amp;T UNIX manual pages.</p>
<p>James Clark later rewrote the macros for groff. Eric S. Raymond &lt;<a href="mailto:esr@thyrsus.com">esr@thyrsus.com</a>&gt; and Werner Lemberg &lt;<a href="mailto:wl@gnu.org">wl@gnu.org</a>&gt; added the extended <code>man</code> macros to groff in 2007.</p>
<p>The <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) program and this <code>man</code> reference were written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt;.</p>
