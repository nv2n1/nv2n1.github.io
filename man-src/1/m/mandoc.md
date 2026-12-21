---
title: "mandoc(1)"
name: "mandoc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mandoc/"
description: "mandoc – format manual pages"
---

<p><code>mandoc</code> – format manual pages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mandoc</code></td> <td>[<code>-ac</code>] [<code>-I</code> <code>os</code>=<var>name</var>] [<code>-K</code> <var>encoding</var>] [<code>-mdoc</code> | <code>-man</code>] [<code>-O</code> <var>options</var>] [<code>-T</code> <var>output</var>] [<code>-W</code> <var>level</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>mandoc</code> utility formats manual pages for display.</p>
<p>By default, <code>mandoc</code> reads <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) or <a href="/docs/linux/man/7-man/">man</a>(7) text from stdin and produces <code>-T</code> <code>locale</code> output.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>If the standard output is a terminal device and <code>-c</code> is not specified, use <a href="/docs/linux/man/1-less/">less</a>(1) to paginate the output, just like <a href="/docs/linux/man/1-man/">man</a>(1) would.</dd> 
<dt><code>-c</code></dt> 
<dd>Copy the formatted manual pages to the standard output without using <a href="/docs/linux/man/1-less/">less</a>(1) to paginate them. This is the default. It can be specified to override <code>-a</code>.</dd> 
<dt><code>-I</code> <code>os</code>=<var>name</var></dt> 
<dd>Override the default operating system <var>name</var> for the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) <code>Os</code> and for the <a href="/docs/linux/man/7-man/">man</a>(7) <code>TH</code> macro.</dd> 
<dt><code>-K</code> <var>encoding</var></dt> 
<dd>Specify the input encoding. The supported <var>encoding</var> arguments are <code>us-ascii</code>, <code>iso-8859-1</code>, and <code>utf-8</code>. If not specified, autodetection uses the first match in the following list: <ol> <li>If the first three bytes of the input file are the UTF-8 byte order mark (BOM, 0xefbbbf), input is interpreted as <code>utf-8</code>.</li> <li>If the first or second line of the input file matches the <b>emacs</b> mode line format  <p>.\&quot; -*- [...;] coding: <var>encoding</var>; -*-</p> <p>then input is interpreted according to <var>encoding</var>.</p> </li> <li>If the first non-ASCII byte in the file introduces a valid UTF-8 sequence, input is interpreted as <code>utf-8</code>.</li> <li>Otherwise, input is interpreted as <code>iso-8859-1</code>.</li> </ol> </dd> 
<dt><code>-mdoc</code> | <code>-man</code></dt> 
<dd>With <code>-mdoc</code>, all input files are interpreted as <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7). With <code>-man</code>, all input files are interpreted as <a href="/docs/linux/man/7-man/">man</a>(7). By default, the input language is automatically detected for each file: if the first macro is <code>Dd</code> or <code>Dt</code>, the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) parser is used; otherwise, the <a href="/docs/linux/man/7-man/">man</a>(7) parser is used. With other arguments, <code>-m</code> is silently ignored.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>Comma-separated output options. See the descriptions of the individual output formats for supported <var>options</var>.</dd> 
<dt><code>-T</code> <var>output</var></dt> 
<dd>Select the output format. Supported values for the <var>output</var> argument are <code>ascii</code>, <code>html</code>, the default of <code>locale</code>, <code>man</code>, <code>markdown</code>, <code>pdf</code>, <code>ps</code>, <code>tree</code>, and <code>utf8</code>. <p>The special <code>-T</code> <code>lint</code> mode only parses the input and produces no output. It implies <code>-W</code> <code>all</code> and redirects parser messages, which usually appear on standard error output, to standard output.</p> </dd> 
<dt><code>-W</code> <var>level</var></dt> 
<dd>Specify the minimum message <var>level</var> to be reported on the standard error output and to affect the exit status. The <var>level</var> can be <code>base</code>, <code>style</code>, <code>warning</code>, <code>error</code>, or <code>unsupp</code>. The <code>base</code> level automatically derives the operating system from the contents of the <code>Os</code> macro, from the <code>-Ios</code> command line option, or from the uname(3) return value. The levels <code>openbsd</code> and <code>netbsd</code> are variants of <code>base</code> that bypass autodetection and request validation of base system conventions for a particular operating system. The level <code>all</code> is an alias for <code>base</code>. By default, <code>mandoc</code> is silent. See EXIT STATUS and DIAGNOSTICS for details. <p>The special option <code>-W</code> <code>stop</code> tells <code>mandoc</code> to exit after parsing a file that causes warnings or errors of at least the requested level. No formatted output will be produced from that file. If both a <var>level</var> and <code>stop</code> are requested, they can be joined with a comma, for example <code>-W</code> <code>error</code>,<code>stop</code>.</p> </dd> 
<dt><var>file</var></dt> 
<dd>Read from the given input file. If multiple files are specified, they are processed in the given order. If unspecified, <code>mandoc</code> reads from standard input.</dd>
</dl>
<p>The options <code>-fhklw</code> are also supported and are documented in <a href="/docs/linux/man/1-man/">man</a>(1). In <code>-f</code> and <code>-k</code> mode, <code>mandoc</code> also supports the options <code>-CMmOSs</code> described in the <a href="/docs/linux/man/1-apropos/">apropos</a>(1) manual. The options <code>-fkl</code> are mutually exclusive and override each other.</p> <h3>ASCII Output</h3>
<p>Use <code>-T</code> <code>ascii</code> to force text output in 7-bit ASCII character encoding documented in the <a href="/docs/linux/man/7-ascii/">ascii</a>(7) manual page, ignoring the <a href="/docs/linux/man/1-locale/">locale</a>(1) set in the environment.</p>
<p>Font styles are applied by using back-spaced encoding such that an underlined character ‘c’ is rendered as ‘_\[bs]c’, where ‘\[bs]’ is the back-space character number 8. Emboldened characters are rendered as ‘c\[bs]c’. This markup is typically converted to appropriate terminal sequences by the pager or <a href="/docs/linux/man/1-ul/">ul</a>(1). To remove the markup, pipe the output to <a href="/docs/linux/man/1-col/">col</a>(1) <code>-b</code> instead.</p>
<p>The special characters documented in mandoc_char(7) are rendered best-effort in an ASCII equivalent. In particular, opening and closing ‘single quotes’ are represented as characters number 0x60 and 0x27, respectively, which agrees with all ASCII standards from 1965 to the latest revision (2012) and which matches the traditional way in which <a href="/docs/linux/man/7-roff/">roff</a>(7) formatters represent single quotes in ASCII output. This correct ASCII rendering may look strange with modern Unicode-compatible fonts because contrary to ASCII, Unicode uses the code point U+0060 for the grave accent only, never for an opening quote.</p>
<p>The following <code>-O</code> arguments are accepted:</p>
<dl> 
<dt><code>indent</code>=<var>indent</var></dt> 
<dd>The left margin for normal text is set to <var>indent</var> blank characters instead of the default of five for <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and seven for <a href="/docs/linux/man/7-man/">man</a>(7). Increasing this is not recommended; it may result in degraded formatting, for example overfull lines or ugly line breaks. When output is to a pager on a terminal that is less than 66 columns wide, the default is reduced to three columns.</dd> 
<dt><code>mdoc</code></dt> 
<dd>Format <a href="/docs/linux/man/7-man/">man</a>(7) input files in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) output style. This prints the operating system name rather than the page title on the right side of the footer line, and it implies <code>-O</code> <code>indent</code>=5. One useful application is for checking that <code>-T</code> <code>man</code> output formats in the same way as the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) source it was generated from.</dd> 
<dt><code>tag</code>[=<var>term</var>]</dt> 
<dd>If the formatted manual page is opened in a pager, go to the definition of the <var>term</var> rather than showing the manual page from the beginning. If no <var>term</var> is specified, reuse the first command line argument that is not a <var>section</var> number. If that argument is in <a href="/docs/linux/man/1-apropos/">apropos</a>(1) <var>key</var>=<var>val</var> format, only the <var>val</var> is used rather than the argument as a whole. This is useful for commands like ‘<code>man -akO tag Ic=ulimit</code>’ to search for a keyword and jump right to its definition in the matching manual pages.</dd> 
<dt><code>width</code>=<var>width</var></dt> 
<dd>The output width is set to <var>width</var> instead of the default of 78. When output is to a pager on a terminal that is less than 79 columns wide, the default is reduced to one less than the terminal width. In any case, lines that are output in literal mode are never wrapped and may exceed the output width.</dd>
</dl> <h3>HTML Output</h3>
<p>Output produced by <code>-T</code> <code>html</code> conforms to HTML5 using optional self-closing tags. Default styles use only CSS1. Equations rendered from eqn(7) blocks use MathML.</p>
<p>The file /usr/share/misc/mandoc.css documents style-sheet classes available for customising output. If a style-sheet is not specified with <code>-O</code> <code>style</code>, <code>-T</code> <code>html</code> defaults to simple output (via an embedded style-sheet) readable in any graphical or text-based web browser.</p>
<p>Non-ASCII characters are rendered as hexadecimal Unicode character references.</p>
<p>The following <code>-O</code> arguments are accepted:</p>
<dl> 
<dt><code>fragment</code></dt> 
<dd>Omit the &lt;!DOCTYPE&gt; declaration and the &lt;html&gt;, &lt;head&gt;, and &lt;body&gt; elements and only emit the subtree below the &lt;body&gt; element. The <code>style</code> argument will be ignored. This is useful when embedding manual content within existing documents.</dd> 
<dt><code>includes</code>=<var>fmt</var></dt> 
<dd>The string <var>fmt</var>, for example, <var>../src/%I.html</var>, is used as a template for linked header files (usually via the <code>In</code> macro). Instances of ‘%I’ are replaced with the include filename. The default is not to present a hyperlink.</dd> 
<dt><code>man</code>=<var>fmt</var>[;<var>fmt</var>]</dt> 
<dd>The string <var>fmt</var>, for example, <var>../html%S/%N.%S.html</var>, is used as a template for linked manuals (usually via the <code>Xr</code> macro). Instances of ‘%N’ and ‘%S’ are replaced with the linked manual's name and section, respectively. If no section is included, section 1 is assumed. The default is not to present a hyperlink. If two formats are given and a file <var>%N.%S</var> exists in the current directory, the first format is used; otherwise, the second format is used.</dd> 
<dt><code>style</code>=<var>style.css</var></dt> 
<dd>The file <var>style.css</var> is used for an external style-sheet. This must be a valid absolute or relative URI.</dd> 
<dt><code>tag</code>[=<var>term</var>]</dt> 
<dd>Same syntax and semantics as for ASCII Output. This is implemented by passing a <code>file://</code> URI ending in a fragment identifier to the pager rather than passing merely a file name. When using this argument, use a pager supporting such URIs, for example <pre>MANPAGER='lynx -force_html' man -T html -O tag=MANPAGER man
MANPAGER='w3m -T text/html' man -T html -O tag=toc mandoc</pre> <p>Consequently, for HTML output, this argument does not work with <a href="/docs/linux/man/1-more/">more</a>(1) or <a href="/docs/linux/man/1-less/">less</a>(1). For example, ‘<code>MANPAGER=less man -T html -O tag=toc mandoc</code>’ does not work because <a href="/docs/linux/man/1-less/">less</a>(1) does not support <code>file://</code> URIs.</p> </dd> 
<dt><code>toc</code></dt> 
<dd>If an input file contains at least two non-standard sections, print a table of contents near the beginning of the output.</dd>
</dl> <h3>Locale Output</h3>
<p>By default, <code>mandoc</code> automatically selects UTF-8 or ASCII output according to the current <a href="/docs/linux/man/1-locale/">locale</a>(1). If any of the environment variables <code>LC_ALL</code>, <code>LC_CTYPE</code>, or <code>LANG</code> are set and the first one that is set selects the UTF-8 character encoding, it produces UTF-8 Output; otherwise, it falls back to ASCII Output. This output mode can also be selected explicitly with <code>-T</code> <code>locale</code>.</p> <h3>Man Output</h3>
<p>Use <code>-T</code> <code>man</code> to translate <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) input into <a href="/docs/linux/man/7-man/">man</a>(7) output format. This is useful for distributing manual sources to legacy systems lacking <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) formatters. Embedded eqn(7) and tbl(7) code is not supported.</p>
<p>If the input format of a file is <a href="/docs/linux/man/7-man/">man</a>(7), the input is copied to the output. The parser is also run, and as usual, the <code>-W</code> level controls which DIAGNOSTICS are displayed before copying the input to the output.</p> <h3>Markdown Output</h3>
<p>Use <code>-T</code> <code>markdown</code> to translate <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) input to the markdown format conforming to <a href="http://daringfireball.net/projects/markdown/syntax.text">John Gruber's 2004 specification</a>. The output also almost conforms to the <a href="http://commonmark.org/">CommonMark</a> specification.</p>
<p>The character set used for the markdown output is ASCII. Non-ASCII characters are encoded as HTML entities. Since that is not possible in literal font contexts, because these are rendered as code spans and code blocks in the markdown output, non-ASCII characters are transliterated to ASCII approximations in these contexts.</p>
<p>Markdown is a very weak markup language, so all semantic markup is lost, and even part of the presentational markup may be lost. Do not use this as an intermediate step in converting to HTML; instead, use <code>-T</code> <code>html</code> directly.</p>
<p>The <a href="/docs/linux/man/7-man/">man</a>(7), tbl(7), and eqn(7) input languages are not supported by <code>-T</code> <code>markdown</code> output mode.</p> <h3>PDF Output</h3>
<p>PDF-1.1 output may be generated by <code>-T</code> <code>pdf</code>. See PostScript Output for <code>-O</code> arguments and defaults.</p> <h3>PostScript Output</h3>
<p>PostScript &quot;Adobe-3.0&quot; Level-2 pages may be generated by <code>-T</code> <code>ps</code>. Output pages default to letter sized and are rendered in the Times font family, 11-point. Margins are calculated as 1/9 the page length and width. Line-height is 1.4m.</p>
<p>Special characters are rendered as in ASCII Output.</p>
<p>The following <code>-O</code> arguments are accepted:</p>
<dl> 
<dt><code>paper</code>=<var>name</var></dt> 
<dd>The paper size <var>name</var> may be one of <var>a3</var>, <var>a4</var>, <var>a5</var>, <var>legal</var>, or <var>letter</var>. You may also manually specify dimensions as <var>NNxNN</var>, width by height in millimetres. If an unknown value is encountered, <var>letter</var> is used.</dd>
</dl> <h3>UTF-8 Output</h3>
<p>Use <code>-T</code> <code>utf8</code> to force text output in UTF-8 multi-byte character encoding, ignoring the <a href="/docs/linux/man/1-locale/">locale</a>(1) settings in the environment. See ASCII Output regarding font styles and <code>-O</code> arguments.</p>
<p>On operating systems lacking locale or wide character support, and on those where the internal character representation is not UCS-4, <code>mandoc</code> always falls back to ASCII Output.</p> <h3>Syntax tree output</h3>
<p>Use <code>-T</code> <code>tree</code> to show a human readable representation of the syntax tree. It is useful for debugging the source code of manual pages. The exact format is subject to change, so don't write parsers for it.</p>
<p>The first paragraph shows meta data found in the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) prologue, on the <a href="/docs/linux/man/7-man/">man</a>(7) <code>TH</code> line, or the fallbacks used.</p>
<p>In the tree dump, each output line shows one syntax tree node. Child nodes are indented with respect to their parent node. The columns are:</p>

