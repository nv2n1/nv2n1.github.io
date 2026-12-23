---
title: "mandoc_mdoc(7)"
name: "mandoc_mdoc"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mandoc_mdoc/"
description: "mdoc – semantic markup language for formatting manual pages"
---

<p><code>mdoc</code> – semantic markup language for formatting manual pages</p> <h2>DESCRIPTION</h2>
<p>The <code>mdoc</code> language supports authoring of manual pages for the <a href="/docs/linux/man/1-man/">man</a>(1) utility by allowing semantic annotations of words, phrases, page sections and complete manual pages. Such annotations are used by formatting tools to achieve a uniform presentation across all manuals written in <code>mdoc</code>, and to support hyperlinking if supported by the output medium.</p>
<p>This reference document describes the structure of manual pages and the syntax and usage of the <code>mdoc</code> language. The reference implementation of a parsing and formatting tool is <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1); the COMPATIBILITY section describes compatibility with other implementations.</p>
<p>In an <code>mdoc</code> document, lines beginning with the control character ‘.’ are called “macro lines”. The first word is the macro name. It consists of two or three letters. Most macro names begin with a capital letter. For a list of available macros, see MACRO OVERVIEW. The words following the macro name are arguments to the macro, optionally including the names of other, callable macros; see MACRO SYNTAX for details.</p>
<p>Lines not beginning with the control character are called “text lines”. They provide free-form text to be printed; the formatting of the text depends on the respective processing context:</p> <pre>.Sh Macro lines change control state.
Text lines are interpreted within the current state.</pre> <p>Many aspects of the basic syntax of the <code>mdoc</code> language are based on the <a href="/docs/linux/man/7-roff/">roff</a>(7) language; see the <i>LANGUAGE SYNTAX</i> and <i>MACRO SYNTAX</i> sections in the <a href="/docs/linux/man/7-roff/">roff</a>(7) manual for details, in particular regarding comments, escape sequences, whitespace, and quoting. However, using <a href="/docs/linux/man/7-roff/">roff</a>(7) requests in <code>mdoc</code> documents is discouraged; <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) supports some of them merely for backward compatibility.</p> <h2>MANUAL STRUCTURE</h2>
<p>A well-formed <code>mdoc</code> document consists of a document prologue followed by one or more sections.</p>
<p>The prologue, which consists of the <code>Dd</code>, <code>Dt</code>, and <code>Os</code> macros in that order, is required for every document.</p>
<p>The first section (sections are denoted by <code>Sh</code>) must be the NAME section, consisting of at least one <code>Nm</code> followed by <code>Nd</code>.</p>
<p>Following that, convention dictates specifying at least the <i>SYNOPSIS</i> and <i>DESCRIPTION</i> sections, although this varies between manual sections.</p>
<p>The following is a well-formed skeleton <code>mdoc</code> file for a utility &quot;progname&quot;:</p> <pre>.Dd $Mdocdate$
.Dt PROGNAME section
.Os
.Sh NAME
.Nm progname
.Nd one line about what it does
.\&quot; .Sh LIBRARY
.\&quot; For sections 2, 3, and 9 only.
.\&quot; Not used in OpenBSD.
.Sh SYNOPSIS
.Nm progname
.Op Fl options
.Ar
.Sh DESCRIPTION
The
.Nm
utility processes files ...
.\&quot; .Sh CONTEXT
.\&quot; For section 9 functions only.
.\&quot; .Sh IMPLEMENTATION NOTES
.\&quot; Not used in OpenBSD.
.\&quot; .Sh RETURN VALUES
.\&quot; For sections 2, 3, and 9 function return values only.
.\&quot; .Sh ENVIRONMENT
.\&quot; For sections 1, 6, 7, and 8 only.
.\&quot; .Sh FILES
.\&quot; .Sh EXIT STATUS
.\&quot; For sections 1, 6, and 8 only.
.\&quot; .Sh EXAMPLES
.\&quot; .Sh DIAGNOSTICS
.\&quot; For sections 1, 4, 6, 7, 8, and 9 printf/stderr messages only.
.\&quot; .Sh ERRORS
.\&quot; For sections 2, 3, 4, and 9 errno settings only.
.\&quot; .Sh SEE ALSO
.\&quot; .Xr foobar 1
.\&quot; .Sh STANDARDS
.\&quot; .Sh HISTORY
.\&quot; .Sh AUTHORS
.\&quot; .Sh CAVEATS
.\&quot; .Sh BUGS
.\&quot; .Sh SECURITY CONSIDERATIONS
.\&quot; Not used in OpenBSD.</pre> <p>The sections in an <code>mdoc</code> document are conventionally ordered as they appear above. Sections should be composed as follows:</p>
<dl> 
<dt><i>NAME</i></dt> 
<dd>The name(s) and a one line description of the documented material. The syntax for this as follows: <pre>.Nm name0 ,
.Nm name1 ,
.Nm name2
.Nd a one line description</pre> <p>Multiple ‘Nm’ names should be separated by commas.</p> <p>The <code>Nm</code> macro(s) must precede the <code>Nd</code> macro.</p> <p>See <code>Nm</code> and <code>Nd</code>.</p> </dd> 
<dt><i>LIBRARY</i></dt> 
<dd>The name of the library containing the documented material, which is assumed to be a function in a section 2, 3, or 9 manual. The syntax for this is as follows: <pre>.Lb libarm</pre> <p>See <code>Lb</code>.</p> </dd> 
<dt><i>SYNOPSIS</i></dt> 
<dd>Documents the utility invocation syntax, function call syntax, or device configuration. <p>For the first, utilities (sections 1, 6, and 8), this is generally structured as follows:</p> <pre>.Nm bar
.Op Fl v
.Op Fl o Ar file
.Op Ar
.Nm foo
.Op Fl v
.Op Fl o Ar file
.Op Ar</pre> <p>Commands should be ordered alphabetically.</p> <p>For the second, function calls (sections 2, 3, 9):</p> <pre>.In header.h
.Vt extern const char *global;
.Ft &quot;char *&quot;
.Fn foo &quot;const char *src&quot;
.Ft &quot;char *&quot;
.Fn bar &quot;const char *src&quot;</pre> <p>Ordering of <code>In</code>, <code>Vt</code>, <code>Fn</code>, and <code>Fo</code> macros should follow C header-file conventions.</p> <p>And for the third, configurations (section 4):</p> <pre>.Cd &quot;it* at isa? port 0x2e&quot;
.Cd &quot;it* at isa? port 0x4e&quot;</pre> <p>Manuals not in these sections generally don't need a <i>SYNOPSIS</i>.</p> <p>Some macros are displayed differently in the <i>SYNOPSIS</i> section, particularly <code>Nm</code>, <code>Cd</code>, <code>Fd</code>, <code>Fn</code>, <code>Fo</code>, <code>In</code>, <code>Vt</code>, and <code>Ft</code>. All of these macros are output on their own line. If two such dissimilar macros are pairwise invoked (except for <code>Ft</code> before <code>Fo</code> or <code>Fn</code>), they are separated by a vertical space, unless in the case of <code>Fo</code>, <code>Fn</code>, and <code>Ft</code>, which are always separated by vertical space.</p> <p>When text and macros following an <code>Nm</code> macro starting an input line span multiple output lines, all output lines but the first will be indented to align with the text immediately following the <code>Nm</code> macro, up to the next <code>Nm</code>, <code>Sh</code>, or <code>Ss</code> macro or the end of an enclosing block, whichever comes first.</p> </dd> 
<dt><i>DESCRIPTION</i></dt> 
<dd>This begins with an expansion of the brief, one line description in <i>NAME</i>: <pre>The
.Nm
utility does this, that, and the other.</pre> <p>It usually follows with a breakdown of the options (if documenting a command), such as:</p> <pre>The options are as follows:
.Bl -tag -width Ds
.It Fl v
Print verbose information.
.El</pre> <p>List the options in alphabetical order, uppercase before lowercase for each letter and with no regard to whether an option takes an argument. Put digits in ascending order before all letter options.</p> <p>Manuals not documenting a command won't include the above fragment.</p> <p>Since the <i>DESCRIPTION</i> section usually contains most of the text of a manual, longer manuals often use the <code>Ss</code> macro to form subsections. In very long manuals, the <i>DESCRIPTION</i> may be split into multiple sections, each started by an <code>Sh</code> macro followed by a non-standard section name, and each having several subsections, like in the present <code>mdoc</code> manual.</p> </dd> 
<dt><i>CONTEXT</i></dt> 
<dd>This section lists the contexts in which functions can be called in section 9. The contexts are autoconf, process, or interrupt.</dd> 
<dt><i>IMPLEMENTATION NOTES</i></dt> 
<dd>Implementation-specific notes should be kept here. This is useful when implementing standard functions that may have side effects or notable algorithmic implications.</dd> 
<dt><i>RETURN VALUES</i></dt> 
<dd>This section documents the return values of functions in sections 2, 3, and 9. <p>See <code>Rv</code>.</p> </dd> 
<dt><i>ENVIRONMENT</i></dt> 
<dd>Lists the environment variables used by the utility, and explains the syntax and semantics of their values. The <a href="/docs/linux/man/7-environ/">environ</a>(7) manual provides examples of typical content and formatting. <p>See <code>Ev</code>.</p> </dd> 
<dt><i>FILES</i></dt> 
<dd>Documents files used. It's helpful to document both the file name and a short description of how the file is used (created, modified, etc.). <p>See <code>Pa</code>.</p> </dd> 
<dt><i>EXIT STATUS</i></dt> 
<dd>This section documents the command exit status for section 1, 6, and 8 utilities. Historically, this information was described in <i>DIAGNOSTICS</i>, a practise that is now discouraged. <p>See <code>Ex</code>.</p> </dd> 
<dt><i>EXAMPLES</i></dt> 
<dd>Example usages. This often contains snippets of well-formed, well-tested invocations. Make sure that examples work properly!</dd> 
<dt><i>DIAGNOSTICS</i></dt> 
<dd>Documents error messages. In section 4 and 9 manuals, these are usually messages printed by the kernel to the console and to the kernel log. In section 1, 6, 7, and 8, these are usually messages printed by userland programs to the standard error output. <p>Historically, this section was used in place of <i>EXIT STATUS</i> for manuals in sections 1, 6, and 8; however, this practise is discouraged.</p> <p>See <code>Bl</code> <code>-diag</code>.</p> </dd> 
<dt><i>ERRORS</i></dt> 
<dd>Documents errno(2) settings in sections 2, 3, 4, and 9. <p>See <code>Er</code>.</p> </dd> 
<dt><i>SEE ALSO</i></dt> 
<dd>References other manuals with related topics. This section should exist for most manuals. Cross-references should conventionally be ordered first by section, then alphabetically (ignoring case). <p>References to other documentation concerning the topic of the manual page, for example authoritative books or journal articles, may also be provided in this section.</p> <p>See <code>Rs</code> and <code>Xr</code>.</p> </dd> 
<dt><i>STANDARDS</i></dt> 
<dd>References any standards implemented or used. If not adhering to any standards, the <i>HISTORY</i> section should be used instead. <p>See <code>St</code>.</p> </dd> 
<dt><i>HISTORY</i></dt> 
<dd>A brief history of the subject, including where it was first implemented, and when it was ported to or reimplemented for the operating system at hand.</dd> 
<dt><i>AUTHORS</i></dt> 
<dd>Credits to the person or persons who wrote the code and/or documentation. Authors should generally be noted by both name and email address. <p>See <code>An</code>.</p> </dd> 
<dt><i>CAVEATS</i></dt> 
<dd>Common misuses and misunderstandings should be explained in this section.</dd> 
<dt><i>BUGS</i></dt> 
<dd>Known bugs, limitations, and work-arounds should be described in this section.</dd> 
<dt><i>SECURITY CONSIDERATIONS</i></dt> 
<dd>Documents any security precautions that operators should consider.</dd>
</dl> <h2>MACRO OVERVIEW</h2>
<p>This overview is sorted such that macros of similar purpose are listed together, to help find the best macro for any given purpose. Deprecated macros are not included in the overview, but can be found below in the alphabetical MACRO REFERENCE.</p> <h3>Document preamble and NAME section macros</h3>
<table> <tr> <td><code>Dd</code></td> <td>document date: <code>$Mdocdate$</code> | <var>month day</var>, <var>year</var></td> </tr> <tr> <td><code>Dt</code></td> <td>document title: <var>TITLE section</var> [<var>arch</var>]</td> </tr> <tr> <td><code>Os</code></td> <td>operating system version: [<var>system</var> [<var>version</var>]]</td> </tr> <tr> <td><code>Nm</code></td> <td>document name (one argument)</td> </tr> <tr> <td><code>Nd</code></td> <td>document description (one line)</td> </tr>
</table> <h3>Sections and cross references</h3>
<table> <tr> <td><code>Sh</code></td> <td>section header (one line)</td> </tr> <tr> <td><code>Ss</code></td> <td>subsection header (one line)</td> </tr> <tr> <td><code>Sx</code></td> <td>internal cross reference to a section or subsection</td> </tr> <tr> <td><code>Xr</code></td> <td>cross reference to another manual page: <var>name section</var></td> </tr> <tr> <td><code>Tg</code></td> <td>tag the definition of a <var>term</var> (&lt;= 1 arguments)</td> </tr> <tr> <td><code>Pp</code></td> <td>start a text paragraph (no arguments)</td> </tr>
</table> <h3>Displays and lists</h3>
<table> <tr> <td><code>Bd</code>, <code>Ed</code></td> <td>display block: <code>-</code><var>type</var> [<code>-offset</code> <var>width</var>] [<code>-compact</code>]</td> </tr> <tr> <td><code>D1</code></td> <td>indented display (one line)</td> </tr> <tr> <td><code>Dl</code></td> <td>indented literal display (one line)</td> </tr> <tr> <td><code>Ql</code></td> <td>in-line literal display: ‘<code>text</code>’</td> </tr> <tr> <td><code>Bl</code>, <code>El</code></td> <td>list block: <code>-</code><var>type</var> [<code>-width</code> <var>val</var>] [<code>-offset</code> <var>val</var>] [<code>-compact</code>]</td> </tr> <tr> <td><code>It</code></td> <td>list item (syntax depends on <code>-</code><var>type</var>)</td> </tr> <tr> <td><code>Ta</code></td> <td>table cell separator in <code>Bl</code> <code>-column</code> lists</td> </tr> <tr> <td><code>Rs</code>, <code>%*</code>, <code>Re</code></td> <td>bibliographic block (references)</td> </tr>
</table> <h3>Spacing control</h3>
<table> <tr> <td><code>Pf</code></td> <td>prefix, no following horizontal space (one argument)</td> </tr> <tr> <td><code>Ns</code></td> <td>roman font, no preceding horizontal space (no arguments)</td> </tr> <tr> <td><code>Ap</code></td> <td>apostrophe without surrounding whitespace (no arguments)</td> </tr> <tr> <td><code>Sm</code></td> <td>switch horizontal spacing mode: [<code>on</code> | <code>off</code>]</td> </tr> <tr> <td><code>Bk</code>, <code>Ek</code></td> <td>keep block: <code>-words</code></td> </tr>
</table> <h3>Semantic markup for command line utilities</h3>
<table> <tr> <td><code>Nm</code></td> <td>start a SYNOPSIS block with the name of a utility</td> </tr> <tr> <td><code>Fl</code></td> <td>command line options (flags) (&gt;=0 arguments)</td> </tr> <tr> <td><code>Cm</code></td> <td>command modifier (&gt;0 arguments)</td> </tr> <tr> <td><code>Ar</code></td> <td>command arguments (&gt;=0 arguments)</td> </tr> <tr> <td><code>Op</code>, <code>Oo</code>, <code>Oc</code></td> <td>optional syntax elements (enclosure)</td> </tr> <tr> <td><code>Ic</code></td> <td>internal or interactive command (&gt;0 arguments)</td> </tr> <tr> <td><code>Ev</code></td> <td>environmental variable (&gt;0 arguments)</td> </tr> <tr> <td><code>Pa</code></td> <td>file system path (&gt;=0 arguments)</td> </tr>
</table> <h3>Semantic markup for function libraries</h3>
<table> <tr> <td><code>Lb</code></td> <td>function library (one argument)</td> </tr> <tr> <td><code>In</code></td> <td>include file (one argument)</td> </tr> <tr> <td><code>Fd</code></td> <td>other preprocessor directive (&gt;0 arguments)</td> </tr> <tr> <td><code>Ft</code></td> <td>function type (&gt;0 arguments)</td> </tr> <tr> <td><code>Fo</code>, <code>Fc</code></td> <td>function block: <var>funcname</var></td> </tr> <tr> <td><code>Fn</code></td> <td>function name: <var>funcname</var> [<var>argument ...</var>]</td> </tr> <tr> <td><code>Fa</code></td> <td>function argument (&gt;0 arguments)</td> </tr> <tr> <td><code>Vt</code></td> <td>variable type (&gt;0 arguments)</td> </tr> <tr> <td><code>Va</code></td> <td>variable name (&gt;0 arguments)</td> </tr> <tr> <td><code>Dv</code></td> <td>defined variable or preprocessor constant (&gt;0 arguments)</td> </tr> <tr> <td><code>Er</code></td> <td>error constant (&gt;0 arguments)</td> </tr> <tr> <td><code>Ev</code></td> <td>environmental variable (&gt;0 arguments)</td> </tr>
</table> <h3>Various semantic markup</h3>
<table> <tr> <td><code>An</code></td> <td>author name (&gt;0 arguments)</td> </tr> <tr> <td><code>Lk</code></td> <td>hyperlink: <var>uri</var> [<var>display_name</var>]</td> </tr> <tr> <td><code>Mt</code></td> <td>“mailto” hyperlink: <var>localpart</var>@<var>domain</var></td> </tr> <tr> <td><code>Cd</code></td> <td>kernel configuration declaration (&gt;0 arguments)</td> </tr> <tr> <td><code>Ad</code></td> <td>memory address (&gt;0 arguments)</td> </tr> <tr> <td><code>Ms</code></td> <td>mathematical symbol (&gt;0 arguments)</td> </tr>
</table> <h3>Physical markup</h3>
<table> <tr> <td><code>Em</code></td> <td>italic font or underline (emphasis) (&gt;0 arguments)</td> </tr> <tr> <td><code>Sy</code></td> <td>boldface font (symbolic) (&gt;0 arguments)</td> </tr> <tr> <td><code>No</code></td> <td>return to roman font (normal) (&gt;0 arguments)</td> </tr> <tr> <td><code>Bf</code>, <code>Ef</code></td> <td>font block: <code>-</code><var>type</var> | <code>Em</code> | <code>Li</code> | <code>Sy</code></td> </tr>
</table> <h3>Physical enclosures</h3>
<table> <tr> <td><code>Dq</code>, <code>Do</code>, <code>Dc</code></td> <td>enclose in typographic double quotes: “text”</td> </tr> <tr> <td><code>Qq</code>, <code>Qo</code>, <code>Qc</code></td> <td>enclose in typewriter double quotes: &quot;text&quot;</td> </tr> <tr> <td><code>Sq</code>, <code>So</code>, <code>Sc</code></td> <td>enclose in single quotes: ‘text’</td> </tr> <tr> <td><code>Pq</code>, <code>Po</code>, <code>Pc</code></td> <td>enclose in parentheses: (text)</td> </tr> <tr> <td><code>Bq</code>, <code>Bo</code>, <code>Bc</code></td> <td>enclose in square brackets: [text]</td> </tr> <tr> <td><code>Brq</code>, <code>Bro</code>, <code>Brc</code></td> <td>enclose in curly braces: {text}</td> </tr> <tr> <td><code>Aq</code>, <code>Ao</code>, <code>Ac</code></td> <td>enclose in angle brackets: ⟨text⟩</td> </tr> <tr> <td><code>Eo</code>, <code>Ec</code></td> <td>generic enclosure</td> </tr>
</table> <h3>Text production</h3>
<table> <tr> <td><code>Ex</code> <code>-std</code></td> <td>standard command exit values: [<var>utility ...</var>]</td> </tr> <tr> <td><code>Rv</code> <code>-std</code></td> <td>standard function return values: [<var>function ...</var>]</td> </tr> <tr> <td><code>St</code></td> <td>reference to a standards document (one argument)</td> </tr> <tr> <td><code>At</code></td> <td>AT&amp;T UNIX</td> </tr> <tr> <td><code>Bx</code></td> <td>BSD</td> </tr> <tr> <td><code>Bsx</code></td> <td>BSD/OS</td> </tr> <tr> <td><code>Nx</code></td> <td>NetBSD</td> </tr> <tr> <td><code>Fx</code></td> <td>FreeBSD</td> </tr> <tr> <td><code>Ox</code></td> <td>OpenBSD</td> </tr> <tr> <td><code>Dx</code></td> <td>DragonFly</td> </tr>
</table> <h2>MACRO REFERENCE</h2>
<p>This section is a canonical reference of all macros, arranged alphabetically. For the scoping of individual macros, see MACRO SYNTAX.</p>
<dl> 
<dt><code>%A</code> <var>first_name ... last_name</var></dt> 
<dd>Author name of an <code>Rs</code> block. Multiple authors should each be accorded their own <code>%A</code> line. Author names should be ordered with full or abbreviated forename(s) first, then full surname.</dd> 
<dt><code>%B</code> <var>title</var></dt> 
<dd>Book title of an <code>Rs</code> block. This macro may also be used in a non-bibliographic context when referring to book titles.</dd> 
<dt><code>%C</code> <var>location</var></dt> 
<dd>Publication city or location of an <code>Rs</code> block.</dd> 
<dt><code>%D</code> [<var>month day</var>,] <var>year</var></dt> 
<dd>Publication date of an <code>Rs</code> block. Provide the full English name of the <var>month</var> and all four digits of the <var>year</var>.</dd> 
<dt><code>%I</code> <var>name</var></dt> 
<dd>Publisher or issuer name of an <code>Rs</code> block.</dd> 
<dt><code>%J</code> <var>name</var></dt> 
<dd>Journal name of an <code>Rs</code> block.</dd> 
<dt><code>%N</code> <var>number</var></dt> 
<dd>Issue number (usually for journals) of an <code>Rs</code> block.</dd> 
<dt><code>%O</code> <var>line</var></dt> 
<dd>Optional information of an <code>Rs</code> block.</dd> 
<dt><code>%P</code> <var>number</var></dt> 
<dd>Book or journal page number of an <code>Rs</code> block. Conventionally, the argument starts with ‘<code>p.</code>’ for a single page or ‘<code>pp.</code>’ for a range of pages, for example:  <p><code>.%P pp. 42\(en47</code></p> </dd> 
<dt><code>%Q</code> <var>name</var></dt> 
<dd>Institutional author (school, government, etc.) of an <code>Rs</code> block. Multiple institutional authors should each be accorded their own <code>%Q</code> line.</dd> 
<dt><code>%R</code> <var>name</var></dt> 
<dd>Technical report name of an <code>Rs</code> block.</dd> 
<dt><code>%T</code> <var>title</var></dt> 
<dd>Article title of an <code>Rs</code> block. This macro may also be used in a non-bibliographical context when referring to article titles.</dd> 
<dt><code>%U</code> <var>protocol</var>://<var>path</var></dt> 
<dd>URI of reference document.</dd> 
<dt><code>%V</code> <var>number</var></dt> 
<dd>Volume number of an <code>Rs</code> block.</dd> 
<dt><code>Ac</code></dt> 
<dd>Close an <code>Ao</code> block. Does not have any tail arguments.</dd> 
<dt><code>Ad</code> <var>address</var></dt> 
<dd>Memory address. Do not use this for postal addresses. <p>Examples:</p> <p><code>.Ad [0,$]</code></p> <p><code>.Ad 0x00000000</code></p> </dd> 
<dt><code>An</code> <code>-split</code> | <code>-nosplit</code> | <var>first_name ... last_name</var></dt> 
<dd>Author name. Can be used both for the authors of the program, function, or driver documented in the manual, or for the authors of the manual itself. Requires either the name of an author or one of the following arguments:  <dl> 
<dt><code>-split</code></dt> 
<dd>Start a new output line before each subsequent invocation of <code>An</code>.</dd> 
<dt><code>-nosplit</code></dt> 
<dd>The opposite of <code>-split</code>.</dd> </dl> <p>The default is <code>-nosplit</code>. The effect of selecting either of the <code>-split</code> modes ends at the beginning of the <i>AUTHORS</i> section. In the <i>AUTHORS</i> section, the default is <code>-nosplit</code> for the first author listing and <code>-split</code> for all other author listings.</p> <p>Examples:</p> <p><code>.An -nosplit</code></p> <p><code>.An Kristaps Dzonsons Aq Mt kristaps@bsd.lv</code></p> </dd> 
<dt><code>Ao</code> <var>block</var></dt> 
<dd>Begin a block enclosed by angle brackets. Does not have any head arguments. This macro is almost never useful. See <code>Aq</code> for more details.</dd> 
<dt><code>Ap</code></dt> 
<dd>Inserts an apostrophe without any surrounding whitespace. This is generally used as a grammatical device when referring to the verb form of a function. <p>Examples:</p> <p><code>.Fn execve Ap d</code></p> </dd> 
<dt><code>Aq</code> <var>line</var></dt> 
<dd>Enclose the rest of the input line in angle brackets. The only important use case is for email addresses. See <code>Mt</code> for an example. <p>Occasionally, it is used for names of characters and keys, for example:</p> <pre>Press the
.Aq escape
key to ...</pre> <p>For URIs, use <code>Lk</code> instead, and <code>In</code> for “#include” directives. Never wrap <code>Ar</code> in <code>Aq</code>.</p> <p>Since <code>Aq</code> usually renders with non-ASCII characters in non-ASCII output modes, do not use it where the ASCII characters ‘&lt;’ and ‘&gt;’ are required as syntax elements. Instead, use these characters directly in such cases, combining them with the macros <code>Pf</code>, <code>Ns</code>, or <code>Eo</code> as needed.</p> <p>See also <code>Ao</code>.</p> </dd> 
<dt><code>Ar</code> [<var>placeholder ...</var>]</dt> 
<dd>Command arguments. If an argument is not provided, the string “file ...” is used as a default. <p>Examples:</p> <p><code>.Fl o Ar file</code></p> <p><code>.Ar</code></p> <p><code>.Ar arg1 , arg2 .</code></p> <p>The arguments to the <code>Ar</code> macro are names and placeholders for command arguments; for fixed strings to be passed verbatim as arguments, use <code>Fl</code> or <code>Cm</code>.</p> </dd> 
<dt><code>At</code> [<var>version</var>]</dt> 
<dd>Formats an AT&amp;T UNIX version. Accepts one optional argument:  <dl> 
<dt><code>v[1-7]</code> | <code>32v</code></dt> 
<dd>A version of AT&amp;T UNIX.</dd> 
<dt><code>III</code></dt> 
<dd>AT&amp;T System III UNIX.</dd> 
<dt><code>V</code> | <code>V.[1-4]</code></dt> 
<dd>A version of AT&amp;T System V UNIX.</dd> </dl> <p>Note that these arguments do not begin with a hyphen.</p> <p>Examples:</p> <p><code>.At</code></p> <p><code>.At III</code></p> <p><code>.At V.1</code></p> <p>See also <code>Bsx</code>, <code>Bx</code>, <code>Dx</code>, <code>Fx</code>, <code>Nx</code>, and <code>Ox</code>.</p> </dd> 
<dt><code>Bc</code></dt> 
<dd>Close a <code>Bo</code> block. Does not have any tail arguments.</dd> 
<dt><code>Bd</code> <code>-</code><var>type</var> [<code>-offset</code> <var>width</var>] [<code>-compact</code>]</dt> 
<dd>Begin a display block. Display blocks are used to select a different indentation and justification than the one used by the surrounding text. They may contain both macro lines and text lines. By default, a display block is preceded by a vertical space. <p>The <var>type</var> must be one of the following:</p> <dl> 
<dt><code>-centered</code></dt> 
<dd>Produce one output line from each input line, and center-justify each line. Using this display type is not recommended; many <code>mdoc</code> implementations render it poorly.</dd> 
<dt><code>-filled</code></dt> 
<dd>Change the positions of line breaks to fill each line, and left- and right-justify the resulting block.</dd> 
<dt><code>-literal</code></dt> 
<dd>Produce one output line from each input line, and do not justify the block at all. Preserve white space as it appears in the input. Always use a constant-width font. Use this for displaying source code.</dd> 
<dt><code>-ragged</code></dt> 
<dd>Change the positions of line breaks to fill each line, and left-justify the resulting block.</dd> 
<dt><code>-unfilled</code></dt> 
<dd>The same as <code>-literal</code>, but using the same font as for normal text, which is a variable width font if supported by the output device.</dd> </dl> <p>The <var>type</var> must be provided first. Additional arguments may follow:</p> <dl> 
<dt><code>-offset</code> <var>width</var></dt> 
<dd>Indent the display by the <var>width</var>, which may be one of the following: <ul> <li>One of the pre-defined strings <code>indent</code>, the width of a standard indentation (six constant width characters); <code>indent-two</code>, twice <code>indent</code>; <code>left</code>, which has no effect; <code>right</code>, which justifies to the right margin; or <code>center</code>, which aligns around an imagined center axis.</li> <li>A macro invocation, which selects a predefined width associated with that macro. The most popular is the imaginary macro <var>Ds</var>, which resolves to <b>6n</b>.</li> <li>A scaling width as described in <a href="/docs/linux/man/7-roff/">roff</a>(7).</li> <li>An arbitrary string, which indents by the length of this string.</li> </ul> <p>When the argument is missing, <code>-offset</code> is ignored.</p> </dd> 
<dt><code>-compact</code></dt> 
<dd>Do not assert vertical space before the display.</dd> </dl> <p>Examples:</p> <pre>.Bd -literal -offset indent -compact
   Hello       world.
.Ed</pre> <p>See also <code>D1</code> and <code>Dl</code>.</p> </dd> 
<dt><code>Bf</code> <code>-emphasis</code> | <code>-literal</code> | <code>-symbolic</code> | <code>Em</code> | <code>Li</code> | <code>Sy</code></dt> 
<dd>Change the font mode for a scoped block of text. The <code>-emphasis</code> and <code>Em</code> argument are equivalent, as are <code>-symbolic</code> and <code>Sy</code>, and <code>-literal</code> and <code>Li</code>. Without an argument, this macro does nothing. The font mode continues until broken by a new font mode in a nested scope or <code>Ef</code> is encountered. <p>See also <code>Li</code>, <code>Ef</code>, <code>Em</code>, and <code>Sy</code>.</p> </dd> 
<dt><code>Bk</code> <code>-words</code></dt> 
<dd>For each macro, keep its output together on the same output line, until the end of the macro or the end of the input line is reached, whichever comes first. Line breaks in text lines are unaffected. <p>The <code>-words</code> argument is required; additional arguments are ignored.</p> <p>The following example will not break within each <code>Op</code> macro line:</p> <pre>.Bk -words
.Op Fl f Ar flags
.Op Fl o Ar output
.Ek</pre> <p>Be careful in using over-long lines within a keep block! Doing so will clobber the right margin.</p> </dd> 
<dt><code>Bl</code> <code>-</code><var>type</var> [<code>-width</code> <var>val</var>] [<code>-offset</code> <var>val</var>] [<code>-compact</code>] [<var>col ...</var>]</dt> 
<dd>Begin a list. Lists consist of items specified using the <code>It</code> macro, containing a head or a body or both. <p>The list <var>type</var> is mandatory and must be specified first. The <code>-width</code> and <code>-offset</code> arguments accept macro names as described for <code>Bd</code> <code>-offset</code>, scaling widths as described in <a href="/docs/linux/man/7-roff/">roff</a>(7), or use the length of the given string. The <code>-offset</code> is a global indentation for the whole list, affecting both item heads and bodies. For those list types supporting it, the <code>-width</code> argument requests an additional indentation of item bodies, to be added to the <code>-offset</code>. Unless the <code>-compact</code> argument is specified, list entries are separated by vertical space.</p> <p>A list must specify one of the following list types:</p> <dl> 
<dt><code>-bullet</code></dt> 
<dd>No item heads can be specified, but a bullet will be printed at the head of each item. Item bodies start on the same output line as the bullet and are indented according to the <code>-width</code> argument.</dd> 
<dt><code>-column</code></dt> 
<dd>A columnated list. The <code>-width</code> argument has no effect; instead, the string length of each argument specifies the width of one column. If the first line of the body of a <code>-column</code> list is not an <code>It</code> macro line, <code>It</code> contexts spanning one input line each are implied until an <code>It</code> macro line is encountered, at which point items start being interpreted as described in the <code>It</code> documentation.</dd> 
<dt><code>-dash</code></dt> 
<dd>Like <code>-bullet</code>, except that dashes are used in place of bullets.</dd> 
<dt><code>-diag</code></dt> 
<dd>Like <code>-inset</code>, except that item heads are not parsed for macro invocations. Most often used in the <i>DIAGNOSTICS</i> section with error constants in the item heads.</dd> 
<dt><code>-enum</code></dt> 
<dd>A numbered list. No item heads can be specified. Formatted like <code>-bullet</code>, except that cardinal numbers are used in place of bullets, starting at 1.</dd> 
<dt><code>-hang</code></dt> 
<dd>Like <code>-tag</code>, except that the first lines of item bodies are not indented, but follow the item heads like in <code>-inset</code> lists.</dd> 
<dt><code>-hyphen</code></dt> 
<dd>Synonym for <code>-dash</code>.</dd> 
<dt><code>-inset</code></dt> 
<dd>Item bodies follow items heads on the same line, using normal inter-word spacing. Bodies are not indented, and the <code>-width</code> argument is ignored.</dd> 
<dt><code>-item</code></dt> 
<dd>No item heads can be specified, and none are printed. Bodies are not indented, and the <code>-width</code> argument is ignored.</dd> 
<dt><code>-ohang</code></dt> 
<dd>Item bodies start on the line following item heads and are not indented. The <code>-width</code> argument is ignored.</dd> 
<dt><code>-tag</code></dt> 
<dd>Item bodies are indented according to the <code>-width</code> argument. When an item head fits inside the indentation, the item body follows this head on the same output line. Otherwise, the body starts on the output line following the head.</dd> </dl> <p>Lists may be nested within lists and displays. Nesting of <code>-column</code> and <code>-enum</code> lists may not be portable.</p> <p>See also <code>El</code> and <code>It</code>.</p> </dd> 
<dt><code>Bo</code> <var>block</var></dt> 
<dd>Begin a block enclosed by square brackets. Does not have any head arguments. <p>Examples:</p> <pre>.Bo 1 ,
.Dv BUFSIZ Bc</pre> <p>See also <code>Bq</code>.</p> </dd> 
<dt><code>Bq</code> <var>line</var></dt> 
<dd>Encloses its arguments in square brackets. <p>Examples:</p> <p><code>.Bq 1, Dv BUFSIZ</code></p> <p><i>Remarks</i>: this macro is sometimes abused to emulate optional arguments for commands; the correct macros to use for this purpose are <code>Op</code>, <code>Oo</code>, and <code>Oc</code>.</p> <p>See also <code>Bo</code>.</p> </dd> 
<dt><code>Brc</code></dt> 
<dd>Close a <code>Bro</code> block. Does not have any tail arguments.</dd> 
<dt><code>Bro</code> <var>block</var></dt> 
<dd>Begin a block enclosed by curly braces. Does not have any head arguments. <p>Examples:</p> <pre>.Bro 1 , ... ,
.Va n Brc</pre> <p>See also <code>Brq</code>.</p> </dd> 
<dt><code>Brq</code> <var>line</var></dt> 
<dd>Encloses its arguments in curly braces. <p>Examples:</p> <p><code>.Brq 1, ..., Va n</code></p> <p>See also <code>Bro</code>.</p> </dd> 
<dt><code>Bsx</code> [<var>version</var>]</dt> 
<dd>Format the BSD/OS version provided as an argument, or a default value if no argument is provided. <p>Examples:</p> <p><code>.Bsx 1.0</code></p> <p><code>.Bsx</code></p> <p>See also <code>At</code>, <code>Bx</code>, <code>Dx</code>, <code>Fx</code>, <code>Nx</code>, and <code>Ox</code>.</p> </dd> 
<dt><code>Bt</code></dt> 
<dd>Supported only for compatibility, do not use this in new manuals. Prints “is currently in beta test.”</dd> 
<dt><code>Bx</code> [<var>version</var> [<var>variant</var>]]</dt> 
<dd>Format the BSD version provided as an argument, or a default value if no argument is provided. <p>Examples:</p> <p><code>.Bx 4.3 Tahoe</code></p> <p><code>.Bx 4.4</code></p> <p><code>.Bx</code></p> <p>See also <code>At</code>, <code>Bsx</code>, <code>Dx</code>, <code>Fx</code>, <code>Nx</code>, and <code>Ox</code>.</p> </dd> 
<dt><code>Cd</code> <var>line</var></dt> 
<dd>Kernel configuration declaration. This denotes strings accepted by config(8). It is most often used in section 4 manual pages. <p>Examples:</p> <p><code>.Cd device le0 at scode?</code></p> <p><i>Remarks</i>: this macro is commonly abused by using quoted literals to retain whitespace and align consecutive <code>Cd</code> declarations. This practise is discouraged.</p> </dd> 
<dt><code>Cm</code> <var>keyword ...</var></dt> 
<dd>Command modifiers. Typically used for fixed strings passed as arguments to interactive commands, to commands in interpreted scripts, or to configuration file directives, unless <code>Fl</code> is more appropriate. <p>Examples:</p> <p><code>.Nm mt Fl f Ar device Cm rewind</code></p> <p><code>.Nm ps Fl o Cm pid , Ns Cm command</code></p> <p><code>.Nm dd Cm if= Ns Ar file1 Cm of= Ns Ar file2</code></p> <p><code>.Ic set Fl o Cm vi</code></p> <p><code>.Ic lookup Cm file bind</code></p> <p><code>.Ic permit Ar identity Op Cm as Ar target</code></p> </dd> 
<dt><code>D1</code> <var>line</var></dt> 
<dd>One-line indented display. This is formatted by the default rules and is useful for simple indented statements. It is followed by a newline. <p>Examples:</p> <p><code>.D1 Fl abcdefgh</code></p> <p>See also <code>Bd</code> and <code>Dl</code>.</p> </dd> 
<dt><code>Db</code></dt> 
<dd>This macro is obsolete. No replacement is needed. It is ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) and groff including its arguments. It was formerly used to toggle a debugging mode.</dd> 
<dt><code>Dc</code></dt> 
<dd>Close a <code>Do</code> block. Does not have any tail arguments.</dd> 
<dt><code>Dd</code> <code>$Mdocdate$</code> | <var>month day</var>, <var>year</var></dt> 
<dd>Document date for display in the page footer, by convention the date of the last change. This is the mandatory first macro of any <code>mdoc</code> manual. <p>The <var>month</var> is the full English month name, the <var>day</var> is an integer number, and the <var>year</var> is the full four-digit year.</p> <p>Other arguments are not portable; the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) utility handles them as follows:</p> <ul> <li>To have the date automatically filled in by the OpenBSD version of <a href="/docs/linux/man/1-cvs/">cvs</a>(1), the special string “$Mdocdate$” can be given as an argument.</li> <li>The traditional, purely numeric <a href="/docs/linux/man/7-man/">man</a>(7) format <var>year</var>–<var>month</var>–<var>day</var> is accepted, too.</li> <li>If a date string cannot be parsed, it is used verbatim.</li> <li>If no date string is given, the current date is used.</li> </ul> <p>Examples:</p> <p><code>.Dd $Mdocdate$</code></p> <p><code>.Dd $Mdocdate: July 2 2018$</code></p> <p><code>.Dd July 2, 2018</code></p> <p>See also <code>Dt</code> and <code>Os</code>.</p> </dd> 
<dt><code>Dl</code> <var>line</var></dt> 
<dd>One-line indented display. This is formatted as literal text and is useful for commands and invocations. It is followed by a newline. <p>Examples:</p> <p><code>.Dl % mandoc mdoc.7 \(ba less</code></p> <p>See also <code>Ql</code>, <code>Bd</code> <code>-literal</code>, and <code>D1</code>.</p> </dd> 
<dt><code>Do</code> <var>block</var></dt> 
<dd>Begin a block enclosed by double quotes. Does not have any head arguments. <p>Examples:</p> <pre>.Do
April is the cruellest month
.Dc
\(em T.S. Eliot</pre> <p>See also <code>Dq</code>.</p> </dd> 
<dt><code>Dq</code> <var>line</var></dt> 
<dd>Encloses its arguments in “typographic” double-quotes. <p>Examples:</p> <pre>.Dq April is the cruellest month
\(em T.S. Eliot</pre> <p>See also <code>Qq</code>, <code>Sq</code>, and <code>Do</code>.</p> </dd> 
<dt><code>Dt</code> <var>TITLE section</var> [<var>arch</var>]</dt> 
<dd>Document title for display in the page header. This is the mandatory second macro of any <code>mdoc</code> file. <p>Its arguments are as follows:</p> <dl> 
<dt><var>TITLE</var></dt> 
<dd>The document's title (name), defaulting to “UNTITLED” if unspecified. To achieve a uniform appearance of page header lines, it should by convention be all caps.</dd> 
<dt><var>section</var></dt> 
<dd>The manual section. This may be one of <code>1</code> (General Commands), <code>2</code> (System Calls), <code>3</code> (Library Functions), <code>3p</code> (Perl Library), <code>4</code> (Device Drivers), <code>5</code> (File Formats), <code>6</code> (Games), <code>7</code> (Miscellaneous Information), <code>8</code> (System Manager's Manual), or <code>9</code> (Kernel Developer's Manual). It should correspond to the manual's filename suffix and defaults to the empty string if unspecified.</dd> 
<dt><var>arch</var></dt> 
<dd>This specifies the machine architecture a manual page applies to, where relevant, for example <code>alpha</code>, <code>amd64</code>, <code>i386</code>, or <code>sparc64</code>. The list of valid architectures varies by operating system.</dd> </dl> <p>Examples:</p> <p><code>.Dt FOO 1</code></p> <p><code>.Dt FOO 9 i386</code></p> <p>See also <code>Dd</code> and <code>Os</code>.</p> </dd> 
<dt><code>Dv</code> <var>identifier ...</var></dt> 
<dd>Defined variables such as preprocessor constants, constant symbols, enumeration values, and so on. <p>Examples:</p> <p><code>.Dv NULL</code></p> <p><code>.Dv BUFSIZ</code></p> <p><code>.Dv STDOUT_FILENO</code></p> <p>See also <code>Er</code> and <code>Ev</code> for special-purpose constants, <code>Va</code> for variable symbols, and <code>Fd</code> for listing preprocessor variable definitions in the <i>SYNOPSIS</i>.</p> </dd> 
<dt><code>Dx</code> [<var>version</var>]</dt> 
<dd>Format the DragonFly version provided as an argument, or a default value if no argument is provided. <p>Examples:</p> <p><code>.Dx 2.4.1</code></p> <p><code>.Dx</code></p> <p>See also <code>At</code>, <code>Bsx</code>, <code>Bx</code>, <code>Fx</code>, <code>Nx</code>, and <code>Ox</code>.</p> </dd> 
<dt><code>Ec</code> [<var>closing_delimiter</var>]</dt> 
<dd>Close a scope started by <code>Eo</code>. <p>The <var>closing_delimiter</var> argument is used as the enclosure tail, for example, specifying \(rq will emulate <code>Dc</code>.</p> </dd> 
<dt><code>Ed</code></dt> 
<dd>End a display context started by <code>Bd</code>.</dd> 
<dt><code>Ef</code></dt> 
<dd>End a font mode context started by <code>Bf</code>.</dd> 
<dt><code>Ek</code></dt> 
<dd>End a keep context started by <code>Bk</code>.</dd> 
<dt><code>El</code></dt> 
<dd>End a list context started by <code>Bl</code>. See also <code>It</code>.</dd> 
<dt><code>Em</code> <var>word ...</var></dt> 
<dd>Request an italic font. If the output device does not provide that, underline. <p>This is most often used for stress emphasis (not to be confused with importance, see <code>Sy</code>). In the rare cases where none of the semantic markup macros fit, it can also be used for technical terms and placeholders, except that for syntax elements, <code>Sy</code> and <code>Ar</code> are preferred, respectively.</p> <p>Examples:</p> <pre>Selected lines are those
.Em not
matching any of the specified patterns.
Some of the functions use a
.Em hold space
to save the pattern space for subsequent retrieval.</pre> <p>See also <code>No</code>, <code>Ql</code>, and <code>Sy</code>.</p> </dd> 
<dt><code>En</code> <var>word ...</var></dt> 
<dd>This macro is obsolete. Use <code>Eo</code> or any of the other enclosure macros. <p>It encloses its argument in the delimiters specified by the last <code>Es</code> macro.</p> </dd> 
<dt><code>Eo</code> [<var>opening_delimiter</var>]</dt> 
<dd>An arbitrary enclosure. The <var>opening_delimiter</var> argument is used as the enclosure head, for example, specifying \(lq will emulate <code>Do</code>.</dd> 
<dt><code>Er</code> <var>identifier ...</var></dt> 
<dd>Error constants for definitions of the <var>errno</var> libc global variable. This is most often used in section 2 and 3 manual pages. <p>Examples:</p> <p><code>.Er EPERM</code></p> <p><code>.Er ENOENT</code></p> <p>See also <code>Dv</code> for general constants.</p> </dd> 
<dt><code>Es</code> <var>opening_delimiter closing_delimiter</var></dt> 
<dd>This macro is obsolete. Use <code>Eo</code> or any of the other enclosure macros. <p>It takes two arguments, defining the delimiters to be used by subsequent <code>En</code> macros.</p> </dd> 
<dt><code>Ev</code> <var>identifier ...</var></dt> 
<dd>Environmental variables such as those specified in <a href="/docs/linux/man/7-environ/">environ</a>(7). <p>Examples:</p> <p><code>.Ev DISPLAY</code></p> <p><code>.Ev PATH</code></p> <p>See also <code>Dv</code> for general constants.</p> </dd> 
<dt><code>Ex</code> <code>-std</code> [<var>utility ...</var>]</dt> 
<dd>Insert a standard sentence regarding command exit values of 0 on success and &gt;0 on failure. This is most often used in section 1, 6, and 8 manual pages. <p>If <var>utility</var> is not specified, the document's name set by <code>Nm</code> is used. Multiple <var>utility</var> arguments are treated as separate utilities.</p> <p>See also <code>Rv</code>.</p> </dd> 
<dt><code>Fa</code> <var>argument ...</var></dt> 
<dd>Function argument or parameter. Each argument may be a name and a type (recommended for the <i>SYNOPSIS</i> section), a name alone (for function invocations), or a type alone (for function prototypes). If both a type and a name are given or if the type consists of multiple words, all words belonging to the same function argument have to be given in a single argument to the <code>Fa</code> macro. <p>This macro is also used to specify the field name of a structure.</p> <p>Most often, the <code>Fa</code> macro is used in the <i>SYNOPSIS</i> within <code>Fo</code> blocks when documenting multi-line function prototypes. If invoked with multiple arguments, the arguments are separated by a comma. Furthermore, if the following macro is another <code>Fa</code>, the last argument will also have a trailing comma.</p> <p>Examples:</p> <p><code>.Fa &quot;const char *p&quot;</code></p> <p><code>.Fa &quot;int a&quot; &quot;int b&quot; &quot;int c&quot;</code></p> <p><code>.Fa &quot;char *&quot; size_t</code></p> <p>See also <code>Fo</code>.</p> </dd> 
<dt><code>Fc</code></dt> 
<dd>End a function context started by <code>Fo</code>.</dd> 
<dt><code>Fd</code> #<var>directive</var> [<var>argument ...</var>]</dt> 
<dd>Preprocessor directive, in particular for listing it in the <i>SYNOPSIS</i>. Historically, it was also used to document include files. The latter usage has been deprecated in favour of <code>In</code>. <p>Examples:</p> <p><code>.Fd #define sa_handler __sigaction_u.__sa_handler</code></p> <p><code>.Fd #define SIO_MAXNFDS</code></p> <p><code>.Fd #ifdef FS_DEBUG</code></p> <p><code>.Ft void</code></p> <p><code>.Fn dbg_open &quot;const char *&quot;</code></p> <p><code>.Fd #endif</code></p> <p>See also MANUAL STRUCTURE, <code>In</code>, and <code>Dv</code>.</p> </dd> 
<dt><code>Fl</code> [<var>word ...</var>]</dt> 
<dd>Command-line flag or option. Used when listing arguments to command-line utilities. For each argument, prints an ASCII hyphen-minus character ‘-’, immediately followed by the argument. If no arguments are provided, a hyphen-minus is printed followed by a space. If the argument is a macro, a hyphen-minus is prefixed to the subsequent macro output. <p>Examples:</p> <p><code>.Nm du Op Fl H | L | P</code></p> <p><code>.Nm ls Op Fl 1AaCcdFfgHhikLlmnopqRrSsTtux</code></p> <p><code>.Nm route Cm add Fl inet Ar destination gateway</code></p> <p><code>.Nm locate.updatedb Op Fl \-fcodes Ns = Ns Ar dbfile</code></p> <p><code>.Nm aucat Fl o Fl</code></p> <p><code>.Nm kill Fl Ar signal_number</code></p> <p>For GNU-sytle long options, escaping the additional hyphen-minus is not strictly required, but may be safer with future versions of GNU troff; see <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7) for details.</p> <p>See also <code>Cm</code>.</p> </dd> 
<dt><code>Fn</code> <var>funcname</var> [<var>argument ...</var>]</dt> 
<dd>A function name. <p>Function arguments are surrounded in parenthesis and are delimited by commas. If no arguments are specified, blank parenthesis are output. In the <i>SYNOPSIS</i> section, this macro starts a new output line, and a blank line is automatically inserted between function definitions.</p> <p>Examples:</p> <p><code>.Fn &quot;int funcname&quot; &quot;int arg0&quot; &quot;int arg1&quot;</code></p> <p><code>.Fn funcname &quot;int arg0&quot;</code></p> <p><code>.Fn funcname arg0</code></p> <pre>.Ft functype
.Fn funcname</pre> <p>When referring to a function documented in another manual page, use <code>Xr</code> instead. See also MANUAL STRUCTURE, <code>Fo</code>, and <code>Ft</code>.</p> </dd> 
<dt><code>Fo</code> <var>funcname</var></dt> 
<dd>Begin a function block. This is a multi-line version of <code>Fn</code>. <p>Invocations usually occur in the following context:</p> <p>.<code>Ft</code> <var>functype</var> <br/> .<code>Fo</code> <var>funcname</var> <br/> .<code>Fa</code> &quot;<var>argtype</var> <var>argname</var>&quot; <br/> ... <br/> .<code>Fc</code></p> <p>A <code>Fo</code> scope is closed by <code>Fc</code>.</p> <p>See also MANUAL STRUCTURE, <code>Fa</code>, <code>Fc</code>, and <code>Ft</code>.</p> </dd> 
<dt><code>Fr</code> <var>number</var></dt> 
<dd>This macro is obsolete. No replacement markup is needed. <p>It was used to show numerical function return values in an italic font.</p> </dd> 
<dt><code>Ft</code> <var>functype</var></dt> 
<dd>A function type. <p>In the <i>SYNOPSIS</i> section, a new output line is started after this macro.</p> <p>Examples:</p> <p><code>.Ft int</code></p> <pre>.Ft functype
.Fn funcname</pre> <p>See also MANUAL STRUCTURE, <code>Fn</code>, and <code>Fo</code>.</p> </dd> 
<dt><code>Fx</code> [<var>version</var>]</dt> 
<dd>Format the FreeBSD version provided as an argument, or a default value if no argument is provided. <p>Examples:</p> <p><code>.Fx 7.1</code></p> <p><code>.Fx</code></p> <p>See also <code>At</code>, <code>Bsx</code>, <code>Bx</code>, <code>Dx</code>, <code>Nx</code>, and <code>Ox</code>.</p> </dd> 
<dt><code>Hf</code> <var>filename</var></dt> 
<dd>This macro is not implemented in <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). It was used to include the contents of a (header) file literally.</dd> 
<dt><code>Ic</code> <var>keyword ...</var></dt> 
<dd>Internal or interactive command, or configuration instruction in a configuration file. See also <code>Cm</code>. <p>Examples:</p> <p><code>.Ic :wq</code></p> <p><code>.Ic hash</code></p> <p><code>.Ic alias</code></p> <p>Note that using <code>Ql</code>, <code>Dl</code>, or <code>Bd</code> <code>-literal</code> is preferred for displaying code samples; the <code>Ic</code> macro is used when referring to an individual command name.</p> </dd> 
<dt><code>In</code> <var>filename</var></dt> 
<dd>The name of an include file. This macro is most often used in section 2, 3, and 9 manual pages. <p>When invoked as the first macro on an input line in the <i>SYNOPSIS</i> section, the argument is displayed in angle brackets and preceded by &quot;#include&quot;, and a blank line is inserted in front if there is a preceding function declaration. In other sections, it only encloses its argument in angle brackets and causes no line break.</p> <p>Examples:</p> <p><code>.In sys/types.h</code></p> <p>See also MANUAL STRUCTURE.</p> </dd> 
<dt><code>It</code> [<var>head</var>]</dt> 
<dd>A list item. The syntax of this macro depends on the list type. <p>Lists of type <code>-hang</code>, <code>-ohang</code>, <code>-inset</code>, and <code>-diag</code> have the following syntax:</p>  <p>.<code>It</code> <var>args</var></p> <p>Lists of type <code>-bullet</code>, <code>-dash</code>, <code>-enum</code>, <code>-hyphen</code> and <code>-item</code> have the following syntax:</p>  <p>.<code>It</code></p> <p>with subsequent lines interpreted within the scope of the <code>It</code> until either a closing <code>El</code> or another <code>It</code>.</p> <p>The <code>-tag</code> list has the following syntax:</p>  <p>.<code>It</code> [<code>args</code>]</p> <p>Subsequent lines are interpreted as with <code>-bullet</code> and family. The line arguments correspond to the list's left-hand side; body arguments correspond to the list's contents.</p> <p>The <code>-column</code> list is the most complicated. Its syntax is as follows:</p>  <p>.<code>It</code> <var>cell</var> [<code>Ta</code> <var>cell ...</var>]</p> <p>.<code>It</code> <var>cell</var> [&lt;TAB&gt; <var>cell ...</var>]</p> <p>The arguments consist of one or more lines of text and macros representing a complete table line. Cells within the line are delimited by the special <code>Ta</code> block macro or by literal tab characters.</p> <p>Using literal tabs is strongly discouraged because they are very hard to use correctly and <code>mdoc</code> code using them is very hard to read. In particular, a blank character is syntactically significant before and after the literal tab character. If a word precedes or follows the tab without an intervening blank, that word is never interpreted as a macro call, but always output literally.</p> <p>The tab cell delimiter may only be used within the <code>It</code> line itself; on following lines, only the <code>Ta</code> macro can be used to delimit cells, and portability requires that <code>Ta</code> is called by other macros: some parsers do not recognize it when it appears as the first macro on a line.</p> <p>Note that quoted strings may span tab-delimited cells on an <code>It</code> line. For example,</p>  <p><code>.It &quot;col1 , &lt;TAB&gt; col2 ,&quot; ;</code></p> <p>will preserve the whitespace before both commas, but not the whitespace before the semicolon.</p> <p>See also <code>Bl</code>.</p> </dd> 
<dt><code>Lb</code> <code>lib</code><var>name</var></dt> 
<dd>Specify a library. <p>The <var>name</var> parameter may be a system library, such as <code>z</code> or <code>pam</code>, in which case a small library description is printed next to the linker invocation; or a custom library, in which case the library name is printed in quotes. This is most commonly used in the <i>SYNOPSIS</i> section as described in MANUAL STRUCTURE.</p> <p>Examples:</p> <p><code>.Lb libz</code></p> <p><code>.Lb libmandoc</code></p> </dd> 
<dt><code>Li</code> <var>word ...</var></dt> 
<dd>Request a typewriter (literal) font. Deprecated because on terminal output devices, this is usually indistinguishable from normal text. For literal displays, use <code>Ql</code> (in-line), <code>Dl</code> (single line), or <code>Bd</code> <code>-literal</code> (multi-line) instead.</dd> 
<dt><code>Lk</code> <var>uri</var> [<var>display_name</var>]</dt> 
<dd>Format a hyperlink. <p>Examples:</p> <p><code>.Lk https://bsd.lv &quot;The BSD.lv Project&quot;</code></p> <p><code>.Lk https://bsd.lv</code></p> <p>See also <code>Mt</code>.</p> </dd> 
<dt><code>Lp</code></dt> 
<dd>Deprecated synonym for <code>Pp</code>.</dd> 
<dt><code>Ms</code> <var>name</var></dt> 
<dd>Display a mathematical symbol. <p>Examples:</p> <p><code>.Ms sigma</code></p> <p><code>.Ms aleph</code></p> </dd> 
<dt><code>Mt</code> <var>localpart</var>@<var>domain</var></dt> 
<dd>Format a “mailto:” hyperlink. <p>Examples:</p> <p><code>.Mt discuss@manpages.bsd.lv</code></p> <p><code>.An Kristaps Dzonsons Aq Mt kristaps@bsd.lv</code></p> </dd> 
<dt><code>Nd</code> <var>line</var></dt> 
<dd>A one line description of the manual's content. This is the mandatory last macro of the <i>NAME</i> section and not appropriate for other sections. <p>Examples:</p> <p><code>.<code>Nd mdoc language reference</code></code></p> <p><code>.<code>Nd format and display UNIX manuals</code></code></p> <p>The <code>Nd</code> macro technically accepts child macros and terminates with a subsequent <code>Sh</code> invocation. Do not assume this behaviour: some <a href="/docs/linux/man/1-whatis/">whatis</a>(1) database generators are not smart enough to parse more than the line arguments and will display macros verbatim.</p> <p>See also <code>Nm</code>.</p> </dd> 
<dt><code>Nm</code> [<var>name</var>]</dt> 
<dd>The name of the manual page, or — in particular in section 1, 6, and 8 pages — of an additional command or feature documented in the manual page. When first invoked, the <code>Nm</code> macro expects a single argument, the name of the manual page. Usually, the first invocation happens in the <i>NAME</i> section of the page. The specified name will be remembered and used whenever the macro is called again without arguments later in the page. The <code>Nm</code> macro uses Block full-implicit semantics when invoked as the first macro on an input line in the <i>SYNOPSIS</i> section; otherwise, it uses ordinary In-line semantics. <p>Examples:</p> <pre>.Sh SYNOPSIS
.Nm cat
.Op Fl benstuv
.Op Ar</pre> <p>In the <i>SYNOPSIS</i> of section 2, 3 and 9 manual pages, use the <code>Fn</code> macro rather than <code>Nm</code> to mark up the name of the manual page.</p> </dd> 
<dt><code>No</code> <var>word ...</var></dt> 
<dd>Normal text. Closes the scope of any preceding in-line macro. When used after physical formatting macros like <code>Em</code> or <code>Sy</code>, switches back to the standard font face and weight. Can also be used to embed plain text strings in macro lines using semantic annotation macros. <p>Examples:</p> <p><code>.Em italic , Sy bold , No and roman</code></p> <pre>.Sm off
.Cm :C No / Ar pattern No / Ar replacement No /
.Sm on</pre> <p>See also <code>Em</code>, <code>Ql</code>, and <code>Sy</code>.</p> </dd> 
<dt><code>Ns</code></dt> 
<dd>Suppress a space between the output of the preceding macro and the following text or macro. Following invocation, input is interpreted as normal text just like after an <code>No</code> macro. <p>This has no effect when invoked at the start of a macro line.</p> <p>Examples:</p> <p><code>.Ar name Ns = Ns Ar value</code></p> <p><code>.Cm :M Ns Ar pattern</code></p> <p><code>.Fl o Ns Ar output</code></p> <p>See also <code>No</code> and <code>Sm</code>.</p> </dd> 
<dt><code>Nx</code> [<var>version</var>]</dt> 
<dd>Format the NetBSD version provided as an argument, or a default value if no argument is provided. <p>Examples:</p> <p><code>.Nx 5.01</code></p> <p><code>.Nx</code></p> <p>See also <code>At</code>, <code>Bsx</code>, <code>Bx</code>, <code>Dx</code>, <code>Fx</code>, and <code>Ox</code>.</p> </dd> 
<dt><code>Oc</code></dt> 
<dd>Close multi-line <code>Oo</code> context.</dd> 
<dt><code>Oo</code> <var>block</var></dt> 
<dd>Multi-line version of <code>Op</code>. <p>Examples:</p> <pre>.Oo
.Op Fl flag Ns Ar value
.Oc</pre> </dd> 
<dt><code>Op</code> <var>line</var></dt> 
<dd>Optional part of a command line. Prints the argument(s) in brackets. This is most often used in the <i>SYNOPSIS</i> section of section 1 and 8 manual pages. <p>Examples:</p> <p><code>.Op Fl a Ar b</code></p> <p><code>.Op Ar a | b</code></p> <p>See also <code>Oo</code>.</p> </dd> 
<dt><code>Os</code> [<var>system</var> [<var>version</var>]]</dt> 
<dd>Operating system version for display in the page footer. This is the mandatory third macro of any <code>mdoc</code> file. <p>The optional <var>system</var> parameter specifies the relevant operating system or environment. It is suggested to leave it unspecified, in which case <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) uses its <code>-Ios</code> argument or, if that isn't specified either, <var>sysname</var> and <var>release</var> as returned by uname(3).</p> <p>Examples:</p> <p><code>.Os</code></p> <p><code>.Os KTH/CSC/TCS</code></p> <p><code>.Os BSD 4.3</code></p> <p>See also <code>Dd</code> and <code>Dt</code>.</p> </dd> 
<dt><code>Ot</code> <var>functype</var></dt> 
<dd>This macro is obsolete. Use <code>Ft</code> instead; with <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), both have the same effect. <p>Historical <code>mdoc</code> packages described it as “old function type (FORTRAN)”.</p> </dd> 
<dt><code>Ox</code> [<var>version</var>]</dt> 
<dd>Format the OpenBSD version provided as an argument, or a default value if no argument is provided. <p>Examples:</p> <p><code>.Ox 4.5</code></p> <p><code>.Ox</code></p> <p>See also <code>At</code>, <code>Bsx</code>, <code>Bx</code>, <code>Dx</code>, <code>Fx</code>, and <code>Nx</code>.</p> </dd> 
<dt><code>Pa</code> <var>name ...</var></dt> 
<dd>An absolute or relative file system path, or a file or directory name. If an argument is not provided, the character ‘~’ is used as a default. <p>Examples:</p> <p><code>.Pa /usr/bin/mandoc</code></p> <p><code>.Pa /usr/share/man/man7/mdoc.7</code></p> <p>See also <code>Lk</code>.</p> </dd> 
<dt><code>Pc</code></dt> 
<dd>Close parenthesised context opened by <code>Po</code>.</dd> 
<dt><code>Pf</code> <var>prefix macro</var> [<var>argument ...</var>]</dt> 
<dd>Removes the space between its argument and the following macro. It is equivalent to:  <p><code>No</code> \&amp;<var>prefix</var> <code>Ns</code> <var>macro</var> [<var>argument ...</var>]</p> <p>The <var>prefix</var> argument is not parsed for macro names or delimiters, but used verbatim as if it were escaped.</p> <p>Examples:</p> <p><code>.Pf $ Ar variable_name</code></p> <p><code>.Pf . Ar macro_name</code></p> <p><code>.Pf 0x Ar hex_digits</code></p> <p>See also <code>Ns</code> and <code>Sm</code>.</p> </dd> 
<dt><code>Po</code> <var>block</var></dt> 
<dd>Multi-line version of <code>Pq</code>.</dd> 
<dt><code>Pp</code></dt> 
<dd>Break a paragraph. This will assert vertical space between prior and subsequent macros and/or text. <p>Paragraph breaks are not needed before or after <code>Sh</code> or <code>Ss</code> macros or before displays (<code>Bd</code> <var>line</var>) or lists (<code>Bl</code>) unless the <code>-compact</code> flag is given.</p> </dd> 
<dt><code>Pq</code> <var>line</var></dt> 
<dd>Parenthesised enclosure. <p>See also <code>Po</code>.</p> </dd> 
<dt><code>Qc</code></dt> 
<dd>Close quoted context opened by <code>Qo</code>.</dd> 
<dt><code>Ql</code> <var>line</var></dt> 
<dd>In-line literal display. This can be used for complete command invocations and for multi-word code examples when an indented display is not desired. <p>See also <code>Dl</code> and <code>Bd</code> <code>-literal</code>.</p> </dd> 
<dt><code>Qo</code> <var>block</var></dt> 
<dd>Multi-line version of <code>Qq</code>.</dd> 
<dt><code>Qq</code> <var>line</var></dt> 
<dd>Encloses its arguments in &quot;typewriter&quot; double-quotes. Consider using <code>Dq</code>. <p>See also <code>Dq</code>, <code>Sq</code>, and <code>Qo</code>.</p> </dd> 
<dt><code>Re</code></dt> 
<dd>Close an <code>Rs</code> block. Does not have any tail arguments.</dd> 
<dt><code>Rs</code></dt> 
<dd>Begin a bibliographic (“reference”) block. Does not have any head arguments. The block macro may only contain <code>%A</code>, <code>%B</code>, <code>%C</code>, <code>%D</code>, <code>%I</code>, <code>%J</code>, <code>%N</code>, <code>%O</code>, <code>%P</code>, <code>%Q</code>, <code>%R</code>, <code>%T</code>, <code>%U</code>, and <code>%V</code> child macros (at least one must be specified). <p>Examples:</p> <pre>.Rs
.%A J. E. Hopcroft
.%A J. D. Ullman
.%B Introduction to Automata Theory, Languages, and Computation
.%I Addison-Wesley
.%C Reading, Massachusetts
.%D 1979
.Re</pre> <p>If an <code>Rs</code> block is used within a SEE ALSO section, a vertical space is asserted before the rendered output, else the block continues on the current line.</p> </dd> 
<dt><code>Rv</code> <code>-std</code> [<var>function ...</var>]</dt> 
<dd>Insert a standard sentence regarding a function call's return value of 0 on success and -1 on error, with the <var>errno</var> libc global variable set on error. <p>If <var>function</var> is not specified, the document's name set by <code>Nm</code> is used. Multiple <var>function</var> arguments are treated as separate functions.</p> <p>See also <code>Ex</code>.</p> </dd> 
<dt><code>Sc</code></dt> 
<dd>Close single-quoted context opened by <code>So</code>.</dd> 
<dt><code>Sh</code> <var>TITLE LINE</var></dt> 
<dd>Begin a new section. For a list of conventional manual sections, see MANUAL STRUCTURE. These sections should be used unless it's absolutely necessary that custom sections be used. <p>Section names should be unique so that they may be keyed by <code>Sx</code>. Although this macro is parsed, it should not consist of child node or it may not be linked with <code>Sx</code>.</p> <p>See also <code>Pp</code>, <code>Ss</code>, and <code>Sx</code>.</p> </dd> 
<dt><code>Sm</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Switches the spacing mode for output generated from macros. <p>By default, spacing is <code>on</code>. When switched <code>off</code>, no white space is inserted between macro arguments and between the output generated from adjacent macros, but text lines still get normal spacing between words and sentences.</p> <p>When called without an argument, the <code>Sm</code> macro toggles the spacing mode. Using this is not recommended because it makes the code harder to read.</p> </dd> 
<dt><code>So</code> <var>block</var></dt> 
<dd>Multi-line version of <code>Sq</code>.</dd> 
<dt><code>Sq</code> <var>line</var></dt> 
<dd>Encloses its arguments in ‘typewriter’ single-quotes. <p>See also <code>Dq</code>, <code>Qq</code>, and <code>So</code>.</p> </dd> 
<dt><code>Ss</code> <var>Title line</var></dt> 
<dd>Begin a new subsection. Unlike with <code>Sh</code>, there is no convention for the naming of subsections. Except <i>DESCRIPTION</i>, the conventional sections described in MANUAL STRUCTURE rarely have subsections. <p>Sub-section names should be unique so that they may be keyed by <code>Sx</code>. Although this macro is parsed, it should not consist of child node or it may not be linked with <code>Sx</code>.</p> <p>See also <code>Pp</code>, <code>Sh</code>, and <code>Sx</code>.</p> </dd> 
<dt><code>St</code> <code>-</code><var>abbreviation</var></dt> 
<dd>Replace an abbreviation for a standard with the full form. The following standards are recognised. Where multiple lines are given without a blank line in between, they all refer to the same standard, and using the first form is recommended. <dl> 
<dt>C language standards</dt> 
<dd>  <dl> 
<dt>-ansiC</dt> 
<dd>ANSI X3.159-1989 (“ANSI C89”)</dd> 
<dt>-ansiC-89</dt> 
<dd>ANSI X3.159-1989 (“ANSI C89”)</dd> 
<dt>-isoC</dt> 
<dd>ISO/IEC 9899:1990 (“ISO C90”)</dd> 
<dt>-isoC-90</dt> 
<dd>ISO/IEC 9899:1990 (“ISO C90”) <br/> The original C standard.  </dd> 
<dt>-isoC-amd1</dt> 
<dd>ISO/IEC 9899/AMD1:1995 (“ISO C90, Amendment 1”)  </dd> 
<dt>-isoC-tcor1</dt> 
<dd>ISO/IEC 9899/TCOR1:1994 (“ISO C90, Technical Corrigendum 1”)  </dd> 
<dt>-isoC-tcor2</dt> 
<dd>ISO/IEC 9899/TCOR2:1995 (“ISO C90, Technical Corrigendum 2”)  </dd> 
<dt>-isoC-99</dt> 
<dd>ISO/IEC 9899:1999 (“ISO C99”) <br/> The second major version of the C language standard.  </dd> 
<dt>-isoC-2011</dt> 
<dd>ISO/IEC 9899:2011 (“ISO C11”) <br/> The third major version of the C language standard.</dd> </dl> </dd> 
<dt>POSIX.1 before the Single UNIX Specification</dt> 
<dd>  <dl> 
<dt>-p1003.1-88</dt> 
<dd>IEEE Std 1003.1-1988 (“POSIX.1”)</dd> 
<dt>-p1003.1</dt> 
<dd>IEEE Std 1003.1 (“POSIX.1”) <br/> The original POSIX standard, based on ANSI C.  </dd> 
<dt>-p1003.1-90</dt> 
<dd>IEEE Std 1003.1-1990 (“POSIX.1”)</dd> 
<dt>-iso9945-1-90</dt> 
<dd>ISO/IEC 9945-1:1990 (“POSIX.1”) <br/> The first update of POSIX.1.  </dd> 
<dt>-p1003.1b-93</dt> 
<dd>IEEE Std 1003.1b-1993 (“POSIX.1b”)</dd> 
<dt>-p1003.1b</dt> 
<dd>IEEE Std 1003.1b (“POSIX.1b”) <br/> Real-time extensions.  </dd> 
<dt>-p1003.1c-95</dt> 
<dd>IEEE Std 1003.1c-1995 (“POSIX.1c”) <br/> POSIX thread interfaces.  </dd> 
<dt>-p1003.1i-95</dt> 
<dd>IEEE Std 1003.1i-1995 (“POSIX.1i”) <br/> Technical Corrigendum.  </dd> 
<dt>-p1003.1-96</dt> 
<dd>ISO/IEC 9945-1:1996 (“POSIX.1”)</dd> 
<dt>-iso9945-1-96</dt> 
<dd>ISO/IEC 9945-1:1996 (“POSIX.1”) <br/> Includes POSIX.1-1990, 1b, 1c, and 1i.</dd> </dl> </dd> 
<dt>X/Open Portability Guide version 4 and related standards</dt> 
<dd>  <dl> 
<dt>-xpg3</dt> 
<dd>X/Open Portability Guide Issue 3 (“XPG3”) <br/> An XPG4 precursor, published in 1989.  </dd> 
<dt>-p1003.2</dt> 
<dd>IEEE Std 1003.2 (“POSIX.2”)</dd> 
<dt>-p1003.2-92</dt> 
<dd>IEEE Std 1003.2-1992 (“POSIX.2”)</dd> 
<dt>-iso9945-2-93</dt> 
<dd>ISO/IEC 9945-2:1993 (“POSIX.2”) <br/> An XCU4 precursor.  </dd> 
<dt>-p1003.2a-92</dt> 
<dd>IEEE Std 1003.2a-1992 (“POSIX.2”) <br/> Updates to POSIX.2.  </dd> 
<dt>-xpg4</dt> 
<dd>X/Open Portability Guide Issue 4 (“XPG4”) <br/> Based on POSIX.1 and POSIX.2, published in 1992.</dd> </dl> </dd> 
<dt>Single UNIX Specification version 1 and related standards</dt> 
<dd>  <dl> 
<dt>-susv1</dt> 
<dd>Version 1 of the Single UNIX Specification (“SUSv1”)</dd> 
<dt>-xpg4.2</dt> 
<dd>X/Open Portability Guide Issue 4, Version 2 (“XPG4.2”) <br/> This standard was published in 1994. It was used as the basis for UNIX 95 certification. The following three refer to parts of it.  </dd> 
<dt>-xsh4.2</dt> 
<dd>X/Open System Interfaces and Headers Issue 4, Version 2 (“XSH4.2”)  </dd> 
<dt>-xcurses4.2</dt> 
<dd>X/Open Curses Issue 4, Version 2 (“XCURSES4.2”)  </dd> 
<dt>-p1003.1g-2000</dt> 
<dd>IEEE Std 1003.1g-2000 (“POSIX.1g”) <br/> Networking APIs, including sockets.  </dd> 
<dt>-svid4</dt> 
<dd>System V Interface Definition, Fourth Edition (“SVID4”), <br/> Published in 1995.</dd> </dl> </dd> 
<dt>Single UNIX Specification version 2 and related standards</dt> 
<dd>  <dl> 
<dt>-susv2</dt> 
<dd>Version 2 of the Single UNIX Specification (“SUSv2”) This Standard was published in 1997 and is also called X/Open Portability Guide version 5. It was used as the basis for UNIX 98 certification. The following refer to parts of it.  </dd> 
<dt>-xbd5</dt> 
<dd>X/Open Base Definitions Issue 5 (“XBD5”)  </dd> 
<dt>-xsh5</dt> 
<dd>X/Open System Interfaces and Headers Issue 5 (“XSH5”)  </dd> 
<dt>-xcu5</dt> 
<dd>X/Open Commands and Utilities Issue 5 (“XCU5”)  </dd> 
<dt>-xns5</dt> 
<dd>X/Open Networking Services Issue 5 (“XNS5”)</dd> 
<dt>-xns5.2</dt> 
<dd>X/Open Networking Services Issue 5.2 (“XNS5.2”)</dd> </dl> </dd> 
<dt>Single UNIX Specification version 3</dt> 
<dd>  <dl> 
<dt>-p1003.1-2001</dt> 
<dd>IEEE Std 1003.1-2001 (“POSIX.1”)</dd> 
<dt>-susv3</dt> 
<dd>Version 3 of the Single UNIX Specification (“SUSv3”) <br/> This standard is based on C99, SUSv2, POSIX.1-1996, 1d, and 1j. It is also called X/Open Portability Guide version 6. It is used as the basis for UNIX 03 certification.  </dd> 
<dt>-p1003.1-2004</dt> 
<dd>IEEE Std 1003.1-2004 (“POSIX.1”) <br/> The second and last Technical Corrigendum.</dd> </dl> </dd> 
<dt>Single UNIX Specification version 4</dt> 
<dd>  <dl> 
<dt>-p1003.1-2008</dt> 
<dd>IEEE Std 1003.1-2008 (“POSIX.1”)</dd> 
<dt>-susv4</dt> 
<dd>Version 4 of the Single UNIX Specification (“SUSv4”) <br/> This standard is also called X/Open Portability Guide version 7.</dd> </dl> </dd> 
<dt>Other standards</dt> 
<dd>  <dl> 
<dt>-ieee754</dt> 
<dd>IEEE Std 754-1985 <br/> Floating-point arithmetic.  </dd> 
<dt>-iso8601</dt> 
<dd>ISO 8601 <br/> Representation of dates and times, published in 1988.  </dd> 
<dt>-iso8802-3</dt> 
<dd>ISO 8802-3: 1989 <br/> Ethernet local area networks.  </dd> 
<dt>-ieee1275-94</dt> 
<dd>IEEE Std 1275-1994 (“Open Firmware”)</dd> </dl> </dd> </dl> </dd> 
<dt><code>Sx</code> <var>Title line</var></dt> 
<dd>Reference a section or subsection in the same manual page. The referenced section or subsection name must be identical to the enclosed argument, including whitespace. <p>Examples:</p> <p><code>.Sx MANUAL STRUCTURE</code></p> <p>See also <code>Sh</code> and <code>Ss</code>.</p> </dd> 
<dt><code>Sy</code> <var>word ...</var></dt> 
<dd>Request a boldface font. <p>This is most often used to indicate importance or seriousness (not to be confused with stress emphasis, see <code>Em</code>). When none of the semantic macros fit, it is also adequate for syntax elements that have to be given or that appear verbatim.</p> <p>Examples:</p> <pre>.Sy Warning :
If
.Sy s
appears in the owner permissions, set-user-ID mode is set.
This utility replaces the former
.Sy dumpdir
program.</pre> <p>See also <code>Em</code>, <code>No</code>, and <code>Ql</code>.</p> </dd> 
<dt><code>Ta</code></dt> 
<dd>Table cell separator in <code>Bl</code> <code>-column</code> lists; can only be used below <code>It</code>.</dd> 
<dt><code>Tg</code> [<var>term</var>]</dt> 
<dd>Announce that the next input line starts a definition of the <var>term</var>. This macro must appear alone on its own input line. The argument defaults to the first argument of the first macro on the next line. The argument may not contain whitespace characters, not even when it is quoted. This macro is a <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) extension and is typically ignored by other formatters. <p>When viewing terminal output with <a href="/docs/linux/man/1-less/">less</a>(1), the interactive <code>:t</code> command can be used to go to the definition of the <var>term</var> as described for the <code>MANPAGER</code> variable in <a href="/docs/linux/man/1-man/">man</a>(1); when producing HTML output, a fragment identifier (<code>id</code> attribute) is generated, to be used for deep linking to this place of the document.</p> <p>In most cases, adding a <code>Tg</code> macro would be redundant because <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) is able to automatically tag most definitions. This macro is intended for cases where automatic tagging of a <var>term</var> is unsatisfactory, for example if a definition is not tagged automatically (false negative) or if places are tagged that do not define the <var>term</var> (false positives). When there is at least one <code>Tg</code> macro for a <var>term</var>, no other places are automatically marked as definitions of that <var>term</var>.</p> </dd> 
<dt><code>Tn</code> <var>word ...</var></dt> 
<dd>Supported only for compatibility, do not use this in new manuals. Even though the macro name (“tradename”) suggests a semantic function, historic usage is inconsistent, mostly using it as a presentation-level macro to request a small caps font.</dd> 
<dt><code>Ud</code></dt> 
<dd>Supported only for compatibility, do not use this in new manuals. Prints out “currently under development.”</dd> 
<dt><code>Ux</code></dt> 
<dd>Supported only for compatibility, do not use this in new manuals. Prints out “UNIX”.</dd> 
<dt><code>Va</code> [<var>type</var>] <var>identifier ...</var></dt> 
<dd>A variable name. <p>Examples:</p> <p><code>.Va foo</code></p> <p><code>.Va const char *bar</code></p> ; <p>For function arguments and parameters, use <code>Fa</code> instead. For declarations of global variables in the <i>SYNOPSIS</i> section, use <code>Vt</code>.</p> </dd> 
<dt><code>Vt</code> <var>type</var> [<var>identifier</var>]</dt> 
<dd>A variable type. <p>This is also used for indicating global variables in the <i>SYNOPSIS</i> section, in which case a variable name is also specified. Note that it accepts Block partial-implicit syntax when invoked as the first macro on an input line in the <i>SYNOPSIS</i> section, else it accepts ordinary In-line syntax. In the former case, this macro starts a new output line, and a blank line is inserted in front if there is a preceding function definition or include directive.</p> <p>Examples:</p> <p><code>.Vt unsigned char</code></p> <p><code>.Vt extern const char * const sys_signame[] ;</code></p> <p>For parameters in function prototypes, use <code>Fa</code> instead, for function return types <code>Ft</code>, and for variable names outside the <i>SYNOPSIS</i> section <code>Va</code>, even when including a type with the name. See also MANUAL STRUCTURE.</p> </dd> 
<dt><code>Xc</code></dt> 
<dd>Close a scope opened by <code>Xo</code>.</dd> 
<dt><code>Xo</code> <var>block</var></dt> 
<dd>Extend the header of an <code>It</code> macro or the body of a partial-implicit block macro beyond the end of the input line. This macro originally existed to work around the 9-argument limit of historic <a href="/docs/linux/man/7-roff/">roff</a>(7).</dd> 
<dt><code>Xr</code> <var>name section</var></dt> 
<dd>Link to another manual (&quot;cross-reference&quot;). <p>Cross reference the <var>name</var> and <var>section</var> number of another man page.</p> <p>Examples:</p> <p><code>.Xr mandoc 1</code></p> <p><code>.Xr mandoc 1 ;</code></p> <p><code>.Xr mandoc 1 Ns s behaviour</code></p> </dd>
</dl> <h2>MACRO SYNTAX</h2>
<p>The syntax of a macro depends on its classification. In this section, ‘-arg’ refers to macro arguments, which may be followed by zero or more ‘parm’ parameters; ‘Yo’ opens the scope of a macro; and if specified, ‘Yc’ closes it out.</p>
<p>The <i>Callable</i> column indicates that the macro may also be called by passing its name as an argument to another macro. For example, ‘.Op Fl O Ar file’ produces ‘[<code>-O</code> <var>file</var>]’. To prevent a macro call and render the macro name literally, escape it by prepending a zero-width space, ‘\&amp;’. For example, ‘Op \&amp;Fl O’ produces ‘[Fl O]’. If a macro is not callable but its name appears as an argument to another macro, it is interpreted as opaque text. For example, ‘.Fl Sh’ produces ‘<code>-Sh</code>’.</p>
<p>The <i>Parsed</i> column indicates whether the macro may call other macros by receiving their names as arguments. If a macro is not parsed but the name of another macro appears as an argument, it is interpreted as opaque text.</p>
<p>The <i>Scope</i> column, if applicable, describes closure rules.</p> <h3>Block full-explicit</h3>
<p>Multi-line scope closed by an explicit closing macro. All macros contains bodies; only <code>Bf</code> and (optionally) <code>Bl</code> contain a head.</p> <pre>.Yo [-arg [parm...]] [head...]
[body...]
.Yc</pre> <table> <tr> <td><i>Macro</i></td> <td><i>Callable</i></td> <td><i>Parsed</i></td> <td><i>Scope</i></td> </tr> <tr> <td><code>Bd</code></td> <td>No</td> <td>No</td> <td>closed by <code>Ed</code></td> </tr> <tr> <td><code>Bf</code></td> <td>No</td> <td>No</td> <td>closed by <code>Ef</code></td> </tr> <tr> <td><code>Bk</code></td> <td>No</td> <td>No</td> <td>closed by <code>Ek</code></td> </tr> <tr> <td><code>Bl</code></td> <td>No</td> <td>No</td> <td>closed by <code>El</code></td> </tr> <tr> <td><code>Ed</code></td> <td>No</td> <td>No</td> <td>opened by <code>Bd</code></td> </tr> <tr> <td><code>Ef</code></td> <td>No</td> <td>No</td> <td>opened by <code>Bf</code></td> </tr> <tr> <td><code>Ek</code></td> <td>No</td> <td>No</td> <td>opened by <code>Bk</code></td> </tr> <tr> <td><code>El</code></td> <td>No</td> <td>No</td> <td>opened by <code>Bl</code></td> </tr>
</table> <h3>Block full-implicit</h3>
<p>Multi-line scope closed by end-of-file or implicitly by another macro. All macros have bodies; some (<code>It</code> <code>-bullet</code>, <code>-hyphen</code>, <code>-dash</code>, <code>-enum</code>, <code>-item</code>) don't have heads; only one (<code>It</code> in <code>Bl</code> <code>-column</code>) has multiple heads.</p> <pre>.Yo [-arg [parm...]] [head... [Ta head...]]
[body...]</pre> <table> <tr> <td><i>Macro</i></td> <td><i>Callable</i></td> <td><i>Parsed</i></td> <td><i>Scope</i></td> </tr> <tr> <td><code>It</code></td> <td>No</td> <td>Yes</td> <td>closed by <code>It</code>, <code>El</code></td> </tr> <tr> <td><code>Nd</code></td> <td>No</td> <td>No</td> <td>closed by <code>Sh</code></td> </tr> <tr> <td><code>Nm</code></td> <td>No</td> <td>Yes</td> <td>closed by <code>Nm</code>, <code>Sh</code>, <code>Ss</code></td> </tr> <tr> <td><code>Sh</code></td> <td>No</td> <td>Yes</td> <td>closed by <code>Sh</code></td> </tr> <tr> <td><code>Ss</code></td> <td>No</td> <td>Yes</td> <td>closed by <code>Sh</code>, <code>Ss</code></td> </tr>
</table>
<p>Note that the <code>Nm</code> macro is a Block full-implicit macro only when invoked as the first macro in a <i>SYNOPSIS</i> section line, else it is In-line.</p> <h3>Block partial-explicit</h3>
<p>Like block full-explicit, but also with single-line scope. Each has at least a body and, in limited circumstances, a head (<code>Fo</code>, <code>Eo</code>) and/or tail (<code>Ec</code>).</p> <pre>.Yo [-arg [parm...]] [head...]
[body...]
.Yc [tail...]

