---
title: "groff_mdoc(7)"
name: "groff_mdoc"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff_mdoc/"
description: "groff_mdoc – compose BSD-style manual (man) pages with GNU roff"
---

<p><code>groff_mdoc</code> – compose BSD-style manual (man) pages with GNU roff</p> <h2>Synopsis</h2>
<pre><code>groff
    -mdoc
    file ...</code></pre><h2>Description</h2>
<p>The GNU implementation of the mdoc macro package is part of the <a href="/docs/linux/man/1-groff/">groff</a>(1) document formatting system. mdoc is a structurally- and semantically-oriented package for writing UNIX manual pages with <a href="/docs/linux/man/1-troff/">troff</a>(1). Its predecessor, the <a href="/docs/linux/man/7-man/">man</a>(7) package, primarily addressed page layout and presentational concerns, leaving the selection of fonts and other typesetting details to the individual author. This discretion has led to divergent styling practices among authors using it.</p>
<p>mdoc organizes its macros into <i>domains</i>. The <i>page structure domain</i> lays out the page and comprises titles, section headings, displays, and lists. The <i>general text domain</i> supplies macros to quote or style text, or to interpolate common noun phrases. The <i>manual domain</i> offers semantic macros corresponding to the terminology used by practitioners in discussion of UNIX commands, routines, and files. Manual domain macros distinguish command-line arguments and options, function names, function parameters, pathnames, variables, cross references to other manual pages, and so on. These terms are meaningful both to the author and the readers of a manual page. It is hoped that the resulting increased consistency of the man page corpus will enable easier translation to future documentation tools.</p>
<p>Throughout UNIX documentation, a manual entry is referred to simply as a “man page”, regardless of its length, without gendered implication, and irrespective of the macro package selected for its composition.</p> <h2>Getting started</h2>
<p>The mdoc package attempts to simplify man page authorship and maintenance without requiring mastery of the roff language. This document presents only essential facts about roff. For further background, including a discussion of basic typographical concepts like “breaking”, “filling”, and “adjustment”, see <a href="/docs/linux/man/7-roff/">roff</a>(7). Specialized units of measurement also arise, namely ens, vees, inches, and points, abbreviated “n”, “v”, “i”, and “p”, respectively; see section Measurements of <a href="/docs/linux/man/7-groff/">groff</a>(7).</p>
<p>For brief examples, we employ an arrow notation illustrating a transformation of input on the left to rendered output on the right. Consider the .<code>Dq</code> macro, which double-quotes its arguments.</p> <dl> 
<dt><code>.Dq man page</code></dt> 
<dd>→ “man page”</dd>
</dl> <h3>Usage</h3>
<p>An mdoc <i>macro</i> is <i>called</i> by placing the roff control character, ‘<code>.</code>’ (dot) at the beginning of a line followed by its name. In this document, we often discuss a macro name with this leading dot to identify it clearly, but the dot is <i>not</i> part of its name. Space or tab characters can separate the dot from the macro name. Arguments may follow, separated from the macro name and each other by spaces, but <i>not</i> tabs. The dot at the beginning of the line prepares the formatter to expect a macro name. A dot followed immediately by a newline is ignored; this is called the <i>empty request</i>. To begin an input line with a dot (or a neutral apostrophe ‘<code>'</code>’) in some context other than a macro call, precede it with the ‘<code>\&amp;</code>’ escape sequence; this is a dummy character, not formatted for output. The backslash is the roff escape character; it can appear anywhere and it always followed by at least one more character. If followed by a newline, the backslash escapes the input line break; you can thus keep input lines to a reasonable length without affecting their interpretation.</p>
<p>Macros in GNU troff accept an unlimited number of arguments; other troffs often can't handle more than nine. In some cases, arguments may continue or extend onto the next input line without resort to the ‘<code>\<i>newline</i></code>’ escape sequence; see subsection Extended arguments below. Neutral double quotes <code>&quot;</code> can be used to group multiple words into an argument; see subsection Passing space characters in an argument below.</p>
<p>Most of mdoc's general text and manual domain macros <i>parse</i> their argument lists for <i>callable</i> macro names. This means that an argument in the list matching a general text or manual domain macro name (and defined to be callable) will be called with the remaining arguments when it is encountered. In such cases, the argument, although the name of a macro, is not preceded by a dot. Macro calls can thus be nested. This approach to macro argument processing is a unique characteristic of the mdoc package, not a general feature of roff syntax.</p>
<p>For example, the option macro, .<code>Op</code>, may call the flag and argument macros, .<code>Fl</code> and .<code>Ar</code>, to specify an optional flag with an argument.</p> <dl> 
<dt><code>.Op Fl s Ar bytes</code></dt> 
<dd>→ [<code>-s</code> <var>bytes</var>]</dd>
</dl><p>To prevent a word from being interpreted as a macro name, precede it with the dummy character.</p><dl> 
<dt><code>.Op \&amp;Fl s \&amp;Ar bytes</code></dt> 
<dd>→ [Fl s Ar bytes]</dd>
</dl> <p>In this document, a macro that parses its argument list for other macro names is termed <i>parsed</i>; macros that permit other macros to call them thus are described as <i>callable</i>. This usage is a technical <i>faux pas</i>, since all mdoc macros are in fact interpreted (unless prevented with ‘<code>\&amp;</code>’), but as it is cumbersome to constantly refer to macros as “being able to call other macros”, we employ the term “parsed” instead. Except where explicitly stated, all mdoc macros are parsed and callable.</p>
<p>In the following, we term an mdoc macro that starts a line (with a leading dot) a <i>command</i> if a distinction from those appearing as arguments of other macros is necessary.</p> <h3>Passing space characters in an argument</h3>
<p>Sometimes it is desirable to give a macro an argument containing one or more space characters, for instance to specify a particular arrangement of arguments demanded by the macro. Additionally, quoting multi-word arguments that are to be treated the same makes mdoc work faster; macros that parse arguments do so once (at most) for each. For example, the function command .<code>Fn</code> expects its first argument to be the name of a function and any remaining arguments to be function parameters. Because C language standards mandate the inclusion of types <i>and</i> identifiers in the parameter lists of function definitions, each ‘<code>Fn</code>’ parameter after the first will be at least two words in length, as in “<var>int foo</var>”.</p>
<p>There are a few ways to embed a space in a macro argument. One is to use the unadjustable space escape sequence <code>\</code><i>space</i>. The formatter treats this escape sequence as if it were any other printable character, and will not break a line there as it would a word space when the output line is full. This method is useful for macro arguments that are not expected to straddle an output line boundary, but has a drawback: this space does not adjust as others do when the output line is formatted. An alternative is to use the unbreakable space escape sequence, ‘<code>\~</code>’, which cannot break but does adjust. This groff extension is widely but not perfectly portable. Another method is to enclose the string in double quotes.</p> <dl> 
<dt><code>.Fn fetch char\ *str</code></dt> 
<dd>→ <code>fetch</code>(<var>char *str</var>)</dd> 
<dt><code>.Fn fetch char\~*str</code></dt> 
<dd>→ <code>fetch</code>(<var>char *str</var>)</dd> 
<dt><code>.Fn fetch &quot;char *str&quot;</code></dt> 
<dd>→ <code>fetch</code>(<var>char *str</var>)</dd>
</dl><p>If the ‘<code>\</code>’ before the space in the first example or the double quotes in the third example were omitted, ‘<code>.Fn</code>’ would see three arguments, and the result would contain an undesired comma.</p><dl> 
<dt><code>.Fn fetch char *str</code></dt> 
<dd>→ <code>fetch</code>(<var>char</var>, <var>*str</var>)</dd>
</dl> <h3>Trailing space characters</h3>
<p>It is wise to remove trailing spaces from the ends of input lines. Should the need arise to put a formattable space at the end of a line, do so with the unadjustable or unbreakable space escape sequences.</p> <h3>Formatting the backslash and other glyphs</h3>
<p>When you need the roff escape character ‘<code>\</code>’ to appear in the output, use ‘<code>\e</code>’ or ‘<code>\[rs]</code>’ instead. Strictly, ‘<code>\e</code>’ formats the current escape character; it works reliably as long as no roff request is used to change it, which should never happen in man pages. ‘<code>\[rs]</code>’ is a groff <i>special character</i> escape sequence that explicitly formats the “reverse solidus” (backslash) glyph. In general, use special character escape sequences to format characters outside the ISO 646 (“ASCII”) or Unicode Basic Latin range, and to format correct glyphs for the characters ‘&quot;’, “'”, ‘-’, ‘^’, ‘`’, and ‘~’. <a href="/docs/linux/man/7-groff_char/">groff_char</a>(7) presents the formatter's special character identifiers, annotating those that are portable to legacy systems. Section Predefined strings below lists characters commonly used by mdoc documents.</p> <h3>Other possible pitfalls</h3>
<p>groff mdoc warns when an empty input line is found outside of a <i>display</i>, a topic presented in subsection Examples and displays below. Use empty requests to space the source document for maintenance.</p>
<p>Leading spaces cause a break and are formatted. Avoid this behaviour if possible. Similarly, do not put more than one space between words in an ordinary text line; they are not “normalized” to a single space as other text formatters might do.</p>
<p>Don't try to use the neutral double quote character ‘<code>&quot;</code>’ to represent itself in an argument. Use the special character escape sequence ‘<code>\[dq]</code>’ to format it. Avoid using ‘<code>\[dq]</code>’ for conventional quotation; see subsection Enclosure and quoting macros below.</p>
<p>If your document must be portable to legacy systems like 4.4BSD, special character escape sequences shown here in the form <code>\[</code><var>xx</var>] must be spelled <code>\(</code><var>xx</var> instead. No version of groff or mandoc requires the latter form.</p>
<p>As a typesetting system, roff distinguishes hyphens, minus signs, and dashes of various widths. When inputting a hyphen or dash (“hyphen-minus”) (Unicode U+002D) that should be usable in URLs or copy-and-paste operations to shell prompts or program code, prefix it with the escape character: ‘<code>\-</code>’.</p>
<p>The formatter attempts to detect the ends of sentences and by default puts the equivalent of two spaces between sentences on the same output line; see <a href="/docs/linux/man/7-roff/">roff</a>(7). To defeat this detection in a parsed list of macro arguments, put ‘<code>\&amp;</code>’ before the punctuation mark. Thus,</p> <pre>The
.Ql .
character.
.Pp
The
.Ql \&amp;.
character.
.Pp
.No test .
test
.Pp
.No test.
test</pre><p>gives</p><p>The ‘<code></code>’. character</p><p>The ‘<code>.</code>’ character.</p>
<p>test. test</p>
<p>test. test</p><p>as output. As can be seen in the first and third output lines, mdoc handles punctuation characters specially in macro arguments. This will be explained in section General syntax below.</p><p>A comment in the source file of a man page can begin with ‘<code>.\&quot;</code>’ at the start of an input line, ‘<code>\&quot;</code>’ after other input, or ‘<code>\#</code>’ anywhere (the last is a groff extension); the remainder of any such line is ignored.</p> <h2>A man page template</h2>
<p>Use mdoc to construct a man page from the following template.</p> <pre>.\&quot; The following three macro calls are required.
.Dd date
.Dt identifier [section-id [section-keyword-or-title]]
.Os [package-or-operating system [version-or-release]]
.Sh Name
.Nm topic
.Nd summary-description
.\&quot; The next heading is used in sections 2 and 3.
.\&quot; .Sh Library
.\&quot; The next heading is used in sections 1-4, 6, 8, and 9.
.Sh Synopsis
.Sh Description
.\&quot; Uncomment and populate the following sections as needed.
.\&quot; .Sh &quot;Implementation notes&quot;
.\&quot; The next heading is used in sections 2, 3, and 9.
.\&quot; .Sh &quot;Return values&quot;
.\&quot; The next heading is used in sections 1, 3, 6, and 8.
.\&quot; .Sh Environment
.\&quot; .Sh Files
.\&quot; The next heading is used in sections 1, 6, and 8.
.\&quot; .Sh &quot;Exit status&quot;
.\&quot; .Sh Examples
.\&quot; The next heading is used in sections 1, 4, 6, 8, and 9.
.\&quot; .Sh Diagnostics
.\&quot; .Sh Compatibility
.\&quot; The next heading is used in sections 2, 3, 4, and 9.
.\&quot; .Sh Errors
.\&quot; .Sh &quot;See also&quot;
.\&quot; .Sh Standards
.\&quot; .Sh History
.\&quot; .Sh Authors
.\&quot; .Sh Caveats
.\&quot; .Sh Bugs</pre> <p>The first items in the template are the commands .<code>Dd</code>, .<code>Dt</code>, and .<code>Os</code>. They identify the page and are discussed below in section Title macros.</p>
<p>The remaining items in the template are section headings (.<code>Sh</code>); of which Name and Description are mandatory. These headings are discussed in section Page structure domain, which follows section Manual domain. Familiarize yourself with manual domain macros first; we use them to illustrate the use of page structure domain macros.</p> <h2>Conventions</h2>
<p>In the descriptions of macros below, square brackets surround optional arguments. An ellipsis (‘...’) represents repetition of the preceding argument zero or more times. Alternative values of a parameter are separated with ‘<code>|</code>’. If a mandatory parameter can take one of several alternative values, use braces to enclose the set, with spaces and ‘<code>|</code>’ separating the items.</p> <dl> 
<dt><code>ztar</code> {<code>c</code> | <code>x</code>} [<code>-w</code> [<code>-y</code> | <code>-z</code>]] [<code>-f</code> <var>archive</var>] <var>member</var> ...</dt> <dd style="width: auto;"> </dd>
</dl><p>An alternative to using braces is to separately synopsize distinct operation modes, particularly if the list of valid optional arguments is dependent on the user's choice of a mandatory parameter.</p><dl> 
<dt><code>ztar</code> <code>c</code> [<code>-w</code> [<code>-y</code> | <code>-z</code>]] [<code>-f</code> <var>archive</var>] <var>member</var> ...</dt> <dd style="width: auto;"> </dd> 
<dt><code>ztar</code> <code>x</code> [<code>-w</code> [<code>-y</code> | <code>-z</code>]] [<code>-f</code> <var>archive</var>] <var>member</var> ...</dt> <dd style="width: auto;"> </dd>
</dl> <p>Most macros affect subsequent arguments until another macro or a newline is encountered. For example, ‘<code>.Li ls Bq Ar file</code>’ doesn't produce ‘<code>ls [file]</code>’, but ‘<code>ls</code> [<var>file</var>]’. Consequently, a warning message is emitted for many commands if the first argument is itself a macro, since it cancels the effect of the preceding one. On rare occasions, you might want to format a word along with surrounding brackets as a literal.</p> <dl> 
<dt><code>.Li &quot;ls [file]&quot;</code></dt> 
<dd>→ <code>ls [file]</code> <i># list any files named e, f, i, or l</i></dd>
</dl> <p>Many macros possess an implicit width, used when they are contained in lists and displays. If you avoid relying on these default measurements, you escape potential conflicts with site-local modifications of the mdoc package. Explicit <code>-width</code> and <code>-offset</code> arguments to the .<code>Bl</code> and .<code>Bd</code> macros are preferable.</p> <h2>Title macros</h2>
<p>We present the <b>mandatory</b> title macros first due to their importance even though they formally belong to the page structure domain macros. They designate the page identifier and section of the manual, date of last revision, and the operating system or software project associated with the page. Call each once at the beginning of the document. They populate the page headers and footers, “titles” in roff parlance.</p>
<dl> 
<dt><code>.Dd</code> <var>date</var></dt> 
<dd>This first macro of any mdoc manual records the last modification date of the document source. Arguments are catenated and separated with space characters. <p>Historically, <var>date</var> was written in U.S. traditional format, “<var>Month day</var> , <var>year</var>” where <i>Month</i> is the full month name in English, <i>day</i> an integer without a leading zero, and <i>year</i> the four-digit year. This localism is not enforced, however. groff recommends ISO 8601 format, <i>YYYY-MM-DD.</i> A <var>date</var> of the form ‘<code>$Mdocdate:</code> <var>Month day year</var> <code>$</code>’ is also recognized. It is used in OpenBSD manuals to automatically insert the current date when committing.</p> <p>This macro is neither callable nor parsed.</p> </dd> 
<dt><code>.Dt</code> <var>identifier</var> [<var>section-id</var> [<var>section-keyword-or-title</var>]]</dt> 
<dd><var>identifier</var> and <var>section-id</var> together should uniquely indicate the man page on the system. A <var>section-id</var> that begins with an integer in the range 1–9 or is one of the words ‘<code>unass</code>’, ‘<code>draft</code>’, or ‘<code>paper</code>’ selects a predefined section title. This use of “section” has nothing to do with the section headings otherwise discussed in this page; it arises from the organizational scheme of printed and bound Unix manuals. <p>In this implementation, the following titles are defined for integral section numbers.</p> <table> <tr> <td>1</td> </tr> <tr> <td>2</td> </tr> <tr> <td>3</td> </tr> <tr> <td>4</td> </tr> <tr> <td>5</td> </tr> <tr> <td>6</td> </tr> <tr> <td>7</td> </tr> <tr> <td>8</td> </tr> <tr> <td>9</td> </tr> </table> <p>A section title may be arbitrary or one of the following abbreviations.</p> <table> <tr> <td>USD</td> </tr> <tr> <td>PS1</td> </tr> <tr> <td>AMD</td> </tr> <tr> <td>SMM</td> </tr> <tr> <td>URM</td> </tr> <tr> <td>PRM</td> </tr> <tr> <td>KM </td> </tr> <tr> <td>IND</td> </tr> <tr> <td>LOCAL</td> </tr> <tr> <td>CON</td> </tr> </table> <p>For compatibility, ‘<code>MMI</code>’ can be used for ‘<code>IND</code>’, and ‘<code>LOC</code>’ for ‘<code>LOCAL</code>’. Values from the previous table will specify a new section title. If <var>section-keyword-or-title</var> designates a computer architecture recognized by groff mdoc, its value is prepended to the default section title as specified by the second parameter. By default, the following architecture keywords are defined.</p> <p>acorn26, acorn32, algor, alpha, amd64, amiga, amigappc, arc, arm, arm26, arm32, armish, atari, aviion, beagle, bebox, cats, cesfic, cobalt, dreamcast, emips, evbarm, evbmips, evbppc, evbsh3, ews4800mips, hp300, hp700, hpcarm, hpcmips, hpcsh, hppa, hppa64, i386, ia64, ibmnws, iyonix, landisk, loongson, luna68k, luna88k, m68k, mac68k, macppc, mips, mips64, mipsco, mmeye, mvme68k, mvme88k, mvmeppc, netwinder, news68k, newsmips, next68k, ofppc, palm, pc532, playstation2, pmax, pmppc, powerpc, prep, rs6000, sandpoint, sbmips, sgi, sgimips, sh3, shark, socppc, solbourne, sparc, sparc64, sun2, sun3, tahoe, vax, x68k, x86_64, xen, zaurus</p> <p>If a section title is not determined after the above matches have been attempted, <var>section-keyword-or-title</var> is used.</p> <p>The effects of varying ‘<code>.Dt</code>’ arguments on the page header content are shown below. Observe how ‘<code>\&amp;</code>’ prevents the numeral 2 from being used to look up a predefined section title.</p> <table> <tr> <td>.Dt foo 2</td> <td>→</td> <td>foo(2)</td> <td style="text-align: center;">System Calls Manual</td> <td style="text-align: right;">foo(2)</td> </tr> <tr> <td>.Dt foo 2 m68k</td> <td>→</td> <td>foo(2)</td> <td style="text-align: center;">m68k System Calls Manual</td> <td style="text-align: right;">foo(2)</td> </tr> <tr> <td>.Dt foo 2 baz</td> <td>→</td> <td>foo(2)</td> <td style="text-align: center;">System Calls Manual</td> <td style="text-align: right;">foo(2)</td> </tr> <tr> <td>.Dt foo \&amp;2 baz</td> <td>→</td> <td>foo(2)</td> <td style="text-align: center;">baz</td> <td style="text-align: right;">foo(2)</td> </tr> <tr> <td>.Dt foo &quot;&quot; baz</td> <td>→</td> <td>foo</td> <td style="text-align: center;">baz</td> <td style="text-align: right;">foo</td> </tr> <tr> <td>.Dt foo M Z80</td> <td>→</td> <td>foo(M)</td> <td style="text-align: center;">Z80</td> <td style="text-align: right;">foo(M)</td> </tr> </table> <p>roff strings define section titles and architecture identifiers. Site-specific additions might be found in the file mdoc.local; see section Files below.</p> <p>This macro is neither callable nor parsed.</p> </dd> 
<dt><code>.Os</code> [<var>operating-system-or-package-name</var> [<var>version-or-release</var>]]</dt> 
<dd>This macro associates the document with a software distribution. When composing a man page to be included in the base installation of an operating system, do not provide an argument; mdoc will supply it. In this implementation, that default is “”. It may be overridden in the site configuration file, mdoc.local; see section Files below. A portable software package maintaining its own man pages can supply its name and version number or release identifier as optional arguments. A <i>version-or-release</i> argument should use the standard nomenclature for the software specified. In the following table, recognized <i>version-or-release</i> arguments for some predefined operating systems are listed. As with .<code>Dt</code>, site additions might be defined in mdoc.local. <dl> 
<dt>ATT</dt> 
<dd>7th, 7, III, 3, V, V.2, V.3, V.4</dd> 
<dt>BSD</dt> 
<dd>3, 4, 4.1, 4.2, 4.3, 4.3t, 4.3T, 4.3r, 4.3R, 4.4</dd> 
<dt>NetBSD</dt> 
<dd>0.8, 0.8a, 0.9, 0.9a, 1.0, 1.0a, 1.1, 1.2, 1.2a, 1.2b, 1.2c, 1.2d, 1.2e, 1.3, 1.3a, 1.4, 1.4.1, 1.4.2, 1.4.3, 1.5, 1.5.1, 1.5.2, 1.5.3, 1.6, 1.6.1, 1.6.2, 1.6.3, 2.0, 2.0.1, 2.0.2, 2.0.3, 2.1, 3.0, 3.0.1, 3.0.2, 3.0.3, 3.1, 3.1.1, 4.0, 4.0.1, 5.0, 5.0.1, 5.0.2, 5.1, 5.1.2, 5.1.3, 5.1.4, 5.2, 5.2.1, 5.2.2, 6.0, 6.0.1, 6.0.2, 6.0.3, 6.0.4, 6.0.5, 6.0.6, 6.1, 6.1.1, 6.1.2, 6.1.3, 6.1.4, 6.1.5, 7.0, 7.0.1, 7.0.2, 7.1, 7.1.1, 7.1.2, 7.2, 8.0, 8.1</dd> 
<dt>FreeBSD</dt> 
<dd>1.0, 1.1, 1.1.5, 1.1.5.1, 2.0, 2.0.5, 2.1, 2.1.5, 2.1.6, 2.1.7, 2.2, 2.2.1, 2.2.2, 2.2.5, 2.2.6, 2.2.7, 2.2.8, 2.2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 4.0, 4.1, 4.1.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.6.2, 4.7, 4.8, 4.9, 4.10, 4.11, 5.0, 5.1, 5.2, 5.2.1, 5.3, 5.4, 5.5, 6.0, 6.1, 6.2, 6.3, 6.4, 7.0, 7.1, 7.2, 7.3, 7.4, 8.0, 8.1, 8.2, 8.3, 8.4, 9.0, 9.1, 9.2, 9.3, 10.0, 10.1, 10.2, 10.3, 10.4, 11.0, 11.1, 11.2, 11.3, 12.0, 12.1</dd> 
<dt>OpenBSD</dt> 
<dd>2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6.0, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6</dd> 
<dt>DragonFly</dt> 
<dd>1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.8.1, 1.9, 1.10, 1.11, 1.12, 1.12.2, 1.13, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 2.9.1, 2.10, 2.10.1, 2.11, 2.12, 2.13, 3.0, 3.0.1, 3.0.2, 3.1, 3.2, 3.2.1, 3.2.2, 3.3, 3.4, 3.4.1, 3.4.2, 3.4.3, 3.5, 3.6, 3.6.1, 3.6.2, 3.7, 3.8, 3.8.1, 3.8.2, 4.0, 4.0.1, 4.0.2, 4.0.3, 4.0.4, 4.0.5, 4.0.6, 4.1, 4.2, 4.2.1, 4.2.2, 4.2.3, 4.2.4, 4.3, 4.4, 4.4.1, 4.4.2, 4.4.3, 4.5, 4.6, 4.6.1, 4.6.2, 4.7, 4.8, 4.8.1, 4.9, 5.0, 5.0.1, 5.0.2, 5.1, 5.2, 5.2.1, 5.2.2, 5.3, 5.4, 5.4.1, 5.4.2, 5.4.3, 5.5, 5.6, 5.6.1, 5.6.2</dd> 
<dt>Darwin</dt> 
<dd>8.0.0, 8.1.0, 8.2.0, 8.3.0, 8.4.0, 8.5.0, 8.6.0, 8.7.0, 8.8.0, 8.9.0, 8.10.0, 8.11.0, 9.0.0, 9.1.0, 9.2.0, 9.3.0, 9.4.0, 9.5.0, 9.6.0, 9.7.0, 9.8.0, 10.0.0, 10.1.0, 10.2.0, 10.3.0, 10.4.0, 10.5.0, 10.6.0, 10.7.0, 10.8.0, 11.0.0, 11.1.0, 11.2.0, 11.3.0, 11.4.0, 11.5.0, 12.0.0, 12.1.0, 12.2.0, 13.0.0, 13.1.0, 13.2.0, 13.3.0, 13.4.0, 14.0.0, 14.1.0, 14.2.0, 14.3.0, 14.4.0, 14.5.0, 15.0.0, 15.1.0, 15.2.0, 15.3.0, 15.4.0, 15.5.0, 15.6.0, 16.0.0, 16.1.0, 16.2.0, 16.3.0, 16.4.0, 16.5.0, 16.6.0, 17.0.0, 17.1.0, 17.2.0, 17.3.0, 17.4.0, 17.5.0, 17.6.0, 17.7.0, 18.0.0, 18.1.0, 18.2.0, 18.3.0, 18.4.0, 18.5.0, 18.6.0, 18.7.0, 19.0.0, 19.1.0, 19.2.0</dd> </dl> <p>Historically, the first argument used with .<code>Dt</code> was <code>BSD</code> or <code>ATT</code>. An unrecognized version argument after <code>ATT</code> is replaced with “UNIX”; for other predefined abbreviations, it is ignored and a warning diagnostic emitted. Otherwise, unrecognized arguments are displayed verbatim in the page footer. For instance, this page uses “<code>.Os groff 1.24.1</code>” whereas a locally produced page might employ “<code>.Os &quot;UXYZ CS Department&quot;</code>”, omitting versioning.</p> <p>This macro is neither callable nor parsed.</p> </dd>
</dl> <h2>Introduction to manual and general text domains</h2> <h3>What's in a Name...</h3>
<p>The manual domain macro names are derived from the day to day informal language used to describe commands, subroutines and related files. Slightly different variations of this language are used to describe the three different aspects of writing a man page. First, there is the description of mdoc macro command usage. Second is the description of a UNIX command <i>with</i> mdoc macros, and third, the description of a command to a user in the verbal sense; that is, discussion of a command in the text of a man page.</p>
<p>In the first case, troff macros are themselves a type of command; the general syntax for a troff command is:</p>
<p><code>.Xx argument1 argument2 ...</code></p>
<p>‘<code>.Xx</code>’ is a macro command, and anything following it are arguments to be processed. In the second case, the description of a UNIX command using the manual domain macros is a bit more involved; a typical Synopsis command line might be displayed as:</p>
<p><code>filter</code> [<code>-flag</code>] ⟨<var>infile</var>⟩ ⟨<var>outfile</var>⟩</p>
<p>Here, <code>filter</code> is the command name and the bracketed string <code>-flag</code> is a <i>flag</i> argument designated as optional by the option brackets. In mdoc terms, ⟨<var>infile</var>⟩ and ⟨<var>outfile</var>⟩ are called <i>meta arguments</i>; in this example, the user has to replace the meta expressions given in angle brackets with real file names. Note that in this document meta arguments are used to describe mdoc commands; in most man pages, meta variables are not specifically written with angle brackets. The macros that formatted the above example:</p> <pre>.Nm filter
.Op Fl flag
.Ao Ar infile Ac Ao Ar outfile Ac</pre> <p>In the third case, discussion of commands and command syntax includes both examples above, but may add more detail. The arguments ⟨<var>infile</var>⟩ and ⟨<var>outfile</var>⟩ from the example above might be referred to as <i>operands</i> or <i>file arguments</i>. Some command-line argument lists are quite long:</p> <dl> 
<dt><code>make</code></dt> 
<dd>[<code>-eiknqrstv</code>] [<code>-D</code> <var>variable</var>] [<code>-d</code> <var>flags</var>] [<code>-f</code> <var>makefile</var>] [<code>-I</code> <var>directory</var>] [<code>-j</code> <var>max_jobs</var>] [<var>variable</var>=<var>value</var>] [<var>target</var> ...]</dd>
</dl> <p>Here one might talk about the command make and qualify the argument, <var>makefile</var>, as an argument to the flag, <code>-f</code>, or discuss the optional file operand <var>target</var>. In the verbal context, such detail can prevent confusion, however the mdoc package does not have a macro for an argument <i>to</i> a flag. Instead the ‘<code>Ar</code>’ argument macro is used for an operand or file argument like <var>target</var> as well as an argument to a flag like <var>variable</var>. The make command line was produced from:</p> <pre>.Nm make
.Op Fl eiknqrstv
.Op Fl D Ar variable
.Op Fl d Ar flags
.Op Fl f Ar makefile
.Op Fl I Ar directory
.Op Fl j Ar max_jobs
.Op Ar variable Ns = Ns Ar value
.Bk
.Op Ar target ...
.Ek</pre> <p>The ‘<code>.Bk</code>’ and ‘<code>.Ek</code>’ macros are explained in Keeps.</p> <h3>General Syntax</h3>
<p>The manual domain and general text domain macros share a similar syntax with a few minor deviations; most notably, ‘<code>.Ar</code>’, ‘<code>.Fl</code>’, ‘<code>.Nm</code>’, and ‘<code>.Pa</code>’ differ only when called without arguments; and ‘<code>.Fn</code>’ and ‘<code>.Xr</code>’ impose an order on their argument lists. All manual domain macros are capable of recognizing and properly handling punctuation, provided each punctuation character is separated by a leading space. If a command is given:</p>

<p><code>.Ar sptr, ptr),</code></p>
<p>The result is:</p>

<p><code><var>sptr, ptr),</var></code></p>
<p>The punctuation is not recognized and all is output in the font used by ‘<code>.Ar</code>’. If the punctuation is separated by a leading whitespace:</p>