<ol> <li>For macro nodes, the macro name; for text and tbl(7) nodes, the content. There is a special format for eqn(7) nodes.</li> <li>Node type (text, elem, block, head, body, body-end, tail, tbl, eqn).</li> <li>Flags: <ul> <li>An opening parenthesis if the node is an opening delimiter.</li> <li>An asterisk if the node starts a new input line.</li> <li>The input line number (starting at one).</li> <li>A colon.</li> <li>The input column number (starting at one).</li> <li>A closing parenthesis if the node is a closing delimiter.</li> <li>A full stop if the node ends a sentence.</li> <li>BROKEN if the node is a block broken by another block.</li> <li>NOSRC if the node is not in the input file, but automatically generated from macros.</li> <li>NOPRT if the node is not supposed to generate output for any output format.</li> </ul> </li>
</ol>
<p>The following <code>-O</code> argument is accepted:</p>
<dl> 
<dt><code>noval</code></dt> 
<dd>Skip validation and show the unvalidated syntax tree. This can help to find out whether a given behaviour is caused by the parser or by the validator. Meta data is not available in this case.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>LC_CTYPE</code></dt> 
<dd>The character encoding <a href="/docs/linux/man/1-locale/">locale</a>(1). When Locale Output is selected, it decides whether to use ASCII or UTF-8 output format. It never affects the interpretation of input files.</dd> 
<dt><code>MANPAGER</code></dt> 
<dd>Any non-empty value of the environment variable <code>MANPAGER</code> is used instead of the standard pagination program, <a href="/docs/linux/man/1-less/">less</a>(1); see <a href="/docs/linux/man/1-man/">man</a>(1) for details. Only used if <code>-a</code> or <code>-l</code> is specified.</dd> 
<dt><code>PAGER</code></dt> 
<dd>Specifies the pagination program to use when <code>MANPAGER</code> is not defined. If neither PAGER nor MANPAGER is defined, <a href="/docs/linux/man/1-less/">less</a>(1) is used. Only used if <code>-a</code> or <code>-l</code> is specified.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mandoc</code> utility exits with one of the following values, controlled by the message <var>level</var> associated with the <code>-W</code> option:</p>