.Yo [-arg [parm...]] [head...] [body...] Yc [tail...]</pre> <table> <tr> <td><i>Macro</i></td> <td><i>Callable</i></td> <td><i>Parsed</i></td> <td><i>Scope</i></td> </tr> <tr> <td><code>Ac</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>Ao</code></td> </tr> <tr> <td><code>Ao</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Ac</code></td> </tr> <tr> <td><code>Bc</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Bo</code></td> </tr> <tr> <td><code>Bo</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>Bc</code></td> </tr> <tr> <td><code>Brc</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>Bro</code></td> </tr> <tr> <td><code>Bro</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Brc</code></td> </tr> <tr> <td><code>Dc</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>Do</code></td> </tr> <tr> <td><code>Do</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Dc</code></td> </tr> <tr> <td><code>Ec</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>Eo</code></td> </tr> <tr> <td><code>Eo</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Ec</code></td> </tr> <tr> <td><code>Fc</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>Fo</code></td> </tr> <tr> <td><code>Fo</code></td> <td>No</td> <td>No</td> <td>closed by <code>Fc</code></td> </tr> <tr> <td><code>Oc</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Oo</code></td> </tr> <tr> <td><code>Oo</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>Oc</code></td> </tr> <tr> <td><code>Pc</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Po</code></td> </tr> <tr> <td><code>Po</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>Pc</code></td> </tr> <tr> <td><code>Qc</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>Oo</code></td> </tr> <tr> <td><code>Qo</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Oc</code></td> </tr> <tr> <td><code>Re</code></td> <td>No</td> <td>No</td> <td>opened by <code>Rs</code></td> </tr> <tr> <td><code>Rs</code></td> <td>No</td> <td>No</td> <td>closed by <code>Re</code></td> </tr> <tr> <td><code>Sc</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>So</code></td> </tr> <tr> <td><code>So</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Sc</code></td> </tr> <tr> <td><code>Xc</code></td> <td>Yes</td> <td>Yes</td> <td>opened by <code>Xo</code></td> </tr> <tr> <td><code>Xo</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Xc</code></td> </tr>
</table> <h3>Block partial-implicit</h3>
<p>Like block full-implicit, but with single-line scope closed by the end of the line.</p> <pre>.Yo [-arg [val...]] [body...] [res...]</pre> <table> <tr> <td><i>Macro</i></td> <td><i>Callable</i></td> <td><i>Parsed</i></td> </tr> <tr> <td><code>Aq</code></td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td><code>Bq</code></td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td><code>Brq</code></td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td><code>D1</code></td> <td>No</td> <td>Yes</td> </tr> <tr> <td><code>Dl</code></td> <td>No</td> <td>Yes</td> </tr> <tr> <td><code>Dq</code></td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td><code>En</code></td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td><code>Op</code></td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td><code>Pq</code></td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td><code>Ql</code></td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td><code>Qq</code></td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td><code>Sq</code></td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td><code>Vt</code></td> <td>Yes</td> <td>Yes</td> </tr>
</table>
<p>Note that the <code>Vt</code> macro is a Block partial-implicit only when invoked as the first macro in a <i>SYNOPSIS</i> section line, else it is In-line.</p> <h3>Special block macro</h3>
<p>The <code>Ta</code> macro can only be used below <code>It</code> in <code>Bl</code> <code>-column</code> lists. It delimits blocks representing table cells; these blocks have bodies, but no heads.</p>
<table> <tr> <td><i>Macro</i></td> <td><i>Callable</i></td> <td><i>Parsed</i></td> <td><i>Scope</i></td> </tr> <tr> <td><code>Ta</code></td> <td>Yes</td> <td>Yes</td> <td>closed by <code>Ta</code>, <code>It</code></td> </tr>
</table> <h3>In-line</h3>
<p>Closed by the end of the line, fixed argument lengths, and/or subsequent macros. In-line macros have only text children. If a number (or inequality) of arguments is (n), then the macro accepts an arbitrary number of arguments.</p> <pre>.Yo [-arg [val...]] [args...] [res...]