<p><code>.Ar sptr , ptr ) ,</code></p>
<p>The result is:</p>

<p><code><var>sptr</var>, <var>ptr</var></code></p><p>),</p><p>The punctuation is now recognized and output in the default font distinguishing it from the argument strings. To remove the special meaning from a punctuation character, escape it with ‘<code>\&amp;</code>’.</p>
<p>The following punctuation characters are recognized by mdoc:</p>
<table> <tr> <td><code>.</code></td> <td><code>,</code></td> <td><code>:</code></td> <td><code>;</code></td> <td><code>(</code></td> </tr> <tr> <td><code>)</code></td> <td><code>[</code></td> <td><code>]</code></td> <td><code>?</code></td> <td><code>!</code></td> </tr>
</table>
<p>troff is limited as a macro language, and has difficulty when presented with a string containing certain mathematical, logical, or quotation character sequences:</p> <pre>{+,-,/,*,%,&lt;,&gt;,&lt;=,&gt;=,=,==,&amp;,`,',&quot;}</pre> <p>The problem is that troff may assume it is supposed to actually perform the operation or evaluation suggested by the characters. To prevent the accidental evaluation of these characters, escape them with ‘<code>\&amp;</code>’. Typical syntax is shown in the first manual domain macro displayed below, ‘<code>.Ad</code>’.</p> <h2>Manual domain</h2> <h3>Addresses</h3>
<p>The address macro identifies an address construct.</p>

<p><code>Usage: .Ad ⟨address⟩ ...</code></p>
 <dl> 
<dt><code>.Ad addr1</code></dt> 
<dd>addr1</dd> 
<dt><code>.Ad addr1 .</code></dt> 
<dd>addr1.</dd> 
<dt><code>.Ad addr1 , file2</code></dt> 
<dd>addr1, file2</dd> 
<dt><code>.Ad f1 , f2 , f3 :</code></dt> 
<dd>f1, f2, f3:</dd> 
<dt><code>.Ad addr ) ) ,</code></dt> 
<dd>addr)),</dd>
</dl> <p>The default width is 12n.</p> <h3>Author Name</h3>
<p>The ‘<code>.An</code>’ macro is used to specify the name of the author of the item being documented, or the name of the author of the actual manual page.</p>

<p><code>Usage: .An ⟨author name⟩ ...</code></p> <dl> 
<dt><code>.An &quot;Joe Author&quot;</code></dt> 
<dd>Joe Author</dd> 
<dt><code>.An &quot;Joe Author&quot; ,</code></dt> 
<dd>Joe Author,</dd> 
<dt><code>.An &quot;Joe Author&quot; Aq nobody@FreeBSD.org</code></dt> 
<dd>Joe Author ⟨nobody@FreeBSD.org⟩</dd> 
<dt><code>.An &quot;Joe Author&quot; ) ) ,</code></dt> 
<dd>Joe Author)),</dd>
</dl> <p>The default width is 12n.</p>
<p>In a section titled “Authors”, ‘<code>An</code>’ causes a break, allowing each new name to appear on its own line. If this is not desirable,</p> <pre>.An -nosplit</pre> <p>call will turn this off. To turn splitting back on, write</p> <pre>.An -split</pre> <h3>Arguments</h3>
<p>The <code>.Ar</code> argument macro may be used whenever an argument is referenced. If called without arguments, ‘<var>file ...</var>’ is output.</p>

<p><code>Usage: .Ar [⟨argument⟩] ...</code></p>
 <dl> 
<dt><code>.Ar</code></dt> 
<dd><var>file ...</var></dd> 
<dt><code>.Ar file1</code></dt> 
<dd><var>file1</var></dd> 
<dt><code>.Ar file1 .</code></dt> 
<dd><var>file1</var>.</dd> 
<dt><code>.Ar file1 file2</code></dt> 
<dd><var>file1 file2</var></dd> 
<dt><code>.Ar file ... dest-dir</code></dt> 
<dd><var>file ... dest-dir</var></dd> 
<dt><code>.Ar f1 f2 f3 :</code></dt> 
<dd><var>f1 f2 f3</var>:</dd> 
<dt><code>.Ar file ) ) ,</code></dt> 
<dd><var>file</var>)),</dd>
</dl> <p>The default width is 12n.</p> <h3>Configuration Declaration (Section Four Only)</h3>
<p>The ‘<code>.Cd</code>’ macro is used to demonstrate a config(8) declaration for a device interface in a section four manual.</p>

<p><code>Usage: .Cd ⟨argument⟩ ...</code></p> <dl> 
<dt><code>.Cd &quot;device le0 at scode?&quot;</code></dt> 
<dd><code>device le0 at scode?</code></dd>
</dl> <p>In a section titled “Synopsis”, ‘<code>Cd</code>’ causes a break before and after its arguments.</p>
<p>The default width is 12n.</p> <h3>Command Modifiers</h3>
<p>The command modifier is identical to the ‘<code>.Fl</code>’ (flag) command with the exception that the ‘<code>.Cm</code>’ macro does not assert a dash in front of every argument. Traditionally flags are marked by the preceding dash, however, some commands or subsets of commands do not use them. Command modifiers may also be specified in conjunction with interactive commands such as editor commands. See Flags.</p>
<p>The default width is 10n.</p> <h3>Defined Variables</h3>
<p>A variable (or constant) that is defined in an include file is specified by the macro ‘<code>.Dv</code>’.</p>

<p><code>Usage: .Dv ⟨defined-variable⟩ ...</code></p>
 <dl> 
<dt><code>.Dv MAXHOSTNAMELEN</code></dt> 
<dd><code>MAXHOSTNAMELEN</code></dd> 
<dt><code>.Dv TIOCGPGRP )</code></dt> 
<dd><code>TIOCGPGRP</code>)</dd>
</dl> <p>The default width is 12n.</p> <h3>Errnos</h3>
<p>The ‘<code>.Er</code>’ errno macro specifies the error return value for section 2, 3, and 9 library routines. The second example below shows ‘<code>.Er</code>’ used with the ‘<code>.Bq</code>’ general text domain macro, as it would be used in a section two manual page.</p>

<p><code>Usage: .Er ⟨errno type⟩ ...</code></p>
 <dl> 
<dt><code>.Er ENOENT</code></dt> 
<dd><code>ENOENT</code></dd> 
<dt><code>.Er ENOENT ) ;</code></dt> 
<dd><code>ENOENT</code>);</dd> 
<dt><code>.Bq Er ENOTDIR</code></dt> 
<dd>[<code>ENOTDIR</code>]</dd>
</dl> <p>The default width is 17n.</p> <h3>Environment Variables</h3>
<p>The ‘<code>.Ev</code>’ macro specifies an environment variable.</p>

<p><code>Usage: .Ev ⟨argument⟩ ...</code></p>
 <dl> 
<dt><code>.Ev DISPLAY</code></dt> 
<dd><code>DISPLAY</code></dd> 
<dt><code>.Ev PATH .</code></dt> 
<dd><code>PATH</code>.</dd> 
<dt><code>.Ev PRINTER ) ) ,</code></dt> 
<dd><code>PRINTER</code>)),</dd>
</dl> <p>The default width is 15n.</p> <h3>Flags</h3>
<p>The ‘<code>.Fl</code>’ macro handles command-line flags. It prepends a dash, ‘<code>-</code>’, to the flag. For interactive command flags that are not prepended with a dash, the ‘<code>.Cm</code>’ (command modifier) macro is identical, but without the dash.</p>

<p><code>Usage: .Fl ⟨argument⟩ ...</code></p>
 <dl> 
<dt><code>.Fl</code></dt> 
<dd><code>-</code></dd> 
<dt><code>.Fl cfv</code></dt> 
<dd><code>-cfv</code></dd> 
<dt><code>.Fl cfv .</code></dt> 
<dd><code>-cfv</code>.</dd> 
<dt><code>.Cm cfv .</code></dt> 
<dd><code>cfv</code>.</dd> 
<dt><code>.Fl s v t</code></dt> 
<dd><code>-s</code> <code>-v</code> <code>-t</code></dd> 
<dt><code>.Fl - ,</code></dt> 
<dd><code>--</code>,</dd> 
<dt><code>.Fl xyz ) ,</code></dt> 
<dd><code>-xyz</code>),</dd> 
<dt><code>.Fl |</code></dt> 
<dd><code>-</code> |</dd>
</dl> <p>The ‘<code>.Fl</code>’ macro without any arguments results in a dash representing stdin/stdout. Note that giving ‘<code>.Fl</code>’ a single dash will result in two dashes.</p>
<p>The default width is 12n.</p> <h3>Function Declarations</h3>
<p>The ‘<code>.Fd</code>’ macro is used in the Synopsis section with section two or three functions. It is neither callable nor parsed.</p>

<p><code>Usage: .Fd ⟨argument⟩ ...</code></p>
 <dl> 
<dt><code>.Fd &quot;#include &lt;sys/types.h&gt;&quot;</code></dt> 
<dd><code>#include &lt;sys/types.h&gt;</code></dd>
</dl> <p>In a section titled “Synopsis”, ‘<code>Fd</code>’ causes a break if a function has already been presented and a break has not occurred, leaving vertical space between one function declaration and the next.</p>
<p>In a section titled “Synopsis”, the ‘<code>In</code>’ macro represents the <code>#include</code> statement, and is the short form of the above example. It specifies the C header file as being included in a C program. It also causes a break.</p>
<p>While not in the “Synopsis” section, it represents the header file enclosed in angle brackets.</p>

<p><code>Usage: .In ⟨header file⟩</code></p>
 <dl> 
<dt><code>.In stdio.h</code></dt> 
<dd><code>&lt;stdio.h&gt;</code></dd> 
<dt><code>.In stdio.h</code></dt> 
<dd><code>&lt;stdio.h&gt;</code></dd>
</dl> <h3>Function Types</h3>
<p>This macro is intended for the “Synopsis” section. It may be used anywhere else in the man page without problems, but its main purpose is to present the function type (in BSD kernel normal form) for the “Synopsis” of sections two and three. (It causes a break, allowing the function name to appear on the next line.)</p>

<p><code>Usage: .Ft ⟨type⟩ ...</code></p>
 <dl> 
<dt><code>.Ft struct stat</code></dt> 
<dd><var>struct stat</var></dd>
</dl> <h3>Functions (Library Routines)</h3>
<p>The ‘<code>.Fn</code>’ macro is modeled on ANSI C conventions.</p>

<p><code>Usage: .Fn ⟨function⟩ [⟨parameter⟩] ...</code></p>
 <dl> 
<dt><code>.Fn getchar</code></dt> 
<dd><code>getchar</code>()</dd> 
<dt><code>.Fn strlen ) ,</code></dt> 
<dd><code>strlen</code>()),</dd> 
<dt><code>.Fn align &quot;char *ptr&quot; ,</code></dt> 
<dd><code>align</code>(<var>char *ptr</var>),</dd>
</dl> <p>Note that any call to another macro signals the end of the ‘<code>.Fn</code>’ call (it will insert a closing parenthesis at that point).</p>
<p>For functions with many parameters (which is rare), the macros ‘<code>.Fo</code>’ (function open) and ‘<code>.Fc</code>’ (function close) may be used with ‘<code>.Fa</code>’ (function argument).</p>
<p>Example:</p> <pre>.Ft int
.Fo res_mkquery
.Fa &quot;int op&quot;
.Fa &quot;char *dname&quot;
.Fa &quot;int class&quot;
.Fa &quot;int type&quot;
.Fa &quot;char *data&quot;
.Fa &quot;int datalen&quot;
.Fa &quot;struct rrec *newrr&quot;
.Fa &quot;char *buf&quot;
.Fa &quot;int buflen&quot;
.Fc</pre> <p>Produces:</p>
<p><var>int</var> <code>res_mkquery</code>(<var>int op</var>, <var>char *dname</var>, <var>int class</var>, <var>int type</var>, <var>char *data</var>, <var>int datalen</var>, <var>struct rrec *newrr</var>, <var>char *buf</var>, <var>int buflen</var>);</p>
<p>Typically, in a “Synopsis” section, the function declaration will begin the line. If more than one function is presented in the “Synopsis” section and a function type has not been given, a break will occur, leaving vertical space between the current and prior function names.</p>
<p>The default width values of ‘<code>.Fn</code>’ and ‘<code>.Fo</code>’ are 12n and 16n, respectively.</p> <h3>Function Arguments</h3>
<p>The ‘<code>.Fa</code>’ macro is used to refer to function arguments (parameters) outside of the Synopsis section of the manual or inside the Synopsis section if the enclosure macros ‘<code>.Fo</code>’ and ‘<code>.Fc</code>’ instead of ‘<code>.Fn</code>’ are used. ‘<code>.Fa</code>’ may also be used to refer to structure members.</p>

<p><code>Usage: .Fa ⟨function argument⟩ ...</code></p>
 <dl> 
<dt><code>.Fa d_namlen ) ) ,</code></dt> 
<dd><var>d_namlen</var>)),</dd> 
<dt><code>.Fa iov_len</code></dt> 
<dd><var>iov_len</var></dd>
</dl> <p>The default width is 12n.</p> <h3>Return Values</h3>
<p>The ‘<code>.Rv</code>’ macro generates text for use in the Return values section.</p>

<p><code>Usage: .Rv [-std] [⟨function⟩ ...]</code></p>
<p>For example, ‘<code>.Rv -std atexit</code>’ produces:</p>
<p>The <code>atexit</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p>
<p>The <code>-std</code> option is valid only for manual page sections 2 and 3. Currently, this macro does nothing if used without the <code>-std</code> flag.</p> <h3>Exit Status</h3>
<p>The ‘<code>.Ex</code>’ macro generates text for use in the Diagnostics section.</p>

<p><code>Usage: .Ex [-std] [⟨utility⟩ ...]</code></p>
<p>For example, ‘<code>.Ex -std cat</code>’ produces:</p>
<p>The <code>cat</code> utility exits 0 on success, and &gt;0 if an error occurs.</p>
<p>The <code>-std</code> option is valid only for manual page sections 1, 6 and 8. Currently, this macro does nothing if used without the <code>-std</code> flag.</p> <h3>Interactive Commands</h3>
<p>The ‘<code>.Ic</code>’ macro designates an interactive or internal command.</p>

<p><code>Usage: .Ic ⟨argument⟩ ...</code></p>
 <dl> 
<dt><code>.Ic :wq</code></dt> 
<dd><code>:wq</code></dd> 
<dt><code>.Ic &quot;do while {...}&quot;</code></dt> 
<dd><code>do while {...}</code></dd> 
<dt><code>.Ic setenv , unsetenv</code></dt> 
<dd><code>setenv</code>, <code>unsetenv</code></dd>
</dl> <p>The default width is 12n.</p> <h3>Library Names</h3>
<p>The ‘<code>.Lb</code>’ macro is used to specify the library where a particular function is compiled in.</p>

<p><code>Usage: .Lb ⟨argument⟩ ...</code></p>
<p>Available arguments to ‘<code>.Lb</code>’ and their results are:</p>
 <dl> 
<dt><code>libarchive</code></dt> 
<dd>Streaming Archive Library (libarchive, -larchive)</dd> 
<dt><code>libarm</code></dt> 
<dd>ARM Architecture Library (libarm, -larm)</dd> 
<dt><code>libarm32</code></dt> 
<dd>ARM32 Architecture Library (libarm32, -larm32)</dd> 
<dt><code>libbluetooth</code></dt> 
<dd>Bluetooth Library (libbluetooth, -lbluetooth)</dd> 
<dt><code>libbsm</code></dt> 
<dd>Basic Security Module Library (libbsm, -lbsm)</dd> 
<dt><code>libc</code></dt> 
<dd>Standard C Library (libc, -lc)</dd> 
<dt><code>libc_r</code></dt> 
<dd>Reentrant C Library (libc_r, -lc_r)</dd> 
<dt><code>libcalendar</code></dt> 
<dd>Calendar Arithmetic Library (libcalendar, -lcalendar)</dd> 
<dt><code>libcam</code></dt> 
<dd>Common Access Method User Library (libcam, -lcam)</dd> 
<dt><code>libcdk</code></dt> 
<dd>Curses Development Kit Library (libcdk, -lcdk)</dd> 
<dt><code>libcipher</code></dt> 
<dd>FreeSec Crypt Library (libcipher, -lcipher)</dd> 
<dt><code>libcompat</code></dt> 
<dd>Compatibility Library (libcompat, -lcompat)</dd> 
<dt><code>libcrypt</code></dt> 
<dd>Crypt Library (libcrypt, -lcrypt)</dd> 
<dt><code>libcurses</code></dt> 
<dd>Curses Library (libcurses, -lcurses)</dd> 
<dt><code>libdevinfo</code></dt> 
<dd>Device and Resource Information Utility Library (libdevinfo, -ldevinfo)</dd> 
<dt><code>libdevstat</code></dt> 
<dd>Device Statistics Library (libdevstat, -ldevstat)</dd> 
<dt><code>libdisk</code></dt> 
<dd>Interface to Slice and Partition Labels Library (libdisk, -ldisk)</dd> 
<dt><code>libdwarf</code></dt> 
<dd>DWARF Access Library (libdwarf, -ldwarf)</dd> 
<dt><code>libedit</code></dt> 
<dd>Command Line Editor Library (libedit, -ledit)</dd> 
<dt><code>libelf</code></dt> 
<dd>ELF Access Library (libelf, -lelf)</dd> 
<dt><code>libevent</code></dt> 
<dd>Event Notification Library (libevent, -levent)</dd> 
<dt><code>libfetch</code></dt> 
<dd>File Transfer Library (libfetch, -lfetch)</dd> 
<dt><code>libform</code></dt> 
<dd>Curses Form Library (libform, -lform)</dd> 
<dt><code>libgeom</code></dt> 
<dd>Userland API Library for Kernel GEOM subsystem (libgeom, -lgeom)</dd> 
<dt><code>libgpib</code></dt> 
<dd>library “libgpib”</dd> 
<dt><code>libi386</code></dt> 
<dd>i386 Architecture Library (libi386, -li386)</dd> 
<dt><code>libintl</code></dt> 
<dd>Internationalized Message Handling Library (libintl, -lintl)</dd> 
<dt><code>libipsec</code></dt> 
<dd>IPsec Policy Control Library (libipsec, -lipsec)</dd> 
<dt><code>libipx</code></dt> 
<dd>library “libipx”</dd> 
<dt><code>libiscsi</code></dt> 
<dd>iSCSI protocol library (libiscsi, -liscsi)</dd> 
<dt><code>libjail</code></dt> 
<dd>Jail Library (libjail, -ljail)</dd> 
<dt><code>libkiconv</code></dt> 
<dd>Kernel-side iconv Library (libkiconv, -lkiconv)</dd> 
<dt><code>libkse</code></dt> 
<dd>N:M Threading Library (libkse, -lkse)</dd> 
<dt><code>libkvm</code></dt> 
<dd>Kernel Data Access Library (libkvm, -lkvm)</dd> 
<dt><code>libm</code></dt> 
<dd>Math Library (libm, -lm)</dd> 
<dt><code>libm68k</code></dt> 
<dd>m68k Architecture Library (libm68k, -lm68k)</dd> 
<dt><code>libmagic</code></dt> 
<dd>Magic Number Recognition Library (libmagic, -lmagic)</dd> 
<dt><code>libmd</code></dt> 
<dd>Message Digest (MD4, MD5, etc.) Support Library (libmd, -lmd)</dd> 
<dt><code>libmemstat</code></dt> 
<dd>Kernel Memory Allocator Statistics Library (libmemstat, -lmemstat)</dd> 
<dt><code>libmenu</code></dt> 
<dd>Curses Menu Library (libmenu, -lmenu)</dd> 
<dt><code>libnetgraph</code></dt> 
<dd>Netgraph User Library (libnetgraph, -lnetgraph)</dd> 
<dt><code>libnetpgp</code></dt> 
<dd>Netpgp Signing, Verification, Encryption and Decryption (libnetpgp, -lnetpgp)</dd> 
<dt><code>libossaudio</code></dt> 
<dd>OSS Audio Emulation Library (libossaudio, -lossaudio)</dd> 
<dt><code>libpam</code></dt> 
<dd>Pluggable Authentication Module Library (libpam, -lpam)</dd> 
<dt><code>libpcap</code></dt> 
<dd>Packet capture Library (libpcap, -lpcap)</dd> 
<dt><code>libpci</code></dt> 
<dd>PCI Bus Access Library (libpci, -lpci)</dd> 
<dt><code>libpmc</code></dt> 
<dd>Performance Counters Library (libpmc, -lpmc)</dd> 
<dt><code>libposix</code></dt> 
<dd>POSIX Compatibility Library (libposix, -lposix)</dd> 
<dt><code>libprop</code></dt> 
<dd>Property Container Object Library (libprop, -lprop)</dd> 
<dt><code>libpthread</code></dt> 
<dd>POSIX Threads Library (libpthread, -lpthread)</dd> 
<dt><code>libpuffs</code></dt> 
<dd>puffs Convenience Library (libpuffs, -lpuffs)</dd> 
<dt><code>librefuse</code></dt> 
<dd>File System in Userspace Convenience Library (librefuse, -lrefuse)</dd> 
<dt><code>libresolv</code></dt> 
<dd>DNS Resolver Library (libresolv, -lresolv)</dd> 
<dt><code>librpcsec_gss</code></dt> 
<dd>RPC GSS-API Authentication Library (librpcsec_gss, -lrpcsec_gss)</dd> 
<dt><code>librpcsvc</code></dt> 
<dd>RPC Service Library (librpcsvc, -lrpcsvc)</dd> 
<dt><code>librt</code></dt> 
<dd>POSIX Real-time Library (librt, -lrt)</dd> 
<dt><code>libsdp</code></dt> 
<dd>Bluetooth Service Discovery Protocol User Library (libsdp, -lsdp)</dd> 
<dt><code>libssp</code></dt> 
<dd>Buffer Overflow Protection Library (libssp, -lssp)</dd> 
<dt><code>libSystem</code></dt> 
<dd>System Library (libSystem, -lSystem)</dd> 
<dt><code>libtermcap</code></dt> 
<dd>Termcap Access Library (libtermcap, -ltermcap)</dd> 
<dt><code>libterminfo</code></dt> 
<dd>Terminal Information Library (libterminfo, -lterminfo)</dd> 
<dt><code>libthr</code></dt> 
<dd>1:1 Threading Library (libthr, -lthr)</dd> 
<dt><code>libufs</code></dt> 
<dd>UFS File System Access Library (libufs, -lufs)</dd> 
<dt><code>libugidfw</code></dt> 
<dd>File System Firewall Interface Library (libugidfw, -lugidfw)</dd> 
<dt><code>libulog</code></dt> 
<dd>User Login Record Library (libulog, -lulog)</dd> 
<dt><code>libusbhid</code></dt> 
<dd>USB Human Interface Devices Library (libusbhid, -lusbhid)</dd> 
<dt><code>libutil</code></dt> 
<dd>System Utilities Library (libutil, -lutil)</dd> 
<dt><code>libvgl</code></dt> 
<dd>Video Graphics Library (libvgl, -lvgl)</dd> 
<dt><code>libx86_64</code></dt> 
<dd>x86_64 Architecture Library (libx86_64, -lx86_64)</dd> 
<dt><code>libz</code></dt> 
<dd>Compression Library (libz, -lz)</dd>
</dl> <p>Site-specific additions might be found in the file mdoc.local; see section Files below.</p>
<p>In a section titled “Library”, ‘<code>Lb</code>’ causes a break before and after its arguments.</p> <h3>Literals</h3>
<p>The ‘<code>Li</code>’ literal macro may be used for special characters, symbolic constants, and other syntactical items that should be typed exactly as displayed.</p>

<p><code>Usage: .Li ⟨argument⟩ ...</code></p>
 <dl> 
<dt><code>.Li \en</code></dt> 
<dd><code>\n</code></dd> 
<dt><code>.Li M1 M2 M3 ;</code></dt> 
<dd><code>M1 M2 M3</code>;</dd> 
<dt><code>.Li cntrl-D ) ,</code></dt> 
<dd><code>cntrl-D</code>),</dd> 
<dt><code>.Li 1024 ...</code></dt> 
<dd><code>1024 ...</code></dd>
</dl> <p>The default width is 16n.</p> <h3>Names</h3>
<p>The ‘<code>Nm</code>’ macro identifies the document's central topic. Upon its first call, it has the peculiarity of remembering its argument. When subsequently called without arguments, ‘<code>Nm</code>’ regurgitates this initial name for the sole purpose of making less work for the document's author. Use of ‘<code>Nm</code>’ is also appropriate when presenting a command synopsis for the topic of a man page in section 1, 6, or 8. Its behavior changes when presented with arguments of various forms.</p>
 <dl> 
<dt><code>.Nm groff_mdoc</code></dt> 
<dd><code>groff_mdoc</code></dd> 
<dt><code>.Nm</code></dt> 
<dd><code>groff_mdoc</code></dd> 
<dt><code>.Nm \-mdoc</code></dt> 
<dd><code>-mdoc</code></dd> 
<dt><code>.Nm foo ) ) ,</code></dt> 
<dd><code>foo</code>)),</dd> 
<dt><code>.Nm :</code></dt> 
<dd><code>groff_mdoc</code>:</dd>
</dl> <p>By default, the topic is set in boldface to reflect its prime importance in the discussion. Cross references to other man page topics should use ‘<code>Xr</code>’; including a second argument for the section number enables them to be hyperlinked. By default, cross-referenced topics are set in italics to avoid cluttering the page with boldface.</p>
<p>The default width is 10n.</p> <h3>Options</h3>
<p>The ‘<code>.Op</code>’ macro places option brackets around any remaining arguments on the command line, and places any trailing punctuation outside the brackets. The macros ‘<code>.Oo</code>’ and ‘<code>.Oc</code>’ (which produce an opening and a closing option bracket, respectively) may be used across one or more lines or to specify the exact position of the closing parenthesis.</p>

<p><code>Usage: .Op [⟨option⟩] ...</code></p>
 <dl> 
<dt><code>.Op</code></dt> 
<dd>[]</dd> 
<dt><code>.Op Fl k</code></dt> 
<dd>[<code>-k</code>]</dd> 
<dt><code>.Op Fl k ) .</code></dt> 
<dd>[<code>-k</code>]).</dd> 
<dt><code>.Op Fl k Ar kookfile</code></dt> 
<dd>[<code>-k</code> <var>kookfile</var>]</dd> 
<dt><code>.Op Fl k Ar kookfile ,</code></dt> 
<dd>[<code>-k</code> <var>kookfile</var>],</dd> 
<dt><code>.Op Ar objfil Op Ar corfil</code></dt> 
<dd>[<var>objfil</var> [<var>corfil</var>]]</dd> 
<dt><code>.Op Fl c Ar objfil Op Ar corfil ,</code></dt> 
<dd>[<code>-c</code> <var>objfil</var> [<var>corfil</var>]],</dd> 
<dt><code>.Op word1 word2</code></dt> 
<dd>[word1 word2]</dd> 
<dt><code>.Li .Op Oo Ao option Ac Oc ...</code></dt> 
<dd><code>.Op</code> [⟨option⟩] ...</dd>
</dl> <p>Here a typical example of the ‘<code>.Oo</code>’ and ‘<code>.Oc</code>’ macros:</p> <pre>.Oo
.Op Fl k Ar kilobytes
.Op Fl i Ar interval
.Op Fl c Ar count
.Oc</pre> <p>Produces:</p>
<p>[[<code>-k</code> <var>kilobytes</var>] [<code>-i</code> <var>interval</var>] [<code>-c</code> <var>count</var>]]</p>
<p>The default width values of ‘<code>.Op</code>’ and ‘<code>.Oo</code>’ are 14n and 10n, respectively.</p> <h3>Pathnames</h3>
<p>The ‘<code>.Pa</code>’ macro formats file specifications. If called without arguments, ‘~’ (recognized by many shells) is output, representing the user's home directory.</p>

<p><code>Usage: .Pa [⟨pathname⟩] ...</code></p>
 <dl> 
<dt><code>.Pa</code></dt> 
<dd>~</dd> 
<dt><code>.Pa /usr/share</code></dt> 
<dd>/usr/share</dd> 
<dt><code>.Pa /tmp/fooXXXXX ) .</code></dt> 
<dd>/tmp/fooXXXXX).</dd>
</dl> <p>The default width is 32n.</p> <h3>Standards</h3>
<p>The ‘<code>.St</code>’ macro replaces standard abbreviations with their formal names.</p>

<p><code>Usage: .St ⟨abbreviation⟩ ...</code></p>
<p>Available pairs for “Abbreviation/Formal Name” are:</p>
<p>ANSI/ISO C</p>
 <dl> 
<dt><code>-ansiC</code></dt> 
<dd>ANSI X3.159-1989 (“ANSI C89”)</dd> 
<dt><code>-ansiC-89</code></dt> 
<dd>ANSI X3.159-1989 (“ANSI C89”)</dd> 
<dt><code>-isoC</code></dt> 
<dd>ISO/IEC 9899:1990 (“ISO C90”)</dd> 
<dt><code>-isoC-90</code></dt> 
<dd>ISO/IEC 9899:1990 (“ISO C90”)</dd> 
<dt><code>-isoC-99</code></dt> 
<dd>ISO/IEC 9899:1999 (“ISO C99”)</dd> 
<dt><code>-isoC-2011</code></dt> 
<dd>ISO/IEC 9899:2011 (“ISO C11”)</dd> 
<dt><code>-isoC-2023</code></dt> <dd style="width: auto;"> </dd>
</dl> <p>POSIX Part 1: System API</p>
 <dl> 
<dt><code>-iso9945-1-90</code></dt> 
<dd>ISO/IEC 9945-1:1990 (“POSIX.1”)</dd> 
<dt><code>-iso9945-1-96</code></dt> 
<dd>ISO/IEC 9945-1:1996 (“POSIX.1”)</dd> 
<dt><code>-p1003.1</code></dt> 
<dd>IEEE Std 1003.1 (“POSIX.1”)</dd> 
<dt><code>-p1003.1-88</code></dt> 
<dd>IEEE Std 1003.1-1988 (“POSIX.1”)</dd> 
<dt><code>-p1003.1-90</code></dt> 
<dd>IEEE Std 1003.1-1990 (“POSIX.1”)</dd> 
<dt><code>-p1003.1-96</code></dt> 
<dd>ISO/IEC 9945-1:1996 (“POSIX.1”)</dd> 
<dt><code>-p1003.1b-93</code></dt> 
<dd>IEEE Std 1003.1b-1993 (“POSIX.1b”)</dd> 
<dt><code>-p1003.1c-95</code></dt> 
<dd>IEEE Std 1003.1c-1995 (“POSIX.1c”)</dd> 
<dt><code>-p1003.1g-2000</code></dt> 
<dd>IEEE Std 1003.1g-2000 (“POSIX.1g”)</dd> 
<dt><code>-p1003.1i-95</code></dt> 
<dd>IEEE Std 1003.1i-1995 (“POSIX.1i”)</dd> 
<dt><code>-p1003.1-2001</code></dt> 
<dd>IEEE Std 1003.1-2001 (“POSIX.1”)</dd> 
<dt><code>-p1003.1-2004</code></dt> 
<dd>IEEE Std 1003.1-2004 (“POSIX.1”)</dd> 
<dt><code>-p1003.1-2008</code></dt> 
<dd>IEEE Std 1003.1-2008 (“POSIX.1”)</dd> 
<dt><code>-p1003.1-2024</code></dt> <dd style="width: auto;"> </dd>
</dl> <p>POSIX Part 2: Shell and Utilities</p>
 <dl> 
<dt><code>-iso9945-2-93</code></dt> 
<dd>ISO/IEC 9945-2:1993 (“POSIX.2”)</dd> 
<dt><code>-p1003.2</code></dt> 
<dd>IEEE Std 1003.2 (“POSIX.2”)</dd> 
<dt><code>-p1003.2-92</code></dt> 
<dd>IEEE Std 1003.2-1992 (“POSIX.2”)</dd> 
<dt><code>-p1003.2a-92</code></dt> 
<dd>IEEE Std 1003.2a-1992 (“POSIX.2”)</dd>
</dl> <p>X/Open</p>
 <dl> 
<dt><code>-susv1</code></dt> 
<dd>Version 1 of the Single UNIX Specification (“SUSv1”)</dd> 
<dt><code>-susv2</code></dt> 
<dd>Version 2 of the Single UNIX Specification (“SUSv2”)</dd> 
<dt><code>-susv3</code></dt> 
<dd>Version 3 of the Single UNIX Specification (“SUSv3”)</dd> 
<dt><code>-susv4</code></dt> 
<dd>Version 4 of the Single UNIX Specification (“SUSv4”)</dd> 
<dt><code>-svid4</code></dt> 
<dd>System V Interface Definition, Fourth Edition (“SVID4”)</dd> 
<dt><code>-xbd5</code></dt> 
<dd>X/Open Base Definitions Issue 5 (“XBD5”)</dd> 
<dt><code>-xcu5</code></dt> 
<dd>X/Open Commands and Utilities Issue 5 (“XCU5”)</dd> 
<dt><code>-xcurses4.2</code></dt> 
<dd>X/Open Curses Issue 4, Version 2 (“XCURSES4.2”)</dd> 
<dt><code>-xns5</code></dt> 
<dd>X/Open Networking Services Issue 5 (“XNS5”)</dd> 
<dt><code>-xns5.2</code></dt> 
<dd>X/Open Networking Services Issue 5.2 (“XNS5.2”)</dd> 
<dt><code>-xpg3</code></dt> 
<dd>X/Open Portability Guide Issue 3 (“XPG3”)</dd> 
<dt><code>-xpg4</code></dt> 
<dd>X/Open Portability Guide Issue 4 (“XPG4”)</dd> 
<dt><code>-xpg4.2</code></dt> 
<dd>X/Open Portability Guide Issue 4, Version 2 (“XPG4.2”)</dd> 
<dt><code>-xsh5</code></dt> 
<dd>X/Open System Interfaces and Headers Issue 5 (“XSH5”)</dd>
</dl> <p>Miscellaneous</p>
 <dl> 
<dt><code>-ieee754</code></dt> 
<dd>IEEE Std 754-1985</dd> 
<dt><code>-iso8601</code></dt> 
<dd>ISO 8601</dd> 
<dt><code>-iso8802-3</code></dt> 
<dd>ISO 8802-3: 1989</dd>
</dl> <h3>Variable Types</h3>
<p>The ‘<code>.Vt</code>’ macro may be used whenever a type is referenced. In a section titled “Synopsis”, ‘<code>Vt</code>’ causes a break (useful for old-style C variable declarations).</p>

<p><code>Usage: .Vt ⟨type⟩ ...</code></p>
 <dl> 
<dt><code>.Vt extern char *optarg ;</code></dt> 
<dd><var>extern char *optarg</var>;</dd> 
<dt><code>.Vt FILE *</code></dt> 
<dd><var>FILE *</var></dd>
</dl> <h3>Variables</h3>
<p>Generic variable reference.</p>

<p><code>Usage: .Va ⟨variable⟩ ...</code></p>
 <dl> 
<dt><code>.Va count</code></dt> 
<dd><var>count</var></dd> 
<dt><code>.Va settimer ,</code></dt> 
<dd><var>settimer</var>,</dd> 
<dt><code>.Va &quot;int *prt&quot; ) :</code></dt> 
<dd><var>int *prt</var>):</dd> 
<dt><code>.Va &quot;char s&quot; ] ) ) ,</code></dt> 
<dd><var>char s</var>])),</dd>
</dl> <p>The default width is 12n.</p> <h3>Manual Page Cross References</h3>
<p>The ‘<code>.Xr</code>’ macro expects the first argument to be a manual page name. The optional second argument, if a string (defining the manual section), is put into parentheses.</p>

<p><code>Usage: .Xr ⟨man page name⟩ [⟨section⟩] ...</code></p>
 <dl> 
<dt><code>.Xr mdoc</code></dt> 
<dd>mdoc</dd> 
<dt><code>.Xr mdoc ,</code></dt> 
<dd>mdoc,</dd> 
<dt><code>.Xr mdoc 7</code></dt> 
<dd><a href="/docs/linux/man/7-mdoc/">mdoc</a>(7)</dd> 
<dt><code>.Xr xinit 1x ;</code></dt> 
<dd><a href="/docs/linux/man/1-xinit/">xinit</a>(1x);</dd>
</dl> <p>The default width is 10n.</p> <h2>General text domain</h2> <h3>AT&amp;T Macro</h3>
<p><code>Usage: .At [⟨version⟩] ...</code></p>
 <dl> 
<dt><code>.At</code></dt> 
<dd>AT&amp;T UNIX</dd> 
<dt><code>.At v6 .</code></dt> 
<dd>Version 6 AT&amp;T UNIX.</dd>
</dl> <p>The following values for ⟨version⟩ are possible:</p>

<p><code>32v, v1, v2, v3, v4, v5, v6, v7, III, V, V.1, V.2, V.3, V.4</code></p> <h3>BSD Macro</h3>
<p><code>Usage: .Bx {-alpha | -beta | -devel} ...</code></p>
<p><code> .Bx [⟨version⟩ [⟨release⟩]] ...</code></p>
 <dl> 
<dt><code>.Bx</code></dt> 
<dd>BSD</dd> 
<dt><code>.Bx 4.3 .</code></dt> 
<dd>4.3BSD.</dd> 
<dt><code>.Bx -devel</code></dt> 
<dd>-develBSD</dd>
</dl> <p>⟨version⟩ will be prepended to the string ‘BSD’. The following values for ⟨release⟩ are possible:</p>

<p><code>Reno, reno, Tahoe, tahoe, Lite, lite, Lite2, lite2</code></p> <h3>NetBSD Macro</h3>
<p><code>Usage: .Nx [⟨version⟩] ...</code></p>
 <dl> 
<dt><code>.Nx</code></dt> 
<dd>NetBSD</dd> 
<dt><code>.Nx 1.4 .</code></dt> 
<dd>NetBSD 1.4.</dd>
</dl> <p>For possible values of ⟨version⟩ see the description of the ‘<code>.Os</code>’ command above in section Title macros.</p> <h3>FreeBSD Macro</h3>
<p><code>Usage: .Fx [⟨version⟩] ...</code></p>
 <dl> 
<dt><code>.Fx</code></dt> 
<dd>FreeBSD</dd> 
<dt><code>.Fx 2.2 .</code></dt> 
<dd>FreeBSD 2.2.</dd>
</dl> <p>For possible values of ⟨version⟩ see the description of the ‘<code>.Os</code>’ command above in section Title macros.</p> <h3>DragonFly Macro</h3>
<p><code>Usage: .Dx [⟨version⟩] ...</code></p>
 <dl> 
<dt><code>.Dx</code></dt> 
<dd>DragonFly</dd> 
<dt><code>.Dx 1.4 .</code></dt> 
<dd>DragonFly 1.4.</dd>
</dl> <p>For possible values of ⟨version⟩ see the description of the ‘<code>.Os</code>’ command above in section Title macros.</p> <h3>OpenBSD Macro</h3>
<p><code>Usage: .Ox [⟨version⟩] ...</code></p>
 <dl> 
<dt><code>.Ox 1.0</code></dt> 
<dd>OpenBSD 1.0</dd>
</dl> <h3>BSD/OS Macro</h3>
<p><code>Usage: .Bsx [⟨version⟩] ...</code></p>
 <dl> 
<dt><code>.Bsx 1.0</code></dt> 
<dd>BSD/OS 1.0</dd>
</dl> <h3>Unix Macro</h3>
<p><code>Usage: .Ux ...</code></p>
 <dl> 
<dt><code>.Ux</code></dt> 
<dd>UNIX</dd>
</dl> <h3>Emphasis Macro</h3>
<p>Text may be stressed or emphasized with the ‘<code>.Em</code>’ macro. The usual font for emphasis is italic.</p>

<p><code>Usage: .Em ⟨argument⟩ ...</code></p>
 <dl> 
<dt><code>.Em does not</code></dt> 
<dd><i>does not</i></dd> 
<dt><code>.Em exceed 1024 .</code></dt> 
<dd><i>exceed 1024</i>.</dd> 
<dt><code>.Em vide infra ) ) ,</code></dt> 
<dd><i>vide infra</i>)),</dd>
</dl> <p>The default width is 10n.</p> <h3>Font Mode</h3>
<p>The ‘<code>.Bf</code>’ font mode must be ended with the ‘<code>.Ef</code>’ macro (the latter takes no arguments). Font modes may be nested within other font modes.</p>
<p>‘<code>.Bf</code>’ has the following syntax:</p>

<p><code>.Bf ⟨font mode⟩</code></p>
<p>⟨font mode⟩ must be one of the following three types:</p>
 <dl> 
<dt><b>Em</b> | <code>-emphasis</code></dt> 
<dd>Same as if the ‘<code>.Em</code>’ macro was used for the entire block of text.</dd> 
<dt><b>Li</b> | <code>-literal</code></dt> 
<dd>Same as if the ‘<code>.Li</code>’ macro was used for the entire block of text.</dd> 
<dt><b>Sy</b> | <code>-symbolic</code></dt> 
<dd>Same as if the ‘<code>.Sy</code>’ macro was used for the entire block of text.</dd>
</dl> <p>Both macros are neither callable nor parsed.</p> <h3>Enclosure and Quoting Macros</h3>
<p>The concept of enclosure is similar to quoting. The object being to enclose one or more strings between a pair of characters like quotes or parentheses. The terms quoting and enclosure are used interchangeably throughout this document. Most of the one-line enclosure macros end in small letter ‘<code>q</code>’ to give a hint of quoting, but there are a few irregularities. For each enclosure macro, there is a pair of opening and closing macros that end with the lowercase letters ‘<code>o</code>’ and ‘<code>c</code>’ respectively.</p>

<table> <tr> <td><b>Quote</b></td> <td><b>Open</b></td> <td><b>Close</b></td> <td><b>Function</b></td> <td><b>Result</b></td> </tr> <tr> <td>.Aq</td> <td>.Ao</td> <td>.Ac</td> <td>Angle Bracket Enclosure</td> <td>&lt;string&gt;</td> </tr> <tr> <td>.Bq</td> <td>.Bo</td> <td>.Bc</td> <td>Bracket Enclosure</td> <td>[string]</td> </tr> <tr> <td>.Brq</td> <td>.Bro</td> <td>.Brc</td> <td>Brace Enclosure</td> <td>{string}</td> </tr> <tr> <td>.Dq</td> <td>.Do</td> <td>.Dc</td> <td>Double Quote</td> <td>“string”</td> </tr> <tr> <td>.Eq</td> <td>.Eo</td> <td>.Ec</td> <td>Enclose String (in XY)</td> <td>XstringY</td> </tr> <tr> <td>.Pq</td> <td>.Po</td> <td>.Pc</td> <td>Parenthesis Enclosure</td> <td>(string)</td> </tr> <tr> <td>.Ql</td> <td></td> <td></td> <td>Quoted or Literal</td> <td>“string” or string</td> </tr> <tr> <td>.Qq</td> <td>.Qo</td> <td>.Qc</td> <td>Straight Double Quote</td> <td>&quot;string&quot;</td> </tr> <tr> <td>.Sq</td> <td>.So</td> <td>.Sc</td> <td>Single Quote</td> <td>‘string’</td> </tr>
</table>
<p>All macros ending with ‘q’ and ‘o’ have a default width value of 12n.</p>
<dl> 
<dt><code>.Eo</code>, <code>.Ec</code></dt> 
<dd>These macros expect the first argument to be the opening and closing strings, respectively.</dd> 
<dt><code>.Es</code>, <code>.En</code></dt> 
<dd>To work around the nine-argument limit in the original troff program, mdoc supports two other macros that are now obsolete. ‘<code>.Es</code>’ uses its first and second parameters as opening and closing marks which are then used to enclose the arguments of ‘<code>.En</code>’. The default width value is 12n for both macros.</dd> 
<dt><code>.Eq</code></dt> 
<dd>The first and second arguments of this macro are the opening and closing strings respectively, followed by the arguments to be enclosed.</dd> 
<dt><code>.Ql</code></dt> 
<dd>The quoted-or-literal macro behaves differently in troff and nroff modes. When formatting with <a href="/docs/linux/man/1-nroff/">nroff</a>(1), mdoc quotes the arguments. With troff, mdoc sets them in a constant-width font. <p>The default width is 16n.</p> </dd> 
<dt><code>.Pf</code></dt> 
<dd>The prefix macro suppresses the whitespace between its first and second argument: <dl> 
<dt><code>.Pf ( Fa name2</code></dt> 
<dd>(<var>name2</var></dd> </dl> <p>The default width is 12n.</p> <p>The ‘<code>.Ns</code>’ macro (see below) performs the analogous suffix function.</p> </dd> 
<dt><code>.Ap</code></dt> 
<dd>The ‘<code>.Ap</code>’ macro inserts an apostrophe and exits any special text modes, continuing in ‘<code>.No</code>’ mode.</dd>
</dl>
<p>Examples of quoting:</p>
 <dl> 
<dt><code>.Aq</code></dt> 
<dd>⟨⟩</dd> 
<dt><code>.Aq Pa ctype.h ) ,</code></dt> 
<dd>⟨ctype.h⟩),</dd> 
<dt><code>.Bq</code></dt> 
<dd>[]</dd> 
<dt><code>.Bq Em Greek , French .</code></dt> 
<dd>[<i>Greek</i>, <i>French</i>].</dd> 
<dt><code>.Dq</code></dt> 
<dd>“”</dd> 
<dt><code>.Dq string abc .</code></dt> 
<dd>“string abc”.</dd> 
<dt><code>.Dq '\[ha][A-Z]'</code></dt> 
<dd>“'^[A-Z]'”</dd> 
<dt><code>.Ql man mdoc</code></dt> 
<dd>‘<code>man mdoc</code>’</dd> 
<dt><code>.Qq</code></dt> 
<dd>&quot;&quot;</dd> 
<dt><code>.Qq string ) ,</code></dt> 
<dd>&quot;string&quot;),</dd> 
<dt><code>.Qq string Ns ),</code></dt> 
<dd>&quot;string),&quot;</dd> 
<dt><code>.Sq</code></dt> 
<dd>‘’</dd> 
<dt><code>.Sq string</code></dt> 
<dd>‘string’</dd> 
<dt><code>.Em or Ap ing</code></dt> 
<dd><i>or</i>'ing</dd>
</dl> <p>For a good example of nested enclosure macros, see the ‘<code>.Op</code>’ option macro. It was created from the same underlying enclosure macros as those presented in the list above. The ‘<code>.Xo</code>’ and ‘<code>.Xc</code>’ extended argument list macros are discussed below.</p> <h3>Normal text macro</h3>
<p>‘<code>No</code>’ formats subsequent argument(s) normally, ending the effect of ‘<code>Em</code>’ and similar. Parsing is <i>not</i> suppressed, so you must prefix words like ‘<code>No</code>’ with ‘<code>\&amp;</code>’ to avoid their interpretation as mdoc macros.</p>

<p><code>Usage: .No <var>argument</var> ...</code></p>
 <dl> 
<dt><code>.Em Use caution No here .</code></dt> 
<dd>→ <i>Use caution</i> here.</dd> 
<dt><code>.Em No dogs allowed .</code></dt> 
<dd>→ <i>No</i> dogs allowed.</dd> 
<dt><code>.Em \&amp;No dogs allowed .</code></dt> 
<dd>→ <i>No dogs allowed</i>.</dd>
</dl> <p>The default width is 12n.</p> <h3>No-Space Macro</h3>
<p>The ‘<code>.Ns</code>’ macro suppresses insertion of a space between the current position and its first parameter. For example, it is useful for old style argument lists where there is no space between the flag and argument:</p>

<p><code>Usage: ... ⟨argument⟩ Ns [⟨argument⟩] ...</code></p>
<p><code> .Ns ⟨argument⟩ ...</code></p>
 <dl> 
<dt><code>.Op Fl I Ns Ar directory</code></dt> 
<dd>[<code>-I</code><var>directory</var>]</dd>
</dl> <p>Note: The ‘<code>.Ns</code>’ macro always invokes the ‘<code>.No</code>’ macro after eliminating the space unless another macro name follows it. If used as a command (i.e., the second form above in the ‘Usage’ line), ‘<code>.Ns</code>’ is identical to ‘<code>.No</code>’.</p> <h3>(Sub)section cross references</h3>
<p>Use the ‘<code>.Sx</code>’ macro to cite a (sub)section heading within the given document.</p>

<p><code>Usage: .Sx ⟨section-reference⟩ ...</code></p> <dl> 
<dt><code>.Sx Files</code></dt> 
<dd>→ Files</dd>
</dl> <p>The default width is 16n.</p> <h3>Symbolics</h3>
<p>The symbolic emphasis macro is generally a boldface macro in either the symbolic sense or the traditional English usage.</p>

<p><code>Usage: .Sy ⟨symbol⟩ ...</code></p>
 <dl> 
<dt><code>.Sy Important Notice</code></dt> 
<dd>→ <b>Important Notice</b></dd>
</dl> <p>The default width is 6n.</p> <h3>Mathematical Symbols</h3>
<p>Use this macro for mathematical symbols and similar things.</p>

<p><code>Usage: .Ms ⟨math symbol⟩ ...</code></p>
 <dl> 
<dt><code>.Ms sigma</code></dt> 
<dd>→ sigma</dd>
</dl> <p>The default width is 6n.</p> <h3>References and Citations</h3>
<p>The following macros make a modest attempt to handle references. At best, the macros make it convenient to manually drop in a subset of <a href="/docs/linux/man/1-refer/">refer</a>(1) style references.</p>
 <dl> 
<dt><code>.Rs</code></dt> 
<dd>Reference start (does not take arguments). In a section titled “See also”, it causes a break and begins collection of reference information until the reference end macro is read.</dd> 
<dt><code>.Re</code></dt> 
<dd>Reference end (does not take arguments). The reference is printed.</dd> 
<dt><code>.%A</code></dt> 
<dd>Reference author name; one name per invocation.</dd> 
<dt><code>.%B</code></dt> 
<dd>Book title.</dd> 
<dt><code>.%C</code></dt> 
<dd>City/place.</dd> 
<dt><code>.%D</code></dt> 
<dd>Date.</dd> 
<dt><code>.%I</code></dt> 
<dd>Issuer/publisher name.</dd> 
<dt><code>.%J</code></dt> 
<dd>Journal name.</dd> 
<dt><code>.%N</code></dt> 
<dd>Issue number.</dd> 
<dt><code>.%O</code></dt> 
<dd>Optional information.</dd> 
<dt><code>.%P</code></dt> 
<dd>Page number.</dd> 
<dt><code>.%Q</code></dt> 
<dd>Corporate or foreign author.</dd> 
<dt><code>.%R</code></dt> 
<dd>Report name.</dd> 
<dt><code>.%T</code></dt> 
<dd>Title of article.</dd> 
<dt><code>.%U</code></dt> 
<dd>Optional hypertext reference.</dd> 
<dt><code>.%V</code></dt> 
<dd>Volume.</dd>
</dl> <p>Macros beginning with ‘<code>%</code>’ are not callable but accept multiple arguments in the usual way. Only the ‘<code>.Tn</code>’ macro is handled properly as a parameter; other macros will cause strange output. ‘<code>.%B</code>’ and ‘<code>.%T</code>’ can be used outside of the ‘<code>.Rs/.Re</code>’ environment.</p>
<p>Example:</p> <pre>.Rs
.%A &quot;Matthew Bar&quot;
.%A &quot;John Foo&quot;
.%T &quot;Implementation Notes on foobar(1)&quot;
.%R &quot;Technical Report ABC-DE-12-345&quot;
.%Q &quot;Drofnats College&quot;
.%C &quot;Nowhere&quot;
.%D &quot;April 1991&quot;
.Re</pre> <p>produces</p>
<p><cite>Matthew Bar and John Foo, Implementation Notes on foobar(1), Technical Report ABC-DE-12-345, Drofnats College, Nowhere, April 1991.</cite></p> <h3>Trade Names or Acronyms</h3>
<p>The trade name macro prints its arguments at a smaller type size. It is intended to imitate a small caps fonts for fully capitalized acronyms.</p>

<p><code>Usage: .Tn ⟨symbol⟩ ...</code></p>
 <dl> 
<dt><code>.Tn DEC</code></dt> 
<dd>DEC</dd> 
<dt><code>.Tn ASCII</code></dt> 
<dd>ASCII</dd>
</dl> <p>The default width is 10n.</p> <h3>Extended Arguments</h3>
<p>The <code>.Xo</code> and <code>.Xc</code> macros allow one to extend an argument list on a macro boundary for the ‘<code>.It</code>’ macro (see below). Note that <code>.Xo</code> and <code>.Xc</code> are implemented similarly to all other macros opening and closing an enclosure (without inserting characters, of course). This means that the following is true for those macros also.</p>
<p>Here is an example of ‘<code>.Xo</code>’ using the space mode macro to turn spacing off:</p> <pre>.Bd -literal -offset indent
.Sm off
.It Xo Sy I Ar operation
.No \en Ar count No \en
.Xc
.Sm on
.Ed</pre> <p>produces</p> <dl> 
<dt><b>I</b><var>operation</var>\n<var>count</var>\n</dt> 

</dl> <p>Another one:</p> <pre>.Bd -literal -offset indent
.Sm off
.It Cm S No / Ar old_pattern Xo
.No / Ar new_pattern
.No / Op Cm g
.Xc
.Sm on
.Ed</pre> <p>produces</p> <dl> 
<dt><code>S</code>/<var>old_pattern</var>/<var>new_pattern</var>/[<code>g</code>]</dt> 

</dl> <p>Another example of ‘<code>.Xo</code>’ and enclosure macros: Test the value of a variable.</p> <pre>.Bd -literal -offset indent
.It Xo
.Ic .ifndef
.Oo \&amp;! Oc Ns Ar variable Oo
.Ar operator variable No ...
.Oc Xc
.Ed</pre> <p>produces</p> <dl> 
<dt><code>.ifndef</code> [!]<var>variable</var> [<var>operator variable</var> ...]</dt> <dd style="width: auto;"> </dd>
</dl> <h2>Page structure domain</h2> <h3>Section headings</h3>
<p>The following ‘<code>.Sh</code>’ section heading macros are required in every man page. The remaining section headings are recommended at the discretion of the author writing the manual page. The ‘<code>.Sh</code>’ macro is parsed but not generally callable. It can be used as an argument in a call to ‘<code>.Sh</code>’ only; it then reactivates the default font for ‘<code>.Sh</code>’.</p>
<p>The default width is 8n.</p>
<dl> 
<dt><code>.Sh Name</code></dt> 
<dd>The ‘<code>.Sh Name</code>’ macro is mandatory. If not specified, headers, footers, and page layout defaults will not be set and things will be rather unpleasant. The <i>Name</i> section consists of at least three items. The first is the ‘<code>.Nm</code>’ name macro naming the subject of the man page. The second is the name description macro, ‘<code>.Nd</code>’, which separates the subject name from the third item, which is the description. The description should be the most terse and lucid possible, as the space available is small. <p>‘<code>.Nd</code>’ first prints ‘<code>-</code>’, then all its arguments.</p> </dd> 
<dt><code>.Sh Library</code></dt> 
<dd>This section is for section two and three function calls. It should consist of a single ‘<code>.Lb</code>’ macro call; see Library Names.</dd> 
<dt><code>.Sh Synopsis</code></dt> 
<dd>The Synopsis section describes the typical usage of the subject of a man page. The macros required are either ‘<code>.Nm</code>’, ‘<code>.Cd</code>’, or ‘<code>.Fn</code>’ (and possibly ‘<code>.Fo</code>’, ‘<code>.Fc</code>’, ‘<code>.Fd</code>’, and ‘<code>.Ft</code>’). The function name macro ‘<code>.Fn</code>’ is required for manual page sections 2 and 3; the command and general name macro ‘<code>.Nm</code>’ is required for sections 1, 5, 6, 7, and 8. Section 4 manuals require a ‘<code>.Nm</code>’, ‘<code>.Fd</code>’ or a ‘<code>.Cd</code>’ configuration device usage macro. Several other macros may be necessary to produce the synopsis line as shown below: <p><code>cat</code> [<code>-benstuv</code>] [<code>-</code>] <var>file</var> ...</p> <p>The following macros were used:</p>  <p><code>.Nm cat</code></p> <p><code>.Op Fl benstuv</code></p> <p><code>.Op Fl</code></p> <p><code>.Ar file No ...</code></p> </dd> 
<dt><code>.Sh Description</code></dt> 
<dd>In most cases the first text in the Description section is a brief paragraph on the command, function or file, followed by a lexical list of options and respective explanations. To create such a list, the ‘<code>.Bl</code>’ (begin list), ‘<code>.It</code>’ (list item) and ‘<code>.El</code>’ (end list) macros are used (see Lists and Columns below).</dd> 
<dt><code>.Sh Implementation notes</code></dt> 
<dd>Implementation specific information should be placed here.</dd> 
<dt><code>.Sh Return values</code></dt> 
<dd>Sections 2, 3 and 9 function return values should go here. The ‘<code>.Rv</code>’ macro may be used to generate text for use in the Return values section for most section 2 and 3 library functions; see Return Values.</dd>
</dl>
<p>The following ‘<code>.Sh</code>’ section headings are part of the preferred manual page layout and must be used appropriately to maintain consistency. They are listed in the order in which they would be used.</p>
<dl> 
<dt><code>.Sh Environment</code></dt> 
<dd>The <i>Environment</i> section should reveal any related environment variables and clues to their behavior and/or usage.</dd> 
<dt><code>.Sh Files</code></dt> 
<dd>Files which are used or created by the man page subject should be listed via the ‘<code>.Pa</code>’ macro in the Files section.</dd> 
<dt><code>.Sh Examples</code></dt> 
<dd>There are several ways to create examples. See subsection Examples and Displays below for details.</dd> 
<dt><code>.Sh Diagnostics</code></dt> 
<dd>Diagnostic messages from a command should be placed in this section. The ‘<code>.Ex</code>’ macro may be used to generate text for use in the Diagnostics section for most section 1, 6 and 8 commands; see Exit Status.</dd> 
<dt><code>.Sh Compatibility</code></dt> 
<dd>Known compatibility issues (e.g. deprecated options or parameters) should be listed here.</dd> 
<dt><code>.Sh Errors</code></dt> 
<dd>Specific error handling, especially from library functions (man page sections 2, 3, and 9) should go here. The ‘<code>.Er</code>’ macro is used to specify an error (errno).</dd> 
<dt><code>.Sh See also</code></dt> 
<dd>References to other material on the man page topic and cross references to other relevant man pages should be placed in the See also section. Cross references are specified using the ‘<code>.Xr</code>’ macro. Currently <a href="/docs/linux/man/1-refer/">refer</a>(1) style references are not accommodated. <p>It is recommended that the cross references be sorted by section number, then alphabetically by name within each section, then separated by commas. Example:</p> <p><a href="/docs/linux/man/1-ls/">ls</a>(1), <a href="/docs/linux/man/1-ps/">ps</a>(1), <a href="/docs/linux/man/5-group/">group</a>(5), <a href="/docs/linux/man/5-passwd/">passwd</a>(5)</p> </dd> 
<dt><code>.Sh Standards</code></dt> 
<dd>If the command, library function, or file adheres to a specific implementation such as IEEE Std 1003.2 (“POSIX.2”) or ANSI X3.159-1989 (“ANSI C89”) this should be noted here. If the command does not adhere to any standard, its history should be noted in the <i>History</i> section.</dd> 
<dt><code>.Sh History</code></dt> 
<dd>Any command which does not adhere to any specific standards should be outlined historically in this section.</dd> 
<dt><code>.Sh Authors</code></dt> 
<dd>Credits should be placed here. Use the ‘<code>.An</code>’ macro for names and the ‘<code>.Aq</code>’ macro for email addresses within optional contact information. Explicitly indicate whether the person authored the initial manual page or the software or whatever the person is being credited for.</dd> 
<dt><code>.Sh Bugs</code></dt> 
<dd>Blatant problems with the topic go here.</dd>
</dl>
<p>User-specified ‘<code>.Sh</code>’ sections may be added; for example, this section was set with:</p> <pre>.Sh &quot;Page structure domain&quot;</pre> <h3>Subsection headings</h3>
<p>Subsection headings have exactly the same syntax as section headings: ‘<code>.Ss</code>’ is parsed but not generally callable. It can be used as an argument in a call to ‘<code>.Ss</code>’ only; it then reactivates the default font for ‘<code>.Ss</code>’.</p>
<p>The default width is 8n.</p> <h3>Paragraphs and Line Spacing</h3>
<dl> 
<dt><code>.Pp</code></dt> 
<dd>The ‘<code>.Pp</code>’ paragraph command may be used to specify a line space where necessary. The macro is not necessary after a ‘<code>.Sh</code>’ or ‘<code>.Ss</code>’ macro or before a ‘<code>.Bl</code>’ or ‘<code>.Bd</code>’ macro (which both assert a vertical distance unless the <code>-compact</code> flag is given). <p>The macro is neither callable nor parsed and takes no arguments; an alternative name is ‘<code>.Lp</code>’.</p> </dd>
</dl> <h3>Keeps</h3>
<p>The only keep that is implemented at this time is for words. The macros are ‘<code>.Bk</code>’ (begin keep) and ‘<code>.Ek</code>’ (end keep). The only option that ‘<code>.Bk</code>’ currently accepts is <code>-words</code> (also the default); this prevents breaks in the middle of options. In the example for <code>make</code> command-line arguments (see What's in a Name), the keep prevents nroff from placing the flag and the argument on separate lines.</p>
<p>Neither macro is callable or parsed.</p>
<p>More work needs to be done on the keep macros; specifically, a <code>-line</code> option should be added.</p> <h3>Examples and Displays</h3>
<p>There are seven types of displays.</p>
<dl> 
<dt><code>.D1</code></dt> 
<dd>(This is D-one.) Display one line of indented text. This macro is parsed but not callable.  <p><code>-ldghfstru</code></p> <p>The above was produced by: <code>.D1 Fl ldghfstru</code>.</p> </dd> 
<dt><code>.Dl</code></dt> 
<dd>(This is D-ell.) Display one line of indented <i>literal</i> text. The ‘<code>.Dl</code>’ example macro has been used throughout this file. It allows the indentation (display) of one line of text. Its default font is set to constant width (literal). ‘<code>.Dl</code>’ is parsed but not callable.  <p><code>% ls -ldg /usr/local/bin</code></p> <p>The above was produced by: <code>.Dl % ls \-ldg /usr/local/bin</code>.</p> </dd> 
<dt><code>.Bd</code></dt> 
<dd>Begin display. The ‘<code>.Bd</code>’ display must be ended with the ‘<code>.Ed</code>’ macro. It has the following syntax:  <dl> 
<dt><code>.Bd</code> {-literal | -filled | -unfilled | -ragged | -centered} [-offset ⟨string⟩] [-file ⟨file name⟩] [-compact]</dt> <dd style="width: auto;"> </dd> </dl>  <dl> 
<dt><code>-ragged</code></dt> 
<dd>Fill, but do not adjust (leave the right margin ragged).</dd> 
<dt><code>-centered</code></dt> 
<dd>Center lines between the current left and right margin. Note that each single line is centered.</dd> 
<dt><code>-unfilled</code></dt> 
<dd>Do not fill; break lines where their input lines are broken. This can produce overlong lines without warning messages.</dd> 
<dt><code>-filled</code></dt> 
<dd>Display a filled block. Text is filled and adjusted; the left and right margins are straight.</dd> 
<dt><code>-literal</code></dt> 
<dd>Display block with literal font (usually fixed-width). Useful for source code or simple tabbed or spaced text.</dd> 
<dt><code>-file</code> ⟨<var>file name</var>⟩</dt> 
<dd>The file whose name follows the <code>-file</code> flag is read and displayed before any data enclosed with ‘<code>.Bd</code>’ and ‘<code>.Ed</code>’, using the selected display type. Any troff/mdoc commands in the file will be processed.</dd> 
<dt><code>-offset</code> ⟨<var>string</var>⟩</dt> 
<dd>If <code>-offset</code> is specified with one of the following strings, the string is interpreted to indicate the level of indentation for the forthcoming block of text:  <dl> 
<dt><var>left</var></dt> 
<dd>Align block on the current left margin; this is the default mode of ‘<code>.Bd</code>’.</dd> 
<dt><var>center</var></dt> 
<dd>Supposedly center the block. At this time unfortunately, the block merely gets left aligned about an imaginary center margin.</dd> 
<dt><var>indent</var></dt> 
<dd>Indent by one default indent value or tab. The default indent value is also used for the ‘<code>.D1</code>’ and ‘<code>.Dl</code>’ macros, so one is guaranteed the two types of displays will line up. The indentation value is normally set to 6n or about two thirds of an inch (six constant width characters).</dd> 
<dt><var>indent-two</var></dt> 
<dd>Indent two times the default indent value.</dd> 
<dt><var>right</var></dt> 
<dd>This <i>left</i> aligns the block about two inches from the right side of the page. This macro needs work and perhaps may never do the right thing within troff.</dd> </dl> <p>If ⟨string⟩ is a valid numeric expression instead (<i>with a scaling indicator other than</i> ‘<i>u</i>’), use that value for indentation. The most useful scaling indicators are ‘m’ and ‘n’, specifying the so-called <i>Em</i> and <i>En square</i>. This is approximately the width of the letters ‘m’ and ‘n’ respectively of the current font (for nroff output, both scaling indicators give the same values). If ⟨string⟩ isn't a numeric expression, it is tested whether it is an mdoc macro name, and the default offset value associated with this macro is used. Finally, if all tests fail, the width of ⟨string⟩ (typeset with a fixed-width font) is taken as the offset.</p> </dd> 
<dt><code>-compact</code></dt> 
<dd>Suppress insertion of vertical space before begin of display.</dd> </dl> </dd> 
<dt><code>.Ed</code></dt> 
<dd>End display (takes no arguments).</dd>
</dl> <h3>Lists and Columns</h3>
<p>There are several types of lists which may be initiated with the ‘<code>.Bl</code>’ begin-list macro. Items within the list are specified with the ‘<code>.It</code>’ item macro, and each list must end with the ‘<code>.El</code>’ macro. Lists may be nested within themselves and within displays. The use of columns inside of lists or lists inside of columns is untested.</p>
<p>In addition, several list attributes may be specified such as the width of a tag, the list offset, and compactness (blank lines between items allowed or disallowed). Most of this document has been formatted with a tag style list (<code>-tag</code>).</p>
<p>It has the following syntax forms:</p>
 <dl> 
<dt><code>.Bl</code> {-hang | -ohang | -tag | -diag | -inset} [-width ⟨string⟩] [-offset ⟨string⟩] [-compact]</dt> <dd style="width: auto;"> </dd> 
<dt><code>.Bl</code> -column [-offset ⟨string⟩] ⟨string1⟩ ⟨string2⟩ ...</dt> <dd style="width: auto;"> </dd> 
<dt><code>.Bl</code> {-item | -enum [-nested] | -bullet | -hyphen | -dash} [-offset ⟨string⟩] [-compact]</dt> <dd style="width: auto;"> </dd>
</dl> <p>And now a detailed description of the list types.</p>

<dl> 
<dt><code>-bullet</code></dt> 
<dd>A bullet list. <pre>.Bl -bullet -offset indent -compact
.It
Bullet one goes here.
.It
Bullet two here.
.El</pre> <p>Produces:</p>  <ul> <li>Bullet one goes here.</li> <li>Bullet two here.</li> </ul>  </dd> 
<dt><code>-dash</code> (or <code>-hyphen</code>)</dt> 
<dd>A dash list. <pre>.Bl -dash -offset indent -compact
.It
Dash one goes here.
.It
Dash two here.
.El</pre> <p>Produces:</p>  <ul> <li>Dash one goes here.</li> <li>Dash two here.</li> </ul>  </dd> 
<dt><code>-enum</code></dt> 
<dd>An enumerated list. <pre>.Bl -enum -offset indent -compact
.It
Item one goes here.
.It
And item two here.
.El</pre> <p>The result:</p>  <ol> <li>Item one goes here.</li> <li>And item two here.</li> </ol> <p>If you want to nest enumerated lists, use the <code>-nested</code> flag (starting with the second-level list):</p> <pre>.Bl -enum -offset indent -compact
.It
Item one goes here
.Bl -enum -nested -compact
.It
Item two goes here.
.It
And item three here.
.El
.It
And item four here.
.El</pre> <p>Result:</p>  <ol> <li>Item one goes here. <ol> <li>Item two goes here.</li> <li>And item three here.</li> </ol> </li> <li>And item four here.</li> </ol>  </dd> 
<dt><code>-item</code></dt> 
<dd>A list of type <code>-item</code> without list markers. <pre>.Bl -item -offset indent
.It
Item one goes here.
Item one goes here.
Item one goes here.
.It
Item two here.
Item two here.
Item two here.
.El</pre> <p>Produces:</p> <ul> <li>Item one goes here. Item one goes here. Item one goes here.</li> <li>Item two here. Item two here. Item two here.</li> </ul>  </dd> 
<dt><code>-tag</code></dt> 
<dd>A list with tags. Use <code>-width</code> to specify the tag width.  <dl> 
<dt>SL</dt> 
<dd>sleep time of the process (seconds blocked)</dd> 
<dt>PAGEIN</dt> 
<dd>number of disk I/O operations resulting from references by the process to pages not loaded in core.</dd> 
<dt>UID</dt> 
<dd>numerical user-id of process owner</dd> 
<dt>PPID</dt> 
<dd>numerical id of parent of process priority (non-positive when in non-interruptible wait)</dd> </dl> <p>The raw text:</p> <pre>.Bl -tag -width &quot;PPID&quot; -compact -offset indent
.It SL
sleep time of the process (seconds blocked)
.It PAGEIN
number of disk I/O operations resulting from references
by the process to pages not loaded in core.
.It UID
numerical user-id of process owner
.It PPID
numerical id of parent of process priority
(non-positive when in non-interruptible wait)
.El</pre>  </dd> 
<dt><code>-diag</code></dt> 
<dd>Diag lists create section four diagnostic lists and are similar to inset lists except callable macros are ignored. The <code>-width</code> flag is not meaningful in this context. <p>Example:</p> <pre>.Bl -diag
.It You can't use Sy here.
The message says all.
.El</pre> <p>produces</p> <dl> 
<dt>You can't use Sy here.</dt> 
<dd>The message says all.</dd> </dl>  </dd> 
<dt><code>-hang</code></dt> 
<dd>A list with hanging tags. <dl> 
<dt><i>Hanged</i></dt> 
<dd>labels appear similar to tagged lists when the label is smaller than the label width.</dd> 
<dt><i>Longer hanged list labels</i></dt> 
<dd>blend into the paragraph unlike tagged paragraph labels.</dd> </dl> <p>And the unformatted text which created it:</p> <pre>.Bl -hang -offset indent
.It Em Hanged
labels appear similar to tagged lists when the
label is smaller than the label width.
.It Em Longer hanged list labels
blend into the paragraph unlike
tagged paragraph labels.
.El</pre>  </dd> 
<dt><code>-ohang</code></dt> 
<dd>Lists with overhanging tags do not use indentation for the items; tags are written to a separate line. <dl> 
<dt><b>SL</b></dt> 
<dd>sleep time of the process (seconds blocked)</dd> 
<dt><b>PAGEIN</b></dt> 
<dd>number of disk I/O operations resulting from references by the process to pages not loaded in core.</dd> 
<dt><b>UID</b></dt> 
<dd>numerical user-id of process owner</dd> 
<dt><b>PPID</b></dt> 
<dd>numerical id of parent of process priority (non-positive when in non-interruptible wait)</dd> </dl> <p>The raw text:</p> <pre>.Bl -ohang -offset indent
.It Sy SL
sleep time of the process (seconds blocked)
.It Sy PAGEIN
number of disk I/O operations resulting from references
by the process to pages not loaded in core.
.It Sy UID
numerical user-id of process owner
.It Sy PPID
numerical id of parent of process priority
(non-positive when in non-interruptible wait)
.El</pre>  </dd> 
<dt><code>-inset</code></dt> 
<dd>Here is an example of inset labels: <dl> 
<dt><i>Tag</i></dt> 
<dd>The tagged list (also called a tagged paragraph) is the most common type of list used in the Berkeley manuals. Use a <code>-width</code> attribute as described below.</dd> 
<dt><i>Diag</i></dt> 
<dd>Diag lists create section four diagnostic lists and are similar to inset lists except callable macros are ignored.</dd> 
<dt><i>Hang</i></dt> 
<dd>Hanged labels are a matter of taste.</dd> 
<dt><i>Ohang</i></dt> 
<dd>Overhanging labels are nice when space is constrained.</dd> 
<dt><i>Inset</i></dt> 
<dd>Inset labels are useful for controlling blocks of paragraphs and are valuable for converting mdoc manuals to other formats.</dd> </dl> <p>Here is the source text which produced the above example:</p> <pre>.Bl -inset -offset indent
.It Em Tag
The tagged list (also called a tagged paragraph)
is the most common type of list used in the
Berkeley manuals.
.It Em Diag
Diag lists create section four diagnostic lists
and are similar to inset lists except callable
macros are ignored.
.It Em Hang
Hanged labels are a matter of taste.
.It Em Ohang
Overhanging labels are nice when space is constrained.
.It Em Inset
Inset labels are useful for controlling blocks of
paragraphs and are valuable for converting
.Xr mdoc
manuals to other formats.
.El</pre>  </dd> 
<dt><code>-column</code></dt> 
<dd>This list type generates multiple columns. The number of columns and the width of each column is determined by the arguments to the <code>-column</code> list, ⟨<var>string1</var>⟩, ⟨<var>string2</var>⟩, etc. If ⟨<var>stringN</var>⟩ starts with a ‘<code>.</code>’ (dot) immediately followed by a valid mdoc macro name, interpret ⟨<var>stringN</var>⟩ and use the width of the result. Otherwise, the width of ⟨<var>stringN</var>⟩ (typeset with a fixed-width font) is taken as the <var>N</var>th column width. <p>Each ‘<code>.It</code>’ argument is parsed to make a row, each column within the row is a separate argument separated by a tab or the ‘<code>.Ta</code>’ macro.</p> <p>The table:</p> <table> <tr> <td><b>String</b></td> <td><b>Nroff</b></td> <td><b>Troff</b></td> </tr> <tr> <td><code>&lt;=</code></td> <td>&lt;=</td> <td>≤</td> </tr> <tr> <td><code>&gt;=</code></td> <td>&gt;=</td> <td>≥</td> </tr> </table> <p>was produced by:</p> <pre>.Bl -column -offset indent &quot;.Sy String&quot; &quot;.Sy Nroff&quot; &quot;.Sy Troff&quot;
.It Sy String Ta Sy Nroff Ta Sy Troff
.It Li &lt;= Ta &lt;= Ta \*(&lt;=
.It Li &gt;= Ta &gt;= Ta \*(&gt;=
.El</pre> <p>Don't abuse this list type! For more complicated cases it might be far better and easier to use <a href="/docs/linux/man/1-tbl/">tbl</a>(1), the table preprocessor.</p> </dd>
</dl>
<p>Other keywords:</p>
<dl> 
<dt><code>-width</code> ⟨<var>string</var>⟩</dt> 
<dd>If ⟨<var>string</var>⟩ starts with a ‘<code>.</code>’ (dot) immediately followed by a valid mdoc macro name, interpret ⟨<var>string</var>⟩ and use the width of the result. Almost all lists in this document use this option. <p>Example:</p> <pre>.Bl -tag -width &quot;.Fl test Ao Ar string Ac&quot;
.It Fl test Ao Ar string Ac
This is a longer sentence to show how the
.Fl width
flag works in combination with a tag list.
.El</pre> <p>gives:</p> <dl> 
<dt><code>-test</code> ⟨<var>string</var>⟩</dt> 
<dd>This is a longer sentence to show how the <code>-width</code> flag works in combination with a tag list.</dd> </dl> <p>(Note that the current state of mdoc is saved before ⟨<var>string</var>⟩ is interpreted; afterward, all variables are restored again. However, boxes (used for enclosures) can't be saved in GNU <a href="/docs/linux/man/1-troff/">troff</a>(1); as a consequence, arguments must always be <i>balanced</i> to avoid nasty errors. For example, do not write ‘<code>.Ao Ar string</code>’ but ‘<code>.Ao Ar string Xc</code>’ instead if you really need only an opening angle bracket.)</p> <p>Otherwise, if ⟨<var>string</var>⟩ is a valid numeric expression (<i>with a scaling indicator other than</i> ‘<i>u</i>’), use that value for indentation. The most useful scaling indicators are ‘m’ and ‘n’, specifying the so-called <i>Em</i> and <i>En square</i>. This is approximately the width of the letters ‘m’ and ‘n’ respectively of the current font (for nroff output, both scaling indicators give the same values). If ⟨<var>string</var>⟩ isn't a numeric expression, it is tested whether it is an mdoc macro name, and the default width value associated with this macro is used. Finally, if all tests fail, the width of ⟨<var>string</var>⟩ (typeset with a fixed-width font) is taken as the width.</p> <p>If a width is not specified for the tag list type, ‘6n’ is used.</p> </dd> 
<dt><code>-offset</code> ⟨<var>string</var>⟩</dt> 
<dd>If ⟨<var>string</var>⟩ is <var>indent</var>, a default indent value (normally set to 6n, similar to the value used in ‘<code>.Dl</code>’ or ‘<code>.Bd</code>’) is used. If ⟨<var>string</var>⟩ is a valid numeric expression instead (<i>with a scaling indicator other than</i> ‘<i>u</i>’), use that value for indentation. The most useful scaling indicators are ‘m’ and ‘n’, specifying the so-called <i>Em</i> and <i>En square</i>. This is approximately the width of the letters ‘m’ and ‘n’ respectively of the current font (for nroff output, both scaling indicators give the same values). If ⟨<var>string</var>⟩ isn't a numeric expression, it is tested whether it is an mdoc macro name, and the default offset value associated with this macro is used. Finally, if all tests fail, the width of ⟨<var>string</var>⟩ (typeset with a fixed-width font) is taken as the offset.</dd> 
<dt><code>-compact</code></dt> 
<dd>Suppress insertion of vertical space before the list and between list items.</dd>
</dl> <h2>Miscellaneous macros</h2>
<p>A double handful of macros fit only uncomfortably into one of the above sections. Of these, we couldn't find attested examples for ‘<code>Me</code>’ or ‘<code>Ot</code>’. They are documented here for completeness—if you know their proper usage, please send a mail to <a href="mailto:groff@gnu.org">groff@gnu.org</a> and include a specimen with its provenance.</p>
<dl> 
<dt><code>.Bt</code></dt> 
<dd>formats boilerplate text. <dl> 
<dt><code>.Bt</code></dt> 
<dd>→ is currently in beta test.</dd> </dl> <p>It is neither callable nor parsed and takes no arguments. Its default width is 6n.</p> </dd> 
<dt><code>.Fr</code></dt> 
<dd>is an obsolete means of specifying a function return value.  <p>Usage: .<code>Fr</code> <var>return-value</var> ...</p> <p>‘<code>Fr</code>’ allows a break right before the return value (usually a single digit) which is bad typographical behaviour. Instead, set the return value with the rest of the code, using ‘<code>\~</code>’ to tie the return value to the previous word.</p> <p>Its default width is 12n.</p> </dd> 
<dt><code>.Hf</code></dt> 
<dd>Inlines the contents of a (header) file into the document.  <p>Usage: .<code>Hf</code> <var>file</var></p> <p>It first prints ‘<code>File:</code>’ followed by the file name, then the contents of <var>file</var>. It is neither callable nor parsed.</p> </dd> 
<dt><code>.Lk</code></dt> 
<dd>Embed hyperlink. This is a GNU extension introduced in <i>groff</i> 1.17 (April 2001).  <p>Usage: .<code>Lk</code> <var>uri</var> [<var>link-text</var>]</p> <p>Its default width is 6n.</p> </dd> 
<dt><code>.Me</code></dt> 
<dd>Usage unknown. The mdoc sources describe it as a macro for “menu entries”. <p>Its default width is 6n.</p> </dd> 
<dt><code>.Mt</code></dt> 
<dd>Embed email address. This is a GNU extension introduced in <i>groff</i> 1.17 (April 2001).  <p>Usage: .<code>Mt</code> <var>email-address</var></p> <p>Its default width is 6n.</p> </dd> 
<dt><code>.Ot</code></dt> 
<dd>Usage unknown. The mdoc sources describe it as “old function type (fortran)”.</dd> 
<dt><code>.Sm</code></dt> 
<dd>Manipulate or toggle argument-spacing mode.  <p>Usage: .<code>Sm</code> [<code>on</code> | <code>off</code>] ...</p> <p>If argument-spacing mode is off, no spaces between macro arguments are inserted. If called without a parameter (or if the next parameter is neither ‘<code>on</code>’ nor ‘<code>off</code>’), ‘<code>Sm</code>’ toggles argument-spacing mode.</p> <p>Its default width is 8n.</p> </dd> 
<dt><code>.Ud</code></dt> 
<dd>formats boilerplate text. <dl> 
<dt><code>.Ud</code></dt> 
<dd>→ currently under development.</dd> </dl> <p>It is neither callable nor parsed and takes no arguments. Its default width is 8n.</p> </dd>
</dl> <h2>Predefined strings</h2>
<p>The following strings are predefined for compatibility with legacy mdoc documents. Contemporary ones should use the alternatives shown in the “Prefer” column below. See <a href="/docs/linux/man/7-groff_char/">groff_char</a>(7) for a full discussion of these special character escape sequences.</p>

<table> <tr> <td style="text-align: center;"><b>String</b></td> <td><b>7-bit</b></td> <td><b>8-bit</b></td> <td><b>UCS</b></td> <td><b>Prefer</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>\*(&lt;=</td> <td>&lt;=</td> <td>&lt;=</td> <td>≤</td> <td>\[&lt;=]</td> <td>less than or equal to</td> </tr> <tr> <td>\*(&gt;=</td> <td>&gt;=</td> <td>&gt;=</td> <td>≥</td> <td>\[&gt;=]</td> <td>greater than or equal to</td> </tr> <tr> <td>\*(Rq</td> <td>&quot;</td> <td>&quot;</td> <td>”</td> <td>\[rq]</td> <td>right double quote</td> </tr> <tr> <td>\*(Lq</td> <td>&quot;</td> <td>&quot;</td> <td>“</td> <td>\[lq]</td> <td>left double quote</td> </tr> <tr> <td>\*(ua</td> <td>^</td> <td>^</td> <td>↑</td> <td>\[ua]</td> <td>vertical arrow up</td> </tr> <tr> <td>\*(aa</td> <td>'</td> <td>´</td> <td>´</td> <td>\[aa]</td> <td>acute accent</td> </tr> <tr> <td>\*(ga</td> <td>`</td> <td>`</td> <td>`</td> <td>\[ga]</td> <td>grave accent</td> </tr> <tr> <td>\*(q</td> <td>&quot;</td> <td>&quot;</td> <td>&quot;</td> <td>\[dq]</td> <td>neutral double quote</td> </tr> <tr> <td>\*(Pi</td> <td>pi</td> <td>pi</td> <td>pi</td> <td>\[*p]</td> <td>lowercase pi</td> </tr> <tr> <td>\*(Ne</td> <td>!=</td> <td>!=</td> <td>≠</td> <td>\[!=]</td> <td>not equals</td> </tr> <tr> <td>\*(Le</td> <td>&lt;=</td> <td>&lt;=</td> <td>≤</td> <td>\[&lt;=]</td> <td>less than or equal to</td> </tr> <tr> <td>\*(Ge</td> <td>&gt;=</td> <td>&gt;=</td> <td>≥</td> <td>\[&gt;=]</td> <td>greater than or equal to</td> </tr> <tr> <td>\*(Lt</td> <td>&lt;</td> <td>&lt;</td> <td>&lt;</td> <td>&lt;</td> <td>less than</td> </tr> <tr> <td>\*(Gt</td> <td>&gt;</td> <td>&gt;</td> <td>&gt;</td> <td>&gt;</td> <td>greater than</td> </tr> <tr> <td>\*(Pm</td> <td>+-</td> <td>±</td> <td>±</td> <td>\[+-]</td> <td>plus or minus</td> </tr> <tr> <td>\*(If</td> <td>infinity</td> <td>infinity</td> <td>infinity</td> <td>\[if]</td> <td>infinity</td> </tr> <tr> <td>\*(Am</td> <td>&amp;</td> <td>&amp;</td> <td>&amp;</td> <td>&amp;</td> <td>ampersand</td> </tr> <tr> <td>\*(Na</td> <td>NaN</td> <td>NaN</td> <td>NaN</td> <td>.Em NaN</td> <td>not a number (slanted)</td> </tr> <tr> <td>\*(Ba</td> <td>|</td> <td>|</td> <td>|</td> <td>|</td> <td>bar (upright)</td> </tr>
</table>
<p>Some column headings are shorthand for standardized character encodings; “7-bit” for ISO 646:1991 IRV (US-ASCII), “8-bit” for ISO Latin-1 (8859-1), and “UCS” for ISO 10646 (Unicode character set). Historically, mdoc configured the string definitions to fit the capabilities expected of the output device. Old typesetters lacked directional double quotes, producing repeated directional single quotes ‘‘like this’’; early versions of mdoc in fact defined the ‘<code>Lq</code>’ and ‘<code>Rq</code>’ strings this way. Nowadays, output drivers take on the responsibility of glyph substitution, as they possess relevant knowledge of their available repertoires. The ‘<code>Ba</code>’ and ‘<code>Na</code>’ strings imply a mandatory typeface: upright (roman) in the former, and slanted (italics) with the latter.</p> <h2>Diagnostics</h2>
<p>The debugging macro ‘<code>.Db</code>’ offered by previous versions of mdoc is unavailable in GNU <a href="/docs/linux/man/1-troff/">troff</a>(1) since the latter provides better facilities to check parameters; additionally, groff mdoc implements many error and warning messages, making the package more robust and more verbose.</p>
<p>The remaining debugging macro is ‘<code>.Rd</code>’, which dumps the package's global register and string contents to the standard error stream. A normal user will never need it.</p> <h2>Options</h2>
<p>The following groff options set registers (with <code>-r</code>) and strings (with <code>-d</code>) recognized and used by the mdoc macro package. To ensure rendering consistent with output device capabilities and reader preferences, man pages should never manipulate them.</p>
<p>Setting string ‘<code>AD</code>’ configures the adjustment mode for most formatted text. Typical values are ‘<code>b</code>’ for adjustment to both margins (the default), or ‘<code>l</code>’ for left alignment (ragged right margin). Any valid argument to groff's ‘<code>ad</code>’ request may be used. See <a href="/docs/linux/man/7-groff/">groff</a>(7) for less-common choices.</p>
<p><code>groff -Tutf8 -dAD=l -mdoc groff_mdoc.7 | less -R</code></p>
<p>Setting register ‘<code>C</code>’ to 1 numbers output pages consecutively, rather than resetting the page number to 1 (or the value of register ‘<code>P</code>’) with each new mdoc document.</p>
<p>By default, the package inhibits page breaks, headers, and footers in the midst of the document text if it is being displayed with a terminal device such as ‘latin1’ or ‘utf8’, to enable more efficient viewing of the page. This behavior can be changed to format the page as if for 66-line Teletype output by setting the continuous rendering register ‘<code>cR</code>’ to zero while calling <a href="/docs/linux/man/1-groff/">groff</a>(1).</p>
<p><code>groff -Tlatin1 -rcR=0 -mdoc foo.man &gt; foo.txt</code></p><p>On HTML devices, it cannot be disabled.</p><p>Section headings (defined with ‘<code>.Sh</code>’) and page titles in headers (defined with ‘<code>.Dt</code>’) can be presented in full capitals by setting the registers ‘<code>CS</code>’ and ‘<code>CT</code>’, respectively, to 1. These transformations are off by default because they discard case distinction information.</p>
<p>Setting register ‘<code>D</code>’ to 1 enables double-sided page layout, which is only distinct when not continuously rendering. It places the page number at the bottom right on odd-numbered (recto) pages, and at the bottom left on even-numbered (verso) pages, swapping places with the arguments to ‘<code>.Os</code>’.</p>
<p><code>groff -Tps -rD1 -mdoc foo.man &gt; foo.ps</code></p>
<p>The value of the ‘<code>FT</code>’ register determines the footer's distance from the page bottom; this amount is always negative and should specify a scaling unit. At one half-inch above this location, the page text is broken before writing the footer. It is ignored if continuous rendering is enabled. The default is “-0.5i - 1v”.</p>
<p>The ‘<code>HF</code>’ string sets the font used for section and subsection headings; the default is ‘<code>B</code>’ (bold style of the default family). Any valid argument to groff's ‘<code>ft</code>’ request may be used.</p>
<p>Normally, automatic hyphenation is enabled using a mode appropriate to the groff locale; see section “Localization“ of <a href="/docs/linux/man/7-groff/">groff</a>(7). It can be disabled by setting the ‘<code>HY</code>’ register to zero.</p>
<p><code>groff -Tutf8 -rHY=0 -mdoc foo.man | less -R</code></p>
<p>The paragraph and subsection heading indentation amounts can be changed by setting the registers ‘<code>BP</code>’ and ‘<code>SN</code>’.</p>
<p><code>groff -Tutf8 -rBP=4n -rSN=2n -mdoc foo.man | less -R</code></p><p>The default paragraph and subsection heading indentation amounts are 5n and 3n, respectively. Section headings are set with an indentation of zero.</p><p>The line and title lengths can be changed by setting the registers ‘<code>LL</code>’ and ‘<code>LT</code>’, respectively:</p>
<p><code>groff -Tutf8 -rLL=100n -rLT=100n -mdoc foo.man | less -R</code></p><p>If not set, both registers default to 80n for terminal devices and 6.5i otherwise.</p><p>The ‘<code>MF</code>’ string sets the font used for man page identifiers in document headers and footers and in the formatted output of the ‘<code>Xr</code>’ macro. The default is ‘<code>I</code>’ (italic style of the default family). Any valid argument to groff's ‘<code>ft</code>’ request may be used.</p>
<p>Setting the ‘<code>P</code>’ register starts enumeration of pages at its value. The default is 1.</p>
<p>The ‘<code>PO</code>’ register configures the page offset. The default is device-dependent; typically 0 for terminal devices and 1i otherwise.</p>
<p>To change the document font size to 11p or 12p, set register ‘<code>S</code>’ accordingly:</p>
<p><code>groff -Tdvi -rS11 -mdoc foo.man &gt; foo.dvi</code></p><p>Register ‘<code>S</code>’ is ignored when formatting for terminal devices.</p><p>By default, groff hyperlinks the formatted text of ‘<code>Lk</code>’, ‘<code>Mt</code>’, and ‘<code>Xr</code>’ calls on output devices that support hyperlinking (“html”, “pdf”, and terminal devices). Set the ‘<code>U</code>’ register to 0 to disable this feature.</p>
<p>Setting the ‘<code>X</code>’ register to a page number <var>p</var> numbers its successors as <var>p</var><code>a</code>, <var>p</var><code>b</code>, <var>p</var><code>c</code>, and so forth. The register tracking the suffixed page letter uses format ‘<code>a</code>’ (see the ‘<code>af</code>’ request in <a href="/docs/linux/man/7-groff/">groff</a>(7)).</p> <h2>Files</h2>
<dl> 
<dt>/usr/share/groff/1.24.1/tmac/andoc.tmac</dt> 
<dd>This brief groff program detects whether the man or mdoc macro package is being used by a document and loads the correct macro definitions, taking advantage of the fact that pages using them must call <code>TH</code> or <code>Dd</code>, respectively, before any other macros. A user typing, for example, <p><code>groff -mandoc page.1</code></p> need not know which package the file page.1 uses. Multiple man pages, in either format, can be handled; andoc.tmac reloads each macro package as necessary.</dd> 
<dt>/usr/share/groff/1.24.1/tmac/doc.tmac</dt> 
<dd>implements the bulk of the groff mdoc package and loads further components as needed from the mdoc subdirectory.</dd> 
<dt>/usr/share/groff/1.24.1/tmac/doc-old.tmac</dt> 
<dd>implements a legacy version of the mdoc package; it was superseded in 4.4BSD (1994) and is needed only to render certain man pages from 4.3BSD-Reno.</dd> 
<dt>/usr/share/groff/1.24.1/tmac/mdoc.tmac</dt> 
<dd>is a wrapper enabling the package to be loaded with the option “<code>-m mdoc</code>”.</dd> 
<dt>/usr/share/groff/1.24.1/tmac/mdoc/doc-common</dt> 
<dd>defines macros, registers, and strings concerned with the production of formatted output. It includes strings of the form ‘<code>doc-volume-ds-<var>X</var></code>’ and ‘<code>doc-volume-as-<var>X</var></code>’ for manual section titles and architecture identifiers, respectively, where <var>X</var> is an argument recognized by .<code>Dt</code>.</dd> 
<dt>/usr/share/groff/1.24.1/tmac/mdoc/doc-nroff</dt> 
<dd>defines parameters appropriate for rendering to terminal devices.</dd> 
<dt>/usr/share/groff/1.24.1/tmac/mdoc/doc-ditroff</dt> 
<dd>defines parameters appropriate for rendering to typesetter devices.</dd> 
<dt>/usr/share/groff/1.24.1/tmac/mdoc/doc-syms</dt> 
<dd>defines many strings and macros that interpolate formatted text, such as names of operating system releases, *BSD libraries, and standards documents. The string names are of the form ‘<code>doc-str-<var>O</var><code>-</code><var>V</var></code>’, ‘<code>doc-str-St<code>--</code><var>S</var><code>-</code><var>I</var></code>’ (observe the double dashes), or ‘<code>doc-str-Lb-<var>L</var></code>’, where <var>O</var> is one of the operating system macros from section General text domain above, <var>V</var> is an encoding of an operating system release (sometimes omitted along with the ‘<code>-</code>’ preceding it), <var>S</var> an identifier for a standards body or committee, <var>I</var> one for an issue of a standard promulgated by <var>S</var>, and <var>L</var> a keyword identifying a *BSD library.</dd> 
<dt>/usr/share/groff/site-tmac/mdoc.local</dt> 
<dd>This file houses local additions and customizations to the package. It can be empty.</dd>
</dl> <h2>See also</h2>
<p>The <a href="https://mandoc.bsd.lv/">mandoc</a> project maintains an independent implementation of the mdoc language and a renderer that directly parses its markup as well as that of man.</p>
<p><a href="/docs/linux/man/1-groff/">groff</a>(1), <a href="/docs/linux/man/1-man/">man</a>(1), <a href="/docs/linux/man/1-troff/">troff</a>(1), <a href="/docs/linux/man/7-groff_man/">groff_man</a>(7), <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7)</p> <h2>Bugs</h2>
<p>Section 3f has not been added to the header routines.</p>
<p>‘<code>.Fn</code>’ needs to have a check to prevent splitting up the line if its length is too short. Occasionally it separates the last parenthesis, and sometimes looks ridiculous if output lines are being filled.</p>
<p>The list and display macros do not do any keeps and certainly should be able to.</p>
<p>As of groff 1.23, ‘<code>Tn</code>’ no longer changes the type size; this functionality may return in a future release.</p>