<dl> 
<dt>0</dt> 
<dd>No base system convention violations, style suggestions, warnings, or errors occurred, or those that did were ignored because they were lower than the requested <var>level</var>.</dd> 
<dt>1</dt> 
<dd>At least one base system convention violation or style suggestion occurred, but no warning or error, and <code>-W</code> <code>base</code> or <code>-W</code> <code>style</code> was specified.</dd> 
<dt>2</dt> 
<dd>At least one warning occurred, but no error, and <code>-W</code> <code>warning</code> or a lower <var>level</var> was requested.</dd> 
<dt>3</dt> 
<dd>At least one parsing error occurred, but no unsupported feature was encountered, and <code>-W</code> <code>error</code> or a lower <var>level</var> was requested.</dd> 
<dt>4</dt> 
<dd>At least one unsupported feature was encountered, and <code>-W</code> <code>unsupp</code> or a lower <var>level</var> was requested.</dd> 
<dt>5</dt> 
<dd>Invalid command line arguments were specified. No input files have been read.</dd> 
<dt>6</dt> 
<dd>An operating system error occurred, for example exhaustion of memory, file descriptors, or process table entries. Such errors may cause <code>mandoc</code> to exit at once, possibly in the middle of parsing or formatting a file.</dd>
</dl>
<p>Note that selecting <code>-T</code> <code>lint</code> output mode implies <code>-W</code> <code>all</code>.</p> <h2>EXAMPLES</h2>
<p>To page manuals to the terminal:</p>

<p><code>$ mandoc -l mandoc.1 man.1 apropos.1 makewhatis.8</code></p>
<p>To produce HTML manuals with /usr/share/misc/mandoc.css as the style-sheet:</p>

<p><code>$ mandoc -T html -O style=/usr/share/misc/mandoc.css mdoc.7 &gt; mdoc.7.html</code></p>
<p>To check over a large set of manuals:</p>

<p><code>$ mandoc -T lint `find /usr/src -name \*\.[1-9]`</code></p>
<p>To produce a series of PostScript manuals for A4 paper:</p>

<p><code>$ mandoc -T ps -O paper=a4 mdoc.7 man.7 &gt; manuals.ps</code></p>
<p>Convert a modern <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) manual to the older <a href="/docs/linux/man/7-man/">man</a>(7) format, for use on systems lacking an <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) parser:</p>