.Yo [-arg [val...]] [args...] Yc...

.Yo [-arg [val...]] arg0 arg1 argN</pre> <table> <tr> <td><i>Macro</i></td> <td><i>Callable</i></td> <td><i>Parsed</i></td> <td><i>Arguments</i></td> </tr> <tr> <td><code>%A</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%B</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%C</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%D</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%I</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%J</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%N</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%O</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%P</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%Q</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%R</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%T</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%U</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>%V</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>Ad</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>An</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Ap</code></td> <td>Yes</td> <td>Yes</td> <td>0</td> </tr> <tr> <td><code>Ar</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>At</code></td> <td>Yes</td> <td>Yes</td> <td>1</td> </tr> <tr> <td><code>Bsx</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>Bt</code></td> <td>No</td> <td>No</td> <td>0</td> </tr> <tr> <td><code>Bx</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>Cd</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Cm</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Db</code></td> <td>No</td> <td>No</td> <td>1</td> </tr> <tr> <td><code>Dd</code></td> <td>No</td> <td>No</td> <td>n</td> </tr> <tr> <td><code>Dt</code></td> <td>No</td> <td>No</td> <td>n</td> </tr> <tr> <td><code>Dv</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Dx</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>Em</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Er</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Es</code></td> <td>Yes</td> <td>Yes</td> <td>2</td> </tr> <tr> <td><code>Ev</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Ex</code></td> <td>No</td> <td>No</td> <td>n</td> </tr> <tr> <td><code>Fa</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Fd</code></td> <td>No</td> <td>No</td> <td>&gt;0</td> </tr> <tr> <td><code>Fl</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>Fn</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Fr</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Ft</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Fx</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>Hf</code></td> <td>No</td> <td>No</td> <td>n</td> </tr> <tr> <td><code>Ic</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>In</code></td> <td>No</td> <td>No</td> <td>1</td> </tr> <tr> <td><code>Lb</code></td> <td>No</td> <td>No</td> <td>1</td> </tr> <tr> <td><code>Li</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Lk</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Lp</code></td> <td>No</td> <td>No</td> <td>0</td> </tr> <tr> <td><code>Ms</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Mt</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Nm</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>No</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Ns</code></td> <td>Yes</td> <td>Yes</td> <td>0</td> </tr> <tr> <td><code>Nx</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>Os</code></td> <td>No</td> <td>No</td> <td>n</td> </tr> <tr> <td><code>Ot</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Ox</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>Pa</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>Pf</code></td> <td>Yes</td> <td>Yes</td> <td>1</td> </tr> <tr> <td><code>Pp</code></td> <td>No</td> <td>No</td> <td>0</td> </tr> <tr> <td><code>Rv</code></td> <td>No</td> <td>No</td> <td>n</td> </tr> <tr> <td><code>Sm</code></td> <td>No</td> <td>No</td> <td>&lt;2</td> </tr> <tr> <td><code>St</code></td> <td>No</td> <td>Yes</td> <td>1</td> </tr> <tr> <td><code>Sx</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Sy</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Tg</code></td> <td>No</td> <td>No</td> <td>&lt;2</td> </tr> <tr> <td><code>Tn</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Ud</code></td> <td>No</td> <td>No</td> <td>0</td> </tr> <tr> <td><code>Ux</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>Va</code></td> <td>Yes</td> <td>Yes</td> <td>n</td> </tr> <tr> <td><code>Vt</code></td> <td>Yes</td> <td>Yes</td> <td>&gt;0</td> </tr> <tr> <td><code>Xr</code></td> <td>Yes</td> <td>Yes</td> <td>2</td> </tr>
</table> <h3>Delimiters</h3>
<p>When a macro argument consists of one single input character considered as a delimiter, the argument gets special handling. This does not apply when delimiters appear in arguments containing more than one character. Consequently, to prevent special handling and just handle it like any other argument, a delimiter can be escaped by prepending a zero-width space (‘\&amp;’). In text lines, delimiters never need escaping, but may be used as normal punctuation.</p>
<p>For many macros, when the leading arguments are opening delimiters, these delimiters are put before the macro scope, and when the trailing arguments are closing delimiters, these delimiters are put after the macro scope. Spacing is suppressed after opening delimiters and before closing delimiters. For example,</p>

<p>.Aq ( [ word ] ) .</p>
<p>renders as:</p>

<p>([⟨word⟩</p><p>]).</p><p>Opening delimiters are:</p>
 <dl> 
<dt>(</dt> 
<dd>left parenthesis</dd> 
<dt>[</dt> 
<dd>left bracket</dd>
</dl> <p>Closing delimiters are:</p>
 <dl> 
<dt>.</dt> 
<dd>period</dd> 
<dt>,</dt> 
<dd>comma</dd> 
<dt>:</dt> 
<dd>colon</dd> 
<dt>;</dt> 
<dd>semicolon</dd> 
<dt>)</dt> 
<dd>right parenthesis</dd> 
<dt>]</dt> 
<dd>right bracket</dd> 
<dt>?</dt> 
<dd>question mark</dd> 
<dt>!</dt> 
<dd>exclamation mark</dd>
</dl> <p>Note that even a period preceded by a backslash (‘\.’) gets this special handling; use ‘\&amp;.’ to prevent that.</p>
<p>Many in-line macros interrupt their scope when they encounter delimiters, and resume their scope when more arguments follow that are not delimiters. For example,</p>

<p>.Fl a ( b | c \*(Ba d ) e</p>
<p>renders as:</p>

<p><code>-a</code> (<code>-b</code> | <code>-c</code> | <code>-d</code>) <code>-e</code></p>
<p>This applies to both opening and closing delimiters, and also to the middle delimiter, which does not suppress spacing:</p>
 <dl> 
<dt>|</dt> 
<dd>vertical bar</dd>
</dl> <p>As a special case, the predefined string \*(Ba is handled and rendered in the same way as a plain ‘|’ character. Using this predefined string is not recommended in new manuals.</p>
<p>Appending a zero-width space (‘\&amp;’) to the end of an input line is also useful to prevent the interpretation of a trailing period, exclamation or question mark as the end of a sentence, for example when an abbreviation happens to occur at the end of a text or macro input line.</p> <h3>Font handling</h3>
<p>In <code>mdoc</code> documents, usage of semantic markup is recommended in order to have proper fonts automatically selected; only when no fitting semantic markup is available, consider falling back to Physical markup macros. Whenever any <code>mdoc</code> macro switches the <a href="/docs/linux/man/7-roff/">roff</a>(7) font mode, it will automatically restore the previous font when exiting its scope. Manually switching the font using the <a href="/docs/linux/man/7-roff/">roff</a>(7) ‘<code>\f</code>’ font escape sequences is never required.</p> <h2>COMPATIBILITY</h2>
<p>This section provides an incomplete list of compatibility issues between mandoc and GNU troff (&quot;groff&quot;).</p>
<p>The following problematic behaviour is found in groff:</p>

<ul> <li><code>Pa</code> does not format its arguments when used in the FILES section under certain list types.</li> <li><code>Ta</code> can only be called by other macros, but not at the beginning of a line.</li> <li>‘\f’ (font face) and ‘\F’ (font family face) Text Decoration escapes behave irregularly when specified within line-macro scopes.</li> <li>Negative scaling units return to prior lines. Instead, mandoc truncates them to zero.</li>
</ul>
<p>The following features are unimplemented in mandoc:</p>

<ul> <li><code>Bd</code> <code>-file</code> <var>file</var> is unsupported for security reasons.</li> <li><code>Bd</code> <code>-filled</code> does not adjust the right margin, but is an alias for <code>Bd</code> <code>-ragged</code>.</li> <li><code>Bd</code> <code>-literal</code> does not use a literal font, but is an alias for <code>Bd</code> <code>-unfilled</code>.</li> <li><code>Bd</code> <code>-offset</code> <code>center</code> and <code>-offset</code> <code>right</code> don't work. Groff does not implement centered and flush-right rendering either, but produces large indentations.</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-man/">man</a>(1), <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), eqn(7), <a href="/docs/linux/man/7-man/">man</a>(7), <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7), <a href="/docs/linux/man/7-roff/">roff</a>(7), tbl(7)</p>
<p>The web page <a href="https://mandoc.bsd.lv/mdoc/">extended documentation for the mdoc language</a> provides a few tutorial-style pages for beginners, an extensive style guide for advanced authors, and an alphabetic index helping to choose the best macros for various kinds of content.</p>
<p>The manual page <a href="https://man.voidlinux.org/groff_mdoc">groff_mdoc(7)</a> contained in the “groff” package documents exactly the same language in a somewhat different style.</p> <h2>HISTORY</h2>
<p>The <code>mdoc</code> language first appeared as a troff macro package in 4.4BSD. It was later significantly updated by Werner Lemberg and Ruslan Ermilov in groff-1.17. The standalone implementation that is part of the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) utility written by Kristaps Dzonsons appeared in OpenBSD 4.6.</p> <h2>AUTHORS</h2>
<p>The <code>mdoc</code> reference was written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt;.</p>