<p><code>$ mandoc -T man foo.mdoc &gt; foo.man</code></p> <h2>DIAGNOSTICS</h2>
<p>Messages displayed by <code>mandoc</code> follow this format:</p>
<p><code>mandoc</code>: <var>file</var>:<var>line</var>:<var>column</var>: <var>level</var>: <var>message</var>: <var>macro arguments</var> (<var>os</var>)</p>
<p>The first three fields identify the <var>file</var> name, <var>line</var> number, and <var>column</var> number of the input file where the message was triggered. The line and column numbers start at 1. Both are omitted for messages referring to an input file as a whole. All <var>level</var> and <var>message</var> strings are explained below. The name of the <var>macro</var> triggering the message and its <var>arguments</var> are omitted where meaningless. The <var>os</var> operating system specifier is omitted for messages that are relevant for all operating systems. Fatal messages about invalid command line arguments or operating system errors, for example when memory is exhausted, may also omit the <var>file</var> and <var>level</var> fields.</p>
<p>Message levels have the following meanings:</p>
<dl> 
<dt><code>syserr</code></dt> 
<dd>An operating system error occurred. There isn't necessarily anything wrong with the input files. Output may all the same be missing or incomplete.</dd> 
<dt><code>badarg</code></dt> 
<dd>Invalid command line arguments were specified. No input files have been read and no output is produced.</dd> 
<dt><code>unsupp</code></dt> 
<dd>An input file uses unsupported low-level <a href="/docs/linux/man/7-roff/">roff</a>(7) features. The output may be incomplete and/or misformatted, so using GNU troff instead of <code>mandoc</code> to process the file may be preferable.</dd> 
<dt><code>error</code></dt> 
<dd>Indicates a risk of information loss or severe misformatting, in most cases caused by serious syntax errors.</dd> 
<dt><code>warning</code></dt> 
<dd>Indicates a risk that the information shown or its formatting may mismatch the author's intent in minor ways. Additionally, syntax errors are classified at least as warnings, even if they do not usually cause misformatting.</dd> 
<dt><code>style</code></dt> 
<dd>An input file uses dubious or discouraged style. This is not a complaint about the syntax, and probably neither formatting nor portability are in danger. While great care is taken to avoid false positives on the higher message levels, the <code>style</code> level tries to reduce the probability that issues go unnoticed, so it may occasionally issue bogus suggestions. Please use your good judgement to decide whether any particular <code>style</code> suggestion really justifies a change to the input file.</dd> 
<dt><code>base</code></dt> 
<dd>A convention used in the base system of a specific operating system is not adhered to. These are not markup mistakes, and neither the quality of formatting nor portability are in danger. Messages of the <code>base</code> level are printed with the more intuitive <code>style</code> <var>level</var> tag.</dd>
</dl>
<p>Messages of the <code>base</code>, <code>style</code>, <code>warning</code>, <code>error</code>, and <code>unsupp</code> levels are hidden unless their level, or a lower level, is requested using a <code>-W</code> option or <code>-T</code> <code>lint</code> output mode.</p>
<p>As indicated below, all <code>base</code> and some <code>style</code> checks are only performed if a specific operating system name occurs in the arguments of the <code>-W</code> command line option, of the <code>Os</code> macro, of the <code>-Ios</code> command line option, or, if neither are present, in the return value of the uname(3) function.</p> <h3>Conventions for base system manuals</h3>
<dl> 
<dt><b>Mdocdate found</b></dt> 
<dd>(mdoc, NetBSD) The <code>Dd</code> macro uses CVS <code>Mdocdate</code> keyword substitution, which is not supported by the NetBSD base system. Consider using the conventional “Month dd, yyyy” format instead.</dd> 
<dt><b>Mdocdate missing</b></dt> 
<dd>(mdoc, OpenBSD) The <code>Dd</code> macro does not use CVS <code>Mdocdate</code> keyword substitution, but using it is conventionally expected in the OpenBSD base system.</dd> 
<dt><b>unknown architecture</b></dt> 
<dd>(mdoc, OpenBSD, NetBSD) The third argument of the <code>Dt</code> macro does not match any of the architectures this operating system is running on.</dd> 
<dt><b>operating system explicitly specified</b></dt> 
<dd>(mdoc, OpenBSD, NetBSD) The <code>Os</code> macro has an argument. In the base system, it is conventionally left blank.</dd> 
<dt><b>RCS id missing</b></dt> 
<dd>(OpenBSD, NetBSD) The manual page lacks the comment line with the RCS identifier generated by CVS <code>OpenBSD</code> or <code>NetBSD</code> keyword substitution as conventionally used in these operating systems.</dd>
</dl> <h3>Style suggestions</h3>
<dl> 
<dt><b>legacy <a href="/docs/linux/man/7-man/">man</a>(7) date format</b></dt> 
<dd>(mdoc) The <code>Dd</code> macro uses the legacy <a href="/docs/linux/man/7-man/">man</a>(7) date format “yyyy-dd-mm”. Consider using the conventional <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) date format “Month dd, yyyy” instead.</dd> 
<dt><b>normalizing date format to</b>: ...</dt> 
<dd>(mdoc, man) The <code>Dd</code> or <code>TH</code> macro provides an abbreviated month name or a day number with a leading zero. In the formatted output, the month name is written out in full and the leading zero is omitted.</dd> 
<dt><b>lower case character in document title</b></dt> 
<dd>(mdoc, man) The title is still used as given in the <code>Dt</code> or <code>TH</code> macro.</dd> 
<dt><b>duplicate RCS id</b></dt> 
<dd>A single manual page contains two copies of the RCS identifier for the same operating system. Consider deleting the later instance and moving the first one up to the top of the page.</dd> 
<dt><b>possible typo in section name</b></dt> 
<dd>(mdoc) Fuzzy string matching revealed that the argument of an <code>Sh</code> macro is similar, but not identical to a standard section name.</dd> 
<dt><b>unterminated quoted argument</b></dt> 
<dd>(roff) Macro arguments can be enclosed in double quote characters such that space characters and macro names contained in the quoted argument need not be escaped. The closing quote of the last argument of a macro can be omitted. However, omitting it is not recommended because it makes the code harder to read.</dd> 
<dt><b>useless macro</b></dt> 
<dd>(mdoc) A <code>Bt</code>, <code>Tn</code>, or <code>Ud</code> macro was found. Simply delete it: it serves no useful purpose.</dd> 
<dt><b>consider using OS macro</b></dt> 
<dd>(mdoc) A string was found in plain text or in a <code>Bx</code> macro that could be represented using <code>Ox</code>, <code>Nx</code>, <code>Fx</code>, or <code>Dx</code>.</dd> 
<dt><b>errnos out of order</b></dt> 
<dd>(mdoc, NetBSD) The <code>Er</code> items in a <code>Bl</code> list are not in alphabetical order.</dd> 
<dt><b>duplicate errno</b></dt> 
<dd>(mdoc, NetBSD) A <code>Bl</code> list contains two consecutive <code>It</code> entries describing the same <code>Er</code> number.</dd> 
<dt><b>referenced manual not found</b></dt> 
<dd>(mdoc) An <code>Xr</code> macro references a manual page that was not found. When running with <code>-W</code> <code>base</code>, the search is restricted to the base system, by default to /usr/share/man:/usr/X11R6/man. This path can be configured at compile time using the <code>MANPATH_BASE</code> preprocessor macro. When running with <code>-W</code> <code>style</code>, the search is done along the full search path as described in the <a href="/docs/linux/man/1-man/">man</a>(1) manual page, respecting the <code>-m</code> and <code>-M</code> command line options, the <code>MANPATH</code> environment variable, the man.conf(5) file and falling back to the default of /usr/share/man:/usr/X11R6/man:/usr/local/man, also configurable at compile time using the <code>MANPATH_DEFAULT</code> preprocessor macro.</dd> 
<dt><b>trailing delimiter</b></dt> 
<dd>(mdoc) The last argument of an <code>Ex</code>, <code>Fo</code>, <code>Nd</code>, <code>Nm</code>, <code>Os</code>, <code>Sh</code>, <code>Ss</code>, <code>St</code>, or <code>Sx</code> macro ends with a trailing delimiter. This is usually bad style and often indicates typos. Most likely, the delimiter can be removed.</dd> 
<dt><b>no blank before trailing delimiter</b></dt> 
<dd>(mdoc) The last argument of a macro that supports trailing delimiter arguments is longer than one byte and ends with a trailing delimiter. Consider inserting a blank such that the delimiter becomes a separate argument, thus moving it out of the scope of the macro.</dd> 
<dt><b>fill mode already enabled, skipping</b></dt> 
<dd>(man) A <code>fi</code> request occurs even though the document is still in fill mode, or already switched back to fill mode. It has no effect.</dd> 
<dt><b>fill mode already disabled, skipping</b></dt> 
<dd>(man) An <code>nf</code> request occurs even though the document already switched to no-fill mode and did not switch back to fill mode yet. It has no effect.</dd> 
<dt><b>input text line longer than 80 bytes</b></dt> 
<dd>Consider breaking the input text line at one of the blank characters before column 80.</dd> 
<dt><b>verbatim &quot;--&quot;, maybe consider using \(em</b></dt> 
<dd>(mdoc) Even though the ASCII output device renders an em-dash as &quot;--&quot;, that is not a good way to write it in an input file because it renders poorly on all other output devices.</dd> 
<dt><b>function name without markup</b></dt> 
<dd>(mdoc) A word followed by an empty pair of parentheses occurs on a text line. Consider using an <code>Fn</code> or <code>Xr</code> macro.</dd> 
<dt><b>whitespace at end of input line</b></dt> 
<dd>(mdoc, man, roff) Whitespace at the end of input lines is almost never semantically significant — but in the odd case where it might be, it is extremely confusing when reviewing and maintaining documents.</dd> 
<dt><b>bad comment style</b></dt> 
<dd>(roff) Comment lines start with a dot, a backslash, and a double-quote character. The <code>mandoc</code> utility treats the line as a comment line even without the backslash, but leaving out the backslash might not be portable.</dd>
</dl> <h3>Warnings related to the document prologue</h3>
<dl> 
<dt><b>missing manual title, using UNTITLED</b></dt> 
<dd>(mdoc) A <code>Dt</code> macro has no arguments, or there is no <code>Dt</code> macro before the first non-prologue macro.</dd> 
<dt><b>missing manual title, using &quot;&quot;</b></dt> 
<dd>(man) There is no <code>TH</code> macro, or it has no arguments.</dd> 
<dt><b>missing manual section, using &quot;&quot;</b></dt> 
<dd>(mdoc, man) A <code>Dt</code> or <code>TH</code> macro lacks the mandatory section argument.</dd> 
<dt><b>unknown manual section</b></dt> 
<dd>(mdoc) The section number in a <code>Dt</code> line is invalid, but still used.</dd> 
<dt><b>filename/section mismatch</b></dt> 
<dd>(mdoc, man) The name of the input file being processed is known and its file name extension starts with a non-zero digit, but the <code>Dt</code> or <code>TH</code> macro contains a <var>section</var> argument that starts with a different non-zero digit. The <var>section</var> argument is used as provided anyway. Consider checking whether the file name or the argument need a correction.</dd> 
<dt><b>missing date, using &quot;&quot;</b></dt> 
<dd>(mdoc, man) The document was parsed as <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and it has no <code>Dd</code> macro, or the <code>Dd</code> macro has no arguments or only empty arguments; or the document was parsed as <a href="/docs/linux/man/7-man/">man</a>(7) and it has no <code>TH</code> macro, or the <code>TH</code> macro has less than three arguments or its third argument is empty.</dd> 
<dt><b>cannot parse date, using it verbatim</b></dt> 
<dd>(mdoc, man) The date given in a <code>Dd</code> or <code>TH</code> macro does not follow the conventional format.</dd> 
<dt><b>date in the future, using it anyway</b></dt> 
<dd>(mdoc, man) The date given in a <code>Dd</code> or <code>TH</code> macro is more than a day ahead of the current system <a href="/docs/linux/man/3-time/">time</a>(3).</dd> 
<dt><b>missing Os macro, using &quot;&quot;</b></dt> 
<dd>(mdoc) The default or current system is not shown in this case.</dd> 
<dt><b>late prologue macro</b></dt> 
<dd>(mdoc) A <code>Dd</code> or <code>Os</code> macro occurs after some non-prologue macro, but still takes effect.</dd> 
<dt><b>prologue macros out of order</b></dt> 
<dd>(mdoc) The prologue macros are not given in the conventional order <code>Dd</code>, <code>Dt</code>, <code>Os</code>. All three macros are used even when given in another order.</dd>
</dl> <h3>Warnings regarding document structure</h3>
<dl> 
<dt><b>.so is fragile, better use <a href="/docs/linux/man/1-ln/">ln</a>(1)</b></dt> 
<dd>(roff) Including files only works when the parser program runs with the correct current working directory.</dd> 
<dt><b>no document body</b></dt> 
<dd>(mdoc, man) The document body contains neither text nor macros. An empty document is shown, consisting only of a header and a footer line.</dd> 
<dt><b>content before first section header</b></dt> 
<dd>(mdoc, man) Some macros or text precede the first <code>Sh</code> or <code>SH</code> section header. The offending macros and text are parsed and added to the top level of the syntax tree, outside any section block.</dd> 
<dt><b>first section is not NAME</b></dt> 
<dd>(mdoc) The argument of the first <code>Sh</code> macro is not ‘NAME’. This may confuse <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8) and <a href="/docs/linux/man/1-apropos/">apropos</a>(1).</dd> 
<dt><b>NAME section without Nm before Nd</b></dt> 
<dd>(mdoc) The NAME section does not contain any <code>Nm</code> child macro before the first <code>Nd</code> macro.</dd> 
<dt><b>NAME section without description</b></dt> 
<dd>(mdoc) The NAME section lacks the mandatory <code>Nd</code> child macro.</dd> 
<dt><b>description not at the end of NAME</b></dt> 
<dd>(mdoc) The NAME section does contain an <code>Nd</code> child macro, but other content follows it.</dd> 
<dt><b>bad NAME section content</b></dt> 
<dd>(mdoc) The NAME section contains plain text or macros other than <code>Nm</code> and <code>Nd</code>.</dd> 
<dt><b>missing comma before name</b></dt> 
<dd>(mdoc) The NAME section contains an <code>Nm</code> macro that is neither the first one nor preceded by a comma.</dd> 
<dt><b>missing description line, using &quot;&quot;</b></dt> 
<dd>(mdoc) The <code>Nd</code> macro lacks the required argument. The title line of the manual will end after the dash.</dd> 
<dt><b>description line outside NAME section</b></dt> 
<dd>(mdoc) An <code>Nd</code> macro appears outside the NAME section. The arguments are printed anyway and the following text is used for <a href="/docs/linux/man/1-apropos/">apropos</a>(1), but none of that behaviour is portable.</dd> 
<dt><b>sections out of conventional order</b></dt> 
<dd>(mdoc) A standard section occurs after another section it usually precedes. All section titles are used as given, and the order of sections is not changed.</dd> 
<dt><b>duplicate section title</b></dt> 
<dd>(mdoc) The same standard section title occurs more than once.</dd> 
<dt><b>unexpected section</b></dt> 
<dd>(mdoc) A standard section header occurs in a section of the manual where it normally isn't useful.</dd> 
<dt><b>cross reference to self</b></dt> 
<dd>(mdoc) An <code>Xr</code> macro refers to a name and section matching the section of the present manual page and a name mentioned in an <code>Nm</code> macro in the NAME or SYNOPSIS section, or in an <code>Fn</code> or <code>Fo</code> macro in the SYNOPSIS. Consider using <code>Nm</code> or <code>Fn</code> instead of <code>Xr</code>.</dd> 
<dt><b>unusual Xr order</b></dt> 
<dd>(mdoc) In the SEE ALSO section, an <code>Xr</code> macro with a lower section number follows one with a higher number, or two <code>Xr</code> macros referring to the same section are out of alphabetical order.</dd> 
<dt><b>unusual Xr punctuation</b></dt> 
<dd>(mdoc) In the SEE ALSO section, punctuation between two <code>Xr</code> macros differs from a single comma, or there is trailing punctuation after the last <code>Xr</code> macro.</dd> 
<dt><b>AUTHORS section without An macro</b></dt> 
<dd>(mdoc) An AUTHORS sections contains no <code>An</code> macros, or only empty ones. Probably, there are author names lacking markup.</dd>
</dl> <h3>Warnings related to macros and nesting</h3>
<dl> 
<dt><b>obsolete macro</b></dt> 
<dd>(mdoc) See the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) manual for replacements.</dd> 
<dt><b>macro neither callable nor escaped</b></dt> 
<dd>(mdoc) The name of a macro that is not callable appears on a macro line. It is printed verbatim. If the intention is to call it, move it to its own input line; otherwise, escape it by prepending ‘\&amp;’.</dd> 
<dt><b>skipping paragraph macro</b></dt> 
<dd>In <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) documents, this happens <ul> <li>at the beginning and end of sections and subsections</li> <li>right before non-compact lists and displays</li> <li>at the end of items in non-column, non-compact lists</li> <li>and for multiple consecutive paragraph macros.</li> </ul> In <a href="/docs/linux/man/7-man/">man</a>(7) documents, it happens <ul> <li>for empty <code>P</code>, <code>PP</code>, and <code>LP</code> macros</li> <li>for <code>IP</code> macros having neither head nor body arguments</li> <li>for <code>br</code> or <code>sp</code> right after <code>SH</code> or <code>SS</code></li> </ul> </dd> 
<dt><b>moving paragraph macro out of list</b></dt> 
<dd>(mdoc) A list item in a <code>Bl</code> list contains a trailing paragraph macro. The paragraph macro is moved after the end of the list.</dd> 
<dt><b>skipping no-space macro</b></dt> 
<dd>(mdoc) An input line begins with an <code>Ns</code> macro, or the next argument after an <code>Ns</code> macro is an isolated closing delimiter. The macro is ignored.</dd> 
<dt><b>blocks badly nested</b></dt> 
<dd>(mdoc) If two blocks intersect, one should completely contain the other. Otherwise, rendered output is likely to look strange in any output format, and rendering in SGML-based output formats is likely to be outright wrong because such languages do not support badly nested blocks at all. Typical examples of badly nested blocks are &quot;<code>Ao Bo Ac Bc</code>&quot; and &quot;<code>Ao Bq Ac</code>&quot;. In these examples, <code>Ac</code> breaks <code>Bo</code> and <code>Bq</code>, respectively.</dd> 
<dt><b>nested displays are not portable</b></dt> 
<dd>(mdoc) A <code>Bd</code>, <code>D1</code>, or <code>Dl</code> display occurs nested inside another <code>Bd</code> display. This works with <code>mandoc</code>, but fails with most other implementations.</dd> 
<dt><b>moving content out of list</b></dt> 
<dd>(mdoc) A <code>Bl</code> list block contains text or macros before the first <code>It</code> macro. The offending children are moved before the beginning of the list.</dd> 
<dt><b>first macro on line</b></dt> 
<dd>Inside a <code>Bl</code> <code>-column</code> list, a <code>Ta</code> macro occurs as the first macro on a line, which is not portable.</dd> 
<dt><b>line scope broken</b></dt> 
<dd>(man) While parsing the next-line scope of the previous macro, another macro is found that prematurely terminates the previous one. The previous, interrupted macro is deleted from the parse tree.</dd>
</dl> <h3>Warnings related to missing arguments</h3>
<dl> 
<dt><b>skipping empty request</b></dt> 
<dd>(roff, eqn) The macro name is missing from a macro definition request, or an eqn(7) control statement or operation keyword lacks its required argument.</dd> 
<dt><b>conditional request controls empty scope</b></dt> 
<dd>(roff) A conditional request is only useful if any of the following follows it on the same logical input line: <ul> <li>The ‘\{’ keyword to open a multi-line scope.</li> <li>A request or macro or some text, resulting in a single-line scope.</li> <li>The immediate end of the logical line without any intervening whitespace, resulting in next-line scope.</li> </ul> Here, a conditional request is followed by trailing whitespace only, and there is no other content on its logical input line. Note that it doesn't matter whether the logical input line is split across multiple physical input lines using ‘\’ line continuation characters. This is one of the rare cases where trailing whitespace is syntactically significant. The conditional request controls a scope containing whitespace only, so it is unlikely to have a significant effect, except that it may control a following <code>el</code> clause.</dd> 
<dt><b>skipping empty macro</b></dt> 
<dd>(mdoc) The indicated macro has no arguments and hence no effect.</dd> 
<dt><b>empty block</b></dt> 
<dd>(mdoc, man) A <code>Bd</code>, <code>Bk</code>, <code>Bl</code>, <code>D1</code>, <code>Dl</code>, <code>MT</code>, <code>RS</code>, or <code>UR</code> block contains nothing in its body and will produce no output.</dd> 
<dt><b>empty argument, using 0n</b></dt> 
<dd>(mdoc) The required width is missing after <code>Bd</code> or <code>Bl</code> <code>-offset</code> or <code>-width</code>.</dd> 
<dt><b>missing display type, using -ragged</b></dt> 
<dd>(mdoc) The <code>Bd</code> macro is invoked without the required display type.</dd> 
<dt><b>list type is not the first argument</b></dt> 
<dd>(mdoc) In a <code>Bl</code> macro, at least one other argument precedes the type argument. The <code>mandoc</code> utility copes with any argument order, but some other <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) implementations do not.</dd> 
<dt><b>missing -width in -tag list, using 8n</b></dt> 
<dd>(mdoc) Every <code>Bl</code> macro having the <code>-tag</code> argument requires <code>-width</code>, too.</dd> 
<dt><b>missing utility name, using &quot;&quot;</b></dt> 
<dd>(mdoc) The <code>Ex</code> <code>-std</code> macro is called without an argument before <code>Nm</code> has first been called with an argument.</dd> 
<dt><b>missing function name, using &quot;&quot;</b></dt> 
<dd>(mdoc) The <code>Fo</code> macro is called without an argument. No function name is printed.</dd> 
<dt><b>empty head in list item</b></dt> 
<dd>(mdoc) In a <code>Bl</code> <code>-diag</code>, <code>-hang</code>, <code>-inset</code>, <code>-ohang</code>, or <code>-tag</code> list, an <code>It</code> macro lacks the required argument. The item head is left empty.</dd> 
<dt><b>empty list item</b></dt> 
<dd>(mdoc) In a <code>Bl</code> <code>-bullet</code>, <code>-dash</code>, <code>-enum</code>, or <code>-hyphen</code> list, an <code>It</code> block is empty. An empty list item is shown.</dd> 
<dt><b>missing argument, using next line</b></dt> 
<dd>(mdoc) An <code>It</code> macro in a <code>Bd</code> <code>-column</code> list has no arguments. While <code>mandoc</code> uses the text or macros of the following line, if any, for the cell, other formatters may misformat the list.</dd> 
<dt><b>missing font type, using \fR</b></dt> 
<dd>(mdoc) A <code>Bf</code> macro has no argument. It switches to the default font.</dd> 
<dt><b>unknown font type, using \fR</b></dt> 
<dd>(mdoc) The <code>Bf</code> argument is invalid. The default font is used instead.</dd> 
<dt><b>nothing follows prefix</b></dt> 
<dd>(mdoc) A <code>Pf</code> macro has no argument, or only one argument and no macro follows on the same input line. This defeats its purpose; in particular, spacing is not suppressed before the text or macros following on the next input line.</dd> 
<dt><b>empty reference block</b></dt> 
<dd>(mdoc) An <code>Rs</code> macro is immediately followed by an <code>Re</code> macro on the next input line. Such an empty block does not produce any output.</dd> 
<dt><b>missing section argument</b></dt> 
<dd>(mdoc) An <code>Xr</code> macro lacks its second, section number argument. The first argument, i.e. the name, is printed, but without subsequent parentheses.</dd> 
<dt><b>missing -std argument, adding it</b></dt> 
<dd>(mdoc) An <code>Ex</code> or <code>Rv</code> macro lacks the required <code>-std</code> argument. The <code>mandoc</code> utility assumes <code>-std</code> even when it is not specified, but other implementations may not.</dd> 
<dt><b>missing option string, using &quot;&quot;</b></dt> 
<dd>(man) The <code>OP</code> macro is invoked without any argument. An empty pair of square brackets is shown.</dd> 
<dt><b>missing resource identifier, using &quot;&quot;</b></dt> 
<dd>(man) The <code>MT</code> or <code>UR</code> macro is invoked without any argument. An empty pair of angle brackets is shown.</dd> 
<dt><b>missing eqn box, using &quot;&quot;</b></dt> 
<dd>(eqn) A diacritic mark or a binary operator is found, but there is nothing to the left of it. An empty box is inserted.</dd>
</dl> <h3>Warnings related to bad macro arguments</h3>
<dl> 
<dt><b>duplicate argument</b></dt> 
<dd>(mdoc) A <code>Bd</code> or <code>Bl</code> macro has more than one <code>-compact</code>, more than one <code>-offset</code>, or more than one <code>-width</code> argument. All but the last instances of these arguments are ignored.</dd> 
<dt><b>skipping duplicate argument</b></dt> 
<dd>(mdoc) An <code>An</code> macro has more than one <code>-split</code> or <code>-nosplit</code> argument. All but the first of these arguments are ignored.</dd> 
<dt><b>skipping duplicate display type</b></dt> 
<dd>(mdoc) A <code>Bd</code> macro has more than one type argument; the first one is used.</dd> 
<dt><b>skipping duplicate list type</b></dt> 
<dd>(mdoc) A <code>Bl</code> macro has more than one type argument; the first one is used.</dd> 
<dt><b>skipping -width argument</b></dt> 
<dd>(mdoc) A <code>Bl</code> <code>-column</code>, <code>-diag</code>, <code>-ohang</code>, <code>-inset</code>, or <code>-item</code> list has a <code>-width</code> argument. That has no effect.</dd> 
<dt><b>wrong number of cells</b></dt> 
<dd>In a line of a <code>Bl</code> <code>-column</code> list, the number of tabs or <code>Ta</code> macros is less than the number expected from the list header line or exceeds the expected number by more than one. Missing cells remain empty, and all cells exceeding the number of columns are joined into one single cell.</dd> 
<dt><b>unknown AT&amp;T UNIX version</b></dt> 
<dd>(mdoc) An <code>At</code> macro has an invalid argument. It is used verbatim, with &quot;AT&amp;T UNIX &quot; prefixed to it.</dd> 
<dt><b>comma in function argument</b></dt> 
<dd>(mdoc) An argument of an <code>Fa</code> or <code>Fn</code> macro contains a comma; it should probably be split into two arguments.</dd> 
<dt><b>parenthesis in function name</b></dt> 
<dd>(mdoc) The first argument of an <code>Fc</code> or <code>Fn</code> macro contains an opening or closing parenthesis; that's probably wrong, parentheses are added automatically.</dd> 
<dt><b>unknown library name</b></dt> 
<dd>(mdoc, not on OpenBSD) An <code>Lb</code> macro has an unknown name argument and will be rendered as &quot;library “<var>name</var>”&quot;.</dd> 
<dt><b>invalid content in Rs block</b></dt> 
<dd>(mdoc) An <code>Rs</code> block contains plain text or non-% macros. The bogus content is left in the syntax tree. Formatting may be poor.</dd> 
<dt><b>invalid Boolean argument</b></dt> 
<dd>(mdoc) An <code>Sm</code> macro has an argument other than <code>on</code> or <code>off</code>. The invalid argument is moved out of the macro, which leaves the macro empty, causing it to toggle the spacing mode.</dd> 
<dt><b>argument contains two font escapes</b></dt> 
<dd>(roff) The second argument of a <code>char</code> request contains more than one font escape sequence. A wrong font may remain active after using the character.</dd> 
<dt><b>unknown font, skipping request</b></dt> 
<dd>(man, tbl) A <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>ft</code> request or a tbl(7) <code>f</code> layout modifier has an unknown <var>font</var> argument.</dd> 
<dt><b>odd number of characters in request</b></dt> 
<dd>(roff) A <code>tr</code> request contains an odd number of characters. The last character is mapped to the blank character.</dd>
</dl> <h3>Warnings related to plain text</h3>
<dl> 
<dt><b>blank line in fill mode, using .sp</b></dt> 
<dd>(mdoc) The meaning of blank input lines is only well-defined in non-fill mode: In fill mode, line breaks of text input lines are not supposed to be significant. However, for compatibility with groff, blank lines in fill mode are formatted like <code>sp</code> requests. To request a paragraph break, use <code>Pp</code> instead of a blank line.</dd> 
<dt><b>tab in filled text</b></dt> 
<dd>(mdoc, man) The meaning of tab characters is only well-defined in non-fill mode: In fill mode, whitespace is not supposed to be significant on text input lines. As an implementation dependent choice, tab characters on text lines are passed through to the formatters in any case. Given that the text before the tab character will be filled, it is hard to predict which tab stop position the tab will advance to.</dd> 
<dt><b>new sentence, new line</b></dt> 
<dd>(mdoc) A new sentence starts in the middle of a text line. Start it on a new input line to help formatters produce correct spacing.</dd> 
<dt><b>invalid escape sequence</b></dt> 
<dd>(roff) An escape sequence has an invalid opening argument delimiter, lacks the closing argument delimiter, the argument is of an invalid form, or it is a character escape sequence with an invalid name. If the argument is incomplete, <code>\*</code> and <code>\n</code> expand to an empty string, <code>\B</code> to the digit ‘0’, and <code>\w</code> to the length of the incomplete argument. All other invalid escape sequences are ignored.</dd> 
<dt><b>undefined escape, printing literally</b></dt> 
<dd>(roff) In an escape sequence, the first character right after the leading backslash is invalid. That character is printed literally, which is equivalent to ignoring the backslash.</dd> 
<dt><b>undefined string, using &quot;&quot;</b></dt> 
<dd>(roff) If a string is used without being defined before, its value is implicitly set to the empty string. However, defining strings explicitly before use keeps the code more readable.</dd>
</dl> <h3>Warnings related to tables</h3>
<dl> 
<dt><b>tbl line starts with span</b></dt> 
<dd>(tbl) The first cell in a table layout line is a horizontal span (‘<code>s</code>’). Data provided for this cell is ignored, and nothing is printed in the cell.</dd> 
<dt><b>tbl column starts with span</b></dt> 
<dd>(tbl) The first line of a table layout specification requests a vertical span (‘<code>^</code>’). Data provided for this cell is ignored, and nothing is printed in the cell.</dd> 
<dt><b>skipping vertical bar in tbl layout</b></dt> 
<dd>(tbl) A table layout specification contains more than two consecutive vertical bars. A double bar is printed, all additional bars are discarded.</dd>
</dl> <h3>Errors related to tables</h3>
<dl> 
<dt><b>non-alphabetic character in tbl options</b></dt> 
<dd>(tbl) The table options line contains a character other than a letter, blank, or comma where the beginning of an option name is expected. The character is ignored.</dd> 
<dt><b>skipping unknown tbl option</b></dt> 
<dd>(tbl) The table options line contains a string of letters that does not match any known option name. The word is ignored.</dd> 
<dt><b>missing tbl option argument</b></dt> 
<dd>(tbl) A table option that requires an argument is not followed by an opening parenthesis, or the opening parenthesis is immediately followed by a closing parenthesis. The option is ignored.</dd> 
<dt><b>wrong tbl option argument size</b></dt> 
<dd>(tbl) A table option argument contains an invalid number of characters. Both the option and the argument are ignored.</dd> 
<dt><b>empty tbl layout</b></dt> 
<dd>(tbl) A table layout specification is completely empty, specifying zero lines and zero columns. As a fallback, a single left-justified column is used.</dd> 
<dt><b>invalid character in tbl layout</b></dt> 
<dd>(tbl) A table layout specification contains a character that can neither be interpreted as a layout key character nor as a layout modifier, or a modifier precedes the first key. The invalid character is discarded.</dd> 
<dt><b>unmatched parenthesis in tbl layout</b></dt> 
<dd>(tbl) A table layout specification contains an opening parenthesis, but no matching closing parenthesis. The rest of the input line, starting from the parenthesis, has no effect.</dd> 
<dt><b>ignoring excessive spacing in tbl layout</b></dt> 
<dd>(tbl) A spacing modifier in a table layout is unreasonably large. The default spacing of 3n is used instead.</dd> 
<dt><b>tbl without any data cells</b></dt> 
<dd>(tbl) A table does not contain any data cells. It will probably produce no output.</dd> 
<dt><b>ignoring data in spanned tbl cell</b></dt> 
<dd>(tbl) A table cell is marked as a horizontal span (‘<code>s</code>’) or vertical span (‘<code>^</code>’) in the table layout, but it contains data. The data is ignored.</dd> 
<dt><b>ignoring extra tbl data cells</b></dt> 
<dd>(tbl) A data line contains more cells than the corresponding layout line. The data in the extra cells is ignored.</dd> 
<dt><b>data block open at end of tbl</b></dt> 
<dd>(tbl) A data block is opened with <code>T{</code>, but never closed with a matching <code>T}</code>. The remaining data lines of the table are all put into one cell, and any remaining cells stay empty.</dd>
</dl> <h3>Errors related to roff, mdoc, and man code</h3>
<dl> 
<dt><b>duplicate prologue macro</b></dt> 
<dd>(mdoc) One of the prologue macros occurs more than once. The last instance overrides all previous ones.</dd> 
<dt><b>skipping late title macro</b></dt> 
<dd>(mdoc) The <code>Dt</code> macro appears after the first non-prologue macro. Traditional formatters cannot handle this because they write the page header before parsing the document body. Even though this technical restriction does not apply to <code>mandoc</code>, traditional semantics is preserved. The late macro is discarded including its arguments.</dd> 
<dt><b>input stack limit exceeded, infinite loop?</b></dt> 
<dd>(roff) Explicit recursion limits are implemented for the following features, in order to prevent infinite loops: <ul> <li>expansion of nested escape sequences including expansion of strings and number registers,</li> <li>expansion of nested user-defined macros,</li> <li>and <code>so</code> file inclusion.</li> </ul> When a limit is hit, the output is incorrect, typically losing some content, but the parser can continue.</dd> 
<dt><b>skipping bad character</b></dt> 
<dd>(mdoc, man, roff) The input file contains a byte that is not a printable <a href="/docs/linux/man/7-ascii/">ascii</a>(7) character. The message mentions the character number. The offending byte is replaced with a question mark (‘?’). Consider editing the input file to replace the byte with an ASCII transliteration of the intended character.</dd> 
<dt><b>skipping unknown macro</b></dt> 
<dd>(mdoc, man, roff) The first identifier on a request or macro line is neither recognized as a <a href="/docs/linux/man/7-roff/">roff</a>(7) request, nor as a user-defined macro, nor, respectively, as an <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) or <a href="/docs/linux/man/7-man/">man</a>(7) macro. It may be mistyped or unsupported. The request or macro is discarded including its arguments.</dd> 
<dt><b>skipping request outside macro</b></dt> 
<dd>(roff) A <code>shift</code> or <code>return</code> request occurs outside any macro definition and has no effect.</dd> 
<dt><b>skipping insecure request</b></dt> 
<dd>(roff) An input file attempted to run a shell command or to read or write an external file. Such attempts are denied for security reasons.</dd> 
<dt><b>skipping item outside list</b></dt> 
<dd>(mdoc, eqn) An <code>It</code> macro occurs outside any <code>Bl</code> list, or an eqn(7) <code>above</code> delimiter occurs outside any pile. It is discarded including its arguments.</dd> 
<dt><b>skipping column outside column list</b></dt> 
<dd>(mdoc) A <code>Ta</code> macro occurs outside any <code>Bl</code> <code>-column</code> block. It is discarded including its arguments.</dd> 
<dt><b>skipping end of block that is not open</b></dt> 
<dd>(mdoc, man, eqn, tbl, roff) Various syntax elements can only be used to explicitly close blocks that have previously been opened. An <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) block closing macro, a <a href="/docs/linux/man/7-man/">man</a>(7) <code>ME</code>, <code>RE</code> or <code>UE</code> macro, an eqn(7) right delimiter or closing brace, or the end of an equation, table, or <a href="/docs/linux/man/7-roff/">roff</a>(7) conditional request is encountered but no matching block is open. The offending request or macro is discarded.</dd> 
<dt><b>fewer RS blocks open, skipping</b></dt> 
<dd>(man) The <code>RE</code> macro is invoked with an argument, but less than the specified number of <code>RS</code> blocks is open. The <code>RE</code> macro is discarded.</dd> 
<dt><b>inserting missing end of block</b></dt> 
<dd>(mdoc, tbl) Various <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) macros as well as tables require explicit closing by dedicated macros. A block that doesn't support bad nesting ends before all of its children are properly closed. The open child nodes are closed implicitly.</dd> 
<dt><b>appending missing end of block</b></dt> 
<dd>(mdoc, man, eqn, tbl, roff) At the end of the document, an explicit <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) block, a <a href="/docs/linux/man/7-man/">man</a>(7) next-line scope or <code>MT</code>, <code>RS</code> or <code>UR</code> block, an equation, table, or <a href="/docs/linux/man/7-roff/">roff</a>(7) conditional or ignore block is still open. The open block is closed implicitly.</dd> 
<dt><b>escaped character not allowed in a name</b></dt> 
<dd>(roff) Macro, string and register identifiers consist of printable, non-whitespace ASCII characters. Escape sequences and characters and strings expressed in terms of them cannot form part of a name. The first argument of an <code>am</code>, <code>as</code>, <code>de</code>, <code>ds</code>, <code>nr</code>, or <code>rr</code> request, or any argument of an <code>rm</code> request, or the name of a request or user defined macro being called, is terminated by an escape sequence. In the cases of <code>as</code>, <code>ds</code>, and <code>nr</code>, the request has no effect at all. In the cases of <code>am</code>, <code>de</code>, <code>rr</code>, and <code>rm</code>, what was parsed up to this point is used as the arguments to the request, and the rest of the input line is discarded including the escape sequence. When parsing for a request or a user-defined macro name to be called, only the escape sequence is discarded. The characters preceding it are used as the request or macro name, the characters following it are used as the arguments to the request or macro.</dd> 
<dt><b>using macro argument outside macro</b></dt> 
<dd>(roff) The escape sequence \$ occurs outside any macro definition and expands to the empty string.</dd> 
<dt><b>argument number is not numeric</b></dt> 
<dd>(roff) The argument of the escape sequence \$ is not a digit; the escape sequence expands to the empty string.</dd> 
<dt><b>NOT IMPLEMENTED: Bd -file</b></dt> 
<dd>(mdoc) For security reasons, the <code>Bd</code> macro does not support the <code>-file</code> argument. By requesting the inclusion of a sensitive file, a malicious document might otherwise trick a privileged user into inadvertently displaying the file on the screen, revealing the file content to bystanders. The argument is ignored including the file name following it.</dd> 
<dt><b>skipping display without arguments</b></dt> 
<dd>(mdoc) A <code>Bd</code> block macro does not have any arguments. The block is discarded, and the block content is displayed in whatever mode was active before the block.</dd> 
<dt><b>missing list type, using -item</b></dt> 
<dd>(mdoc) A <code>Bl</code> macro fails to specify the list type.</dd> 
<dt><b>argument is not numeric, using 1</b></dt> 
<dd>(roff) The argument of a <code>ce</code> request is not a number.</dd> 
<dt><b>argument is not a character</b></dt> 
<dd>(roff) The first argument of a <code>char</code> request is neither a single ASCII character nor a single character escape sequence. The request is ignored including all its arguments.</dd> 
<dt><b>missing manual name, using &quot;&quot;</b></dt> 
<dd>(mdoc) The first call to <code>Nm</code>, or any call in the NAME section, lacks the required argument.</dd> 
<dt><b>uname(3) system call failed, using UNKNOWN</b></dt> 
<dd>(mdoc) The <code>Os</code> macro is called without arguments, and the uname(3) system call failed. As a workaround, <code>mandoc</code> can be compiled with <code>-D</code><code>OSNAME=&quot;\&quot;</code><var>string</var><code>\&quot;&quot;</code>.</dd> 
<dt><b>unknown standard specifier</b></dt> 
<dd>(mdoc) An <code>St</code> macro has an unknown argument and is discarded.</dd> 
<dt><b>skipping request without numeric argument</b></dt> 
<dd>(roff, eqn) An <code>it</code> request or an eqn(7) <code>size</code> or <code>gsize</code> statement has a non-numeric or negative argument or no argument at all. The invalid request or statement is ignored.</dd> 
<dt><b>excessive shift</b></dt> 
<dd>(roff) The argument of a <code>shift</code> request is larger than the number of arguments of the macro that is currently being executed. All macro arguments are deleted and \n(.$ is set to zero.</dd> 
<dt><b>NOT IMPLEMENTED: .so with absolute path or &quot;..&quot;</b></dt> 
<dd>(roff) For security reasons, <code>mandoc</code> allows <code>so</code> file inclusion requests only with relative paths and only without ascending to any parent directory. By requesting the inclusion of a sensitive file, a malicious document might otherwise trick a privileged user into inadvertently displaying the file on the screen, revealing the file content to bystanders. <code>mandoc</code> only shows the path as it appears behind <code>so</code>.</dd> 
<dt><b>.so request failed</b></dt> 
<dd>(roff) Servicing a <code>so</code> request requires reading an external file, but the file could not be opened. <code>mandoc</code> only shows the path as it appears behind <code>so</code>.</dd> 
<dt><b>skipping all arguments</b></dt> 
<dd>(mdoc, man, eqn, roff) An <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) <code>Bt</code>, <code>Ed</code>, <code>Ef</code>, <code>Ek</code>, <code>El</code>, <code>Lp</code>, <code>Pp</code>, <code>Re</code>, <code>Rs</code>, or <code>Ud</code> macro, an <code>It</code> macro in a list that don't support item heads, a <a href="/docs/linux/man/7-man/">man</a>(7) <code>LP</code>, <code>P</code>, or <code>PP</code> macro, an eqn(7) <code>EQ</code> or <code>EN</code> macro, or a <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>br</code>, <code>fi</code>, or <code>nf</code> request or ‘..’ block closing request is invoked with at least one argument. All arguments are ignored.</dd> 
<dt><b>skipping excess arguments</b></dt> 
<dd>(mdoc, man, roff) A macro or request is invoked with too many arguments: <ul> <li><code>Fo</code>, <code>MT</code>, <code>PD</code>, <code>RS</code>, <code>UR</code>, <code>ft</code>, or <code>sp</code> with more than one argument</li> <li><code>An</code> with another argument after <code>-split</code> or <code>-nosplit</code></li> <li><code>RE</code> with more than one argument or with a non-integer argument</li> <li><code>OP</code> or a request of the <code>de</code> family with more than two arguments</li> <li><code>Dt</code> with more than three arguments</li> <li><code>TH</code> with more than five arguments</li> <li><code>Bd</code>, <code>Bk</code>, or <code>Bl</code> with invalid arguments</li> </ul> The excess arguments are ignored.</dd>
</dl> <h3>Unsupported features</h3>
<dl> 
<dt><b>input too large</b></dt> 
<dd>(mdoc, man) Currently, <code>mandoc</code> cannot handle input files larger than its arbitrary size limit of 2^31 bytes (2 Gigabytes). Since useful manuals are always small, this is not a problem in practice. Parsing is aborted as soon as the condition is detected.</dd> 
<dt><b>unsupported control character</b></dt> 
<dd>(roff) An ASCII control character supported by other <a href="/docs/linux/man/7-roff/">roff</a>(7) implementations but not by <code>mandoc</code> was found in an input file. It is replaced by a question mark.</dd> 
<dt><b>unsupported escape sequence</b></dt> 
<dd>(roff) An input file contains an escape sequence supported by GNU troff or Heirloom troff but not by <code>mandoc</code>, and it is likely that this will cause information loss or considerable misformatting.</dd> 
<dt><b>unsupported roff request</b></dt> 
<dd>(roff) An input file contains a <a href="/docs/linux/man/7-roff/">roff</a>(7) request supported by GNU troff or Heirloom troff but not by <code>mandoc</code>, and it is likely that this will cause information loss or considerable misformatting.</dd> 
<dt><b>eqn delim option in tbl</b></dt> 
<dd>(eqn, tbl) The options line of a table defines equation delimiters. Any equation source code contained in the table will be printed unformatted.</dd> 
<dt><b>unsupported table layout modifier</b></dt> 
<dd>(tbl) A table layout specification contains an ‘<code>m</code>’ modifier. The modifier is discarded.</dd> 
<dt><b>ignoring macro in table</b></dt> 
<dd>(tbl, mdoc, man) A table contains an invocation of an <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) or <a href="/docs/linux/man/7-man/">man</a>(7) macro or of an undefined macro. The macro is ignored, and its arguments are handled as if they were a text line.</dd> 
<dt><b>skipping tbl in -Tman mode</b></dt> 
<dd>(mdoc, tbl) An input file contains the <code>TS</code> macro. This message is only generated in <code>-T</code> <code>man</code> output mode, where tbl(7) input is not supported.</dd> 
<dt><b>skipping eqn in -Tman mode</b></dt> 
<dd>(mdoc, eqn) An input file contains the <code>EQ</code> macro. This message is only generated in <code>-T</code> <code>man</code> output mode, where eqn(7) input is not supported.</dd>
</dl> <h3>Bad command line arguments</h3>
<dl> 
<dt><b>bad command line argument</b></dt> 
<dd>The argument following one of the <code>-IKMmOTW</code> command line options is invalid, or a <var>file</var> given as a command line argument cannot be opened.</dd> 
<dt><b>duplicate command line argument</b></dt> 
<dd>The <code>-I</code> command line option was specified twice.</dd> 
<dt><b>option has a superfluous value</b></dt> 
<dd>An argument to the <code>-O</code> option has a value but does not accept one.</dd> 
<dt><b>missing option value</b></dt> 
<dd>An argument to the <code>-O</code> option has no argument but requires one.</dd> 
<dt><b>bad option value</b></dt> 
<dd>An argument to the <code>-O</code> <code>indent</code> or <code>width</code> option has an invalid value.</dd> 
<dt><b>duplicate option value</b></dt> 
<dd>The same <code>-O</code> option is specified more than once.</dd> 
<dt><b>no such tag</b></dt> 
<dd>The <code>-O</code> <code>tag</code> option was specified but the tag was not found in any of the displayed manual pages.</dd> 
<dt><b>-Tmarkdown unsupported for <a href="/docs/linux/man/7-man/">man</a>(7) input</b></dt> 
<dd>(man) The <code>-T</code> <code>markdown</code> option was specified but an input file uses the <a href="/docs/linux/man/7-man/">man</a>(7) language. No output is produced for that input file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apropos/">apropos</a>(1), <a href="/docs/linux/man/1-man/">man</a>(1), eqn(7), <a href="/docs/linux/man/7-man/">man</a>(7), mandoc_char(7), <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7), <a href="/docs/linux/man/7-roff/">roff</a>(7), tbl(7)</p> <h2>HISTORY</h2>
<p>The <code>mandoc</code> utility first appeared in OpenBSD 4.8. The option <code>-I</code> appeared in OpenBSD 5.2, and <code>-aCcfhKklMSsw</code> in OpenBSD 5.7.</p> <h2>AUTHORS</h2>
<p>The <code>mandoc</code> utility was written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt; and is maintained by Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;.</p>
