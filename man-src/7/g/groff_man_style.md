---
title: "groff_man_style(7)"
name: "groff_man_style"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff_man_style/"
description: "groff_man_style – GNU roff man page tutorial and style guide"
---

<p>groff_man_style - GNU <i>roff</i> man page tutorial and style guide</p> <h2>Synopsis</h2>
<table> <tr> <td><code>groff -man</code></td> <td>[<i>option </i>...] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>groff -m man</code></td> <td>[<i>option </i>...] [<i>file </i>...]</td> </tr>
</table><h2>Description</h2>
<p>The GNU implementation of the <i>man</i> macro package is part of the <i>groff</i> document formatting system. It is used to compose manual pages (“man pages”) like the one you are reading. This document presents the macros thematically; for those needing only a quick reference, the following table lists them alphabetically, with references to appropriate subsections below. Experienced <i>man</i> authors may prefer <i><a href="/docs/linux/man/7-groff_man/">groff_man</a></i>(7).</p>
 <table> <tr style="border-bottom-style: solid;"> <td>Macro</td> <td>Meaning</td> <td>Subsection</td> </tr> <tr> <td><b>.B</b></td> <td>Bold</td> <td>Font style macros</td> </tr> <tr> <td><b>.BI</b></td> <td>Bold, italic alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.BR</b></td> <td>Bold, roman alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.EE</b></td> <td>Example end</td> <td>Document structure macros</td> </tr> <tr> <td><b>.EX</b></td> <td>Example begin</td> <td>Document structure macros</td> </tr> <tr> <td><b>.HP</b></td> <td>Begin hanging paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.I</b></td> <td>Italic</td> <td>Font style macros</td> </tr> <tr> <td><b>.IB</b></td> <td>Italic, bold alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.IP</b></td> <td>Indented paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.IR</b></td> <td>Italic, roman alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.LP</b></td> <td>Begin paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.ME</b></td> <td>Mail-to end</td> <td>Hyperlink macros</td> </tr> <tr> <td><b>.MR</b></td> <td>Man page cross reference</td> <td>Hyperlink macros</td> </tr> <tr> <td><b>.MT</b></td> <td>Mail-to start</td> <td>Hyperlink macros</td> </tr> <tr> <td><b>.P</b></td> <td>Begin paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.PP</b></td> <td>Begin paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.RB</b></td> <td>Roman, bold alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.RE</b></td> <td>Relative inset end</td> <td>Document structure macros</td> </tr> <tr> <td><b>.RI</b></td> <td>Roman, italic alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.RS</b></td> <td>Relative inset start</td> <td>Document structure macros</td> </tr> <tr> <td><b>.SH</b></td> <td>Section heading</td> <td>Document structure macros</td> </tr> <tr> <td><b>.SM</b></td> <td>Small</td> <td>Font style macros</td> </tr> <tr> <td><b>.SS</b></td> <td>Subsection heading</td> <td>Document structure macros</td> </tr> <tr> <td><b>.SY</b></td> <td>Synopsis start</td> <td>Synopsis macros</td> </tr> <tr> <td><b>.TH</b></td> <td>Title heading</td> <td>Document structure macros</td> </tr> <tr> <td><b>.TP</b></td> <td>Tagged paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.TQ</b></td> <td>Supplemental paragraph tag</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.UE</b></td> <td>URI end</td> <td>Hyperlink macros</td> </tr> <tr> <td><b>.UR</b></td> <td>URI start</td> <td>Hyperlink macros</td> </tr> <tr> <td><b>.YS</b></td> <td>Synopsis end</td> <td>Synopsis macros</td> </tr>
</table> <p>We discuss other macros (<b>AT</b>, <b>DT</b>, <b>OP</b>, <b>PD</b>, <b>SB</b>, and <b>UC</b>) in subsection “Deprecated features” below.</p>
<p>Throughout Unix documentation, a manual entry is referred to simply as a “man page”, regardless of its length, without gendered implication, and irrespective of the macro package selected for its composition.</p>
<p>A man page employs the Unix line-ending convention (U+000A only). Some basic Latin characters have special meaning to <i>roff;</i> see subsection “Portability” below.</p> <h3>Fundamental concepts</h3>
<p><i>groff</i> is a programming system for typesetting: we thus often use the verb “to set” in the sense “to typeset”. The formatter <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) collects words from the input and <i>fills</i> output lines with as many as can fit. <i>Words</i> are separated by spaces and newlines. A transition to a new output line is called a <i>break.</i> Breaks can occur at explicit hyphens, at <b>\%</b> or <b>\:</b> escape sequences (see subsection “Portability” below), or at predetermined locations in a word if automatic hyphenation is enabled (see the <b>-rHY</b> option in section “Options” below). An output line may be supplemented with <i>inter-sentence space,</i> then potentially <i>adjusted</i> with more space to a consistent length (see the <b>-dAD</b> option). <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7) details these processes. The formatter prepares output for <i>terminals</i> or for more capable <i>typesetters</i> that can change the type size and font family.</p>
<p>A <i>roff</i> document can contain <i>control lines,</i> which start with a dot (<b>.</b>) or neutral apostrophe (<b>'</b>). All other input lines are <i>text lines</i> to be formatted. A <i>macro</i> collects control and/or text lines to ease document composition. <i>man</i> is a <i>macro package.</i> To call a macro, put its name after a dot on a control line. Some macros interpret <i>arguments,</i> words that follow its name. A newline, unless escaped (see subsection “Portability” below), marks the end of the macro call. A control line with no macro name on it is called an <i>empty request;</i> it does nothing.</p>
<p>We describe below several <i>man</i> macros that plant one-line <i>input traps:</i> the next input line that directly produces formatted output is treated specially. For <i>man</i> documents that follow the advice in section “Portability” below, this means that control lines using the empty request and uncommented input lines ending with an escaped newline do not spring the trap; anything else does (but see the <b>TP</b> macro description).</p> <h3>Macro reference preliminaries</h3>
<p>A tagged paragraph describes each macro. We present coupled pairs together, as with <b>EX</b> and <b>EE</b>. Square brackets surround optional macro arguments. If a macro accepts multiple arguments, those containing space characters must be double-quoted to be interpreted correctly. If you require an empty macro argument, specify it as a pair of neutral double quotes (<b>&quot;&quot;</b>). See section “Notes” below for examples of cases where better alternatives to empty arguments in macro calls are available. Most macro arguments are formatted as text in the output; exceptions are noted. We identify some macros as <i>extensions</i> to the set originally implemented. They are not supported everywhere; see subsection “Use of extensions” below.</p> <h3>Document structure macros</h3>
<p>Document structure macros organize a man page's content. All of them break the output line. <b>TH</b> (title heading) identifies the document as a man page and configures the page headers and footers. Section headings (<b>SH</b>), one of which is mandatory and many of which are conventionally expected, facilitate location of material by the reader and aid the man page writer to discuss all essential aspects of the topics presented. Subsection headings (<b>SS</b>) are optional and permit sections that grow long to develop in a controlled way. Many technical discussions benefit from examples; lengthy ones, especially those reflecting multiple lines of input to or output from the system, are usefully bracketed by <b>EX</b> and <b>EE</b>. When none of the foregoing meets a structural demand, use <b>RS</b>/<b>RE</b> to inset a region within a (sub)section.</p>
<dl> 
<dt><b>.TH</b><i> identifier section</i><b> </b>[<i>footer-middle</i> [<i>footer-inside</i> [<i>header-middle</i>]]]</dt> 
<dd>Break the page, reset the page number to 1 (unless the <b>-rC1</b> option is given), and use the arguments to populate the page header and footer. <i>roff</i> systems refer to these collectively as “titles”. Together, <i>identifier</i> and the <i>section</i> of the manual to which it belongs can uniquely identify a <i>man</i> document on the system. This use of “section” has nothing to do with the section headings otherwise discussed in this page; it arises from the organizational scheme of printed and bound Unix manuals. See <i><a href="/docs/linux/man/1-man/">man</a></i>(1) or <i><a href="/docs/linux/man/1-intro/">intro</a></i>(1) for the manual sectioning applicable to your system. <i>identifier</i> and <i>section</i> are positioned at the left and right in the header; the latter is set after the former, in parentheses and without space. <i>footer-middle</i> is centered in the footer. By default, <i>footer-inside</i> is positioned at the bottom left. Use of the double-sided layout option <b>-rD1</b> places <i>footer-inside</i> at the bottom left on recto (odd-numbered) pages, and the bottom right on verso (even-numbered) pages. By default, the outside footer is the page number. Use of the continuous-rendering option <b>-rcR=1</b> replaces it with <i>identifier</i> and <i>section,</i> as in the header. <i>header-middle</i> is centered in the header. If <i>section</i> is an integer between 1 and 9 (inclusive), there is no need to specify <i>header-middle;</i> <i>an.tmac</i> supplies text for it. If <i>identifier</i> or <i>footer-inside</i> would overrun the space available in the header and/or footer, this package may abbreviate them with ellipses (<b>...</b>). <i>groff man</i> suppresses headers and footers in HTML output.</dd>
<dd>A valid <i>man</i> document calls <b>TH</b> only once, early in the file, prior to any other macro calls. By convention, <i>footer-middle</i> is the date of the most recent modification to the source document, in ISO 8601 format (<i>YYYY</i>-<i>MM</i>-<i>DD</i>), and <i>footer-inside</i> is the name and version or release of the project providing it.</dd></dl>
<dl> 
<dt><b>.SH</b> [<b></b><i>heading-text</i>]</dt> 
<dd>Set <i>heading-text</i> as a section heading. Given no argument, <b>SH</b> plants a one-line input trap; text on the next line becomes <i>heading-text.</i> The heading text is set in bold (or the font specified by the string <b>HF</b>), and, on typesetters, slightly larger than the base type size. If the heading font <b>\*[HF]</b> is bold, use of an italic style in <i>heading-text</i> is mapped to the bold-italic style if available in the font family. The inset level is reset to 1; see subsection “Horizontal and vertical spacing” below. Text lines after the call are set as an ordinary paragraph (<b>P</b>).</dd>
<dd>The content of <i>heading-text</i> and ordering of sections follows a set of common practices, as does much of the layout of material within sections. For example, a section called “Name” or “NAME” must exist, must be the first section after the <b>TH</b> call, and must contain only text of the form</dd></dl> <p><i>topic</i>[<b>,</b><i> another-topic</i><b></b>]... \- <i>summary-description</i></p><p>for tools like <i><a href="/docs/linux/man/8-makewhatis/">makewhatis</a></i>(8) or <i><a href="/docs/linux/man/8-mandb/">mandb</a></i>(8) to index them.</p>
<dl> 
<dt><b>.SS</b> [<b></b><i>subheading-text</i>]</dt> 
<dd>Set <i>subheading-text</i> as a subsection heading indented between a section heading and an ordinary paragraph (<b>P</b>). Given no argument, <b>SS</b> plants a one-line input trap; text on the next line becomes <i>subheading-text.</i> The subheading text is set in bold (or the font specified by the string <b>HF</b>). If the heading font <b>\*[HF]</b> is bold, use of an italic style in <i>subheading-text</i> is mapped to the bold-italic style if available in the font family. The inset level is reset to 1; see subsection “Horizontal and vertical spacing” below. Text lines after the call are set as an ordinary paragraph (<b>P</b>).</dd> 
<dt><b>.EX</b></dt> 
 
<dt><b>.EE</b></dt> 
<dd>Begin and end example. After <b>EX</b>, filling is disabled (and, on typesetters, a monospaced font family is selected). Calling <b>EE</b> enables filling (and restores the previous family).</dd>
<dd>Example regions are useful for formatting code, shell sessions, and text file contents. An example region is not a “literal mode” of any sort: special character escape sequences must still be used to produce correct glyphs for <b>'</b>, <b>-</b>, <b>\</b>, <b>^</b>, <b>`</b>, and <b>~</b> (see subsection “Portability” below). Sentence endings are still detected and supplemental inter-sentence space applied. If the amount of supplemental inter-sentence spacing is altered, the rendering of, for instance, regular expressions using <b>.</b> or <b>?</b> followed by multiple spaces can change. Use the dummy character escape sequence <b>\&amp;</b> before the spaces.</dd> 
 
<dd>Ninth Edition Unix introduced the <b>EX</b> and <b>EE</b> extensions. Documenter's Workbench (DWB), Heirloom Doctools, and Plan 9 <i>troff</i>s, and <i>mandoc</i> (since 1.12.2) support them. Solaris <i>troff</i> does not.</dd></dl>
<dl> 
<dt><b>.RS</b> [<b></b><i>inset-amount</i>]</dt> 
<dd>Start new relative inset. <i>man</i> saves any current inset amount and moves right by: <i>inset-amount,</i> if specified; the <i>indentation</i> amount of the preceding <b>IP</b>, <b>TP</b>, or <b>HP</b> macro call if no (sub-)sectioning or ordinary paragraphing macro has intervened; or the amount of the <b>IN</b> register. <b>RS</b> calls can nest; each increments by 1 the <i>level</i> used by <b>RE</b>. The level prior to any <b>RS</b> call is 1.</dd> 
<dt><b>.RE</b> [<b></b><i>inset-level</i>]</dt> 
<dd>End a relative inset, reducing it to that of <i>inset-level</i> (or by 1 if not specified) and restoring the corresponding inset amount.</dd>
</dl> <h3>Paragraphing macros</h3>
<p>These macros break the output line. An <i>ordinary</i> paragraph (<b>P</b>) like this one indents all output lines by the same amount. A hanging paragraph (<b>HP</b>) is a cosmetic variant of <b>P</b> with a hanging indent. Definition lists frequently occur in man pages; these can be set as <i>tagged paragraphs,</i> which have one (<b>TP</b>) or more (<b>TQ</b>) leading tags followed by a paragraph that has an additional indentation. The indented paragraph (<b>IP</b>) macro can continue the indented content of a narrative started with <b>TP</b>, or present an itemized or ordered list. If a paragraphing macro has been called since <b>SH</b> or <b>SS</b>, all except <b>TQ</b> follow the break with vertical space (in an amount configured by the deprecated <b>PD</b> macro); see subsection “Horizontal and vertical spacing” below. Except for <b>TQ</b>, these macros reset the type size, hyphenation, and adjustment to (configured) defaults, and the font style to roman. <br/>
</p>
<dl> 
<dt><b>.P</b></dt> 
 
<dt><b>.LP</b></dt> 
 
<dt><b>.PP</b></dt> 
<dd>Begin a new paragraph; these macros are synonymous. Any indentation from use of <b>IP</b>, <b>TP</b>, or <b>HP</b> is cleared. The inset amount, as affected by <b>RS</b> and <b>RE</b>, is not.</dd> 
<dt><b>.HP</b> [<b></b><i>indentation</i>]</dt> 
<dd>Set a paragraph with a hanging indentation. Text on output lines after the first is indented by <i>indentation,</i> if specified, and by the amount of the <b>IN</b> register otherwise.</dd>
<dd><i>Caution:</i> A hanging indentation cannot be expressed naturally in (pure) HTML, a hanging paragraph is not distinguishable from an ordinary one if it formats on only one output line, and non-<i>roff</i>-based man page interpreters may treat <b>HP</b> as an ordinary paragraph anyway. Thus, information or distinctions you mean to express with indentation may be lost.</dd></dl>
<dl> 
<dt><b>.TP</b> [<b></b><i>indentation</i>]</dt> 
<dd>Set an indented paragraph with a leading unindented tag. The macro plants a one-line input trap that honors the <b>\c</b> escape sequence; text on the next line becomes the tag, set without indentation. Text on subsequent lines is indented by <i>indentation,</i> if specified, and by the amount of the <b>IN</b> register otherwise. If the tag, plus the “tag spacing” stored in the <b>TS</b> register (see section “Options” below) is wider than the indentation, the package breaks the line after the tag.</dd>
<dd>The line containing the tag can include a macro call, for instance to set the tag in bold with <b>B</b>. <b>TP</b> was used to write the first paragraph of this description of <b>TP</b>, and <b>IP</b> the subsequent one.</dd></dl>
<dl> 
<dt><b>.TQ</b></dt> 
<dd>Set an additional tag for a paragraph tagged with <b>TP</b>, planting a one-line input trap as with <b>TP</b>.</dd>
<dd><b>TQ</b> is a GNU extension supported by Heirloom Doctools <i>troff</i> (since Git snapshot 151218) and <i>mandoc</i> (since 1.14.5) but not by DWB, Plan 9, or Solaris <i>troff</i>s.</dd> 
 
<dd>The description of <b>P</b>, <b>LP</b>, and <b>PP</b> above was written using <b>TP</b> and <b>TQ</b>.</dd></dl>
<dl> 
<dt><b>.IP </b>[<i>mark</i> [<i>indentation</i>]]</dt> 
<dd>Set an indented paragraph with an optional mark. Arguments, if present, are handled as with <b>TP</b>, except that the <i>mark</i> argument to <b>IP</b> cannot include a macro call, and the tag separation amount stored in the <b>TS</b> register is not enforced.</dd>
<dd>Two convenient uses for <b>IP</b> are</dd></dl> <dl> 
<dt>(1)</dt> 
<dd>to start a new paragraph with the same indentation as an immediately preceding <b>IP</b> or <b>TP</b> paragraph, if no <i>indentation</i> argument is given; and</dd> 
<dt>(2)</dt> 
<dd>to set a paragraph with a short <i>mark</i> that is not semantically important, such as a bullet (•)—obtained with the <b>\[bu]</b> special character escape sequence—or list enumerator, as seen in this very paragraph.</dd>
</dl> <h3>Synopsis macros</h3>
<p>Use <b>SY</b> and <b>YS</b> to summarize syntax using familiar Unix conventions. Heirloom Doctools <i>troff</i> (since Git snapshot 151218) and <i>mandoc</i> (since 1.14.5) support these GNU extensions; DWB, Plan 9, and Solaris <i>troff</i>s do not.</p>
<dl> 
<dt><b>.SY </b><i>keyword </i>[<i>suffix</i>]</dt> 
<dd>Begin synopsis. Adjustment and automatic hyphenation are disabled. If <b>SY</b> has already been called without a corresponding <b>YS</b>, a break is performed. <i>keyword</i> and any <i>suffix</i> are set in bold. When <i>suffix</i> is present, the package sets the next word after it without intervening space. If a break is required in subsequent text (up to a paragraphing, sectioning, or <b>YS</b> macro call), lines after the first are indented. Unless the previous synopsis's indentation is reused (see <b>YS</b> below), output lines after the first indent by the width of the pending output line up to the end of <i>keyword</i> plus a space, if <i>keyword</i> is the only argument, and up to the end of <i>suffix</i> otherwise.</dd> 
<dt><b>.YS </b>[<i>reuse-indentation</i>]</dt> 
<dd>End synopsis, breaking the line and restoring indentation, adjustment, and hyphenation to their previous states. If an argument is given, the indentation corresponding to the previous <b>SY</b> call is reused by the next <b>SY</b> call instead of being computed.</dd>
</dl>
<p>Interleave multiple <b>SY</b>/<b>YS</b> blocks with paragraphing macros to distinguish differing modes of operation of a complex command like <i><a href="/docs/linux/man/1-tar/">tar</a></i>(1). Omit the paragraphing macro to indicate synonymous ways of invoking a particular mode of operation. Paragraphing macros can similarly manage grouping of function synopses. <br/>
</p>
<p><i>groff</i>'s own command-line interface illustrates most specimens of synopsis syntax one may encounter.</p>
<dl> 
 
<dd> <pre>.SY groff
.RB [ \-abcCeEgGijklNpRsStUVXzZ ]
.RB [ \-d\~\c
.IR ctext ]
.RB [ \-d\~\c
.IB string =\c
.IR text ]
.RB [ \-D\~\c
.IR fallback-encoding ]
    </pre> <i>(and so on similarly)</i> <pre>.RI [ file\~ .\|.\|.]
.YS
.
.
.P
.SY groff
.B \-h
.YS
.
.SY groff
.B \-\-help
.YS
.
.
.P
.SY groff
.B \-v
.RI [ option\~ .\|.\|.\&amp;]
.RI [ file\~ .\|.\|.]
.YS
.
.SY groff
.B \-\-version
.RI [ option\~ .\|.\|.\&amp;]
.RI [ file\~ .\|.\|.]
.YS
    </pre> </dd>
</dl>
<p>Given the foregoing input, <i>groff man</i> produces the following output.</p>
 <table> <tr> <td><code>groff</code></td> <td>[<b>-abcCeEgGijklNpRsStUVXzZ</b>] [<b>-d </b><i>ctext</i>] [<b>-d </b><i>string</i><b>=</b><i>text</i>] [<b>-D </b><i>fallback-encoding</i>] [<b>-f </b><i>font-family</i>] [<b>-F </b><i>font-directory</i>] [<b>-I </b><i>inclusion-directory</i>] [<b>-K </b><i>input-encoding</i>] [<b>-L </b><i>spooler-argument</i>] [<b>-m </b><i>macro-package</i>] [<b>-M </b><i>macro-directory</i>] [<b>-n </b><i>page-number</i>] [<b>-o </b><i>page-list</i>] [<b>-P </b><i>postprocessor-argument</i>] [<b>-r </b><i>cnumeric-expression</i>] [<b>-r </b><i>register</i><b>=</b><i>numeric-expression</i>] [<b>-T </b><i>output-device</i>] [<b>-w </b><i>warning-category</i>] [<b>-W </b><i>warning-category</i>] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>groff</code></td> <td><b>-h</b></td> </tr>
</table>
<table> <tr> <td><code>groff</code></td> <td><b>--help</b></td> </tr>
</table>
<table> <tr> <td><code>groff</code></td> <td><b>-v</b> [<i>option </i>...] [<i>file </i>...]</td> </tr>
</table>
<table> <tr> <td><code>groff</code></td> <td><b>--version</b> [<i>option </i>...] [<i>file </i>...]</td> </tr>
</table> <p>Several features of the above example are of note.</p>
<dl> 
<dt>•</dt> 
<dd>The empty request (.), which does nothing, vertically spaces the input file for readability by the document maintainer; see subsection “Portability” below regarding blank lines.</dd> 
<dt>•</dt> 
<dd>Command and option names are presented in <b>bold</b> to cue the user that they should be input literally.</dd> 
<dt>•</dt> 
<dd>Option dashes are specified with the <b>\-</b> escape sequence; this is an important practice to make them clearly visible and to facilitate copy-and-paste from the rendered man page to a shell prompt or text file.</dd> 
<dt>•</dt> 
<dd>Option arguments and command operands are presented in <i>italics</i> (but see subsection “Font style macros” below regarding terminals) to cue the user that they must be replaced with appropriate input.</dd> 
<dt>•</dt> 
<dd>Symbols that are neither to be typed literally nor replaced at the user's discretion appear in the roman style; brackets surround optional arguments, and an ellipsis indicates that the previous syntactic element may be repeated arbitrarily. Where whitespace separates optional arguments, a space precedes the ellipsis.</dd> 
<dt>•</dt> 
<dd>The non-breaking adjustable space escape sequence <b>\~</b> prevents the output line from breaking within the option brackets; see subsection “Portability” below.</dd> 
<dt>•</dt> 
<dd>The output line continuation escape sequence <b>\c</b> is used with font style alternation macros to allow all three font styles to be set without (breakable) space among them; see subsection “Portability” below.</dd> 
<dt>•</dt> 
<dd>The dummy character escape sequence <b>\&amp;</b> follows the ellipsis when further text is to follow after space on the output line, keeping its last period from being interpreted as the end of a sentence because it is followed by characters that are transparent to end-of-sentence detection, and/or a newline, which would in turn normally cause the formatter to place supplemental inter-sentence space after it. See subsection “Portability” below.</dd>
</dl>
<p>We might synopsize the standard C library function <i><a href="/docs/linux/man/3-bsearch/">bsearch</a></i>(3) as follows.</p>
 <pre>.P
.B void *\c
.SY bsearch (
.BI const\~void\~* key ,
.BI const\~void\~* base ,
.BI size_t\~ nmemb ,
.BI int\~(* compar )\c
.B (const\~void\~*, const\~void\~*));
.YS
</pre> <p><i>groff man</i> produces the following result.</p> <p><b>void *</b></p>
<table> <tr> <td><code>bsearch (</code></td> <td><b>const void *</b><i>key</i><b>,</b> <b>const void *</b><i>base</i><b>,</b> <b>size_t </b><i>nmemb</i><b>,</b> <b>int (*</b><i>compar</i><b>)</b><b>(const void *, const void *));</b></td> </tr>
</table> <h3>Hyperlink macros</h3>
<p>Man page cross references like <i><a href="/docs/linux/man/1-ls/">ls</a></i>(1) are best presented with <b>MR</b>. Mark email addresses with <b>MT</b>/<b>ME</b> and other sorts of URI with <b>UR</b>/<b>UE</b>. To hyperlink text, terminals and pager programs must support ECMA-48 OSC 8 escape sequences (see <i><a href="/docs/linux/man/1-grotty/">grotty</a></i>(1)). When device support is unavailable or disabled with the <b>U</b> register (see section “Options” below), <i>groff man</i> renders these URIs between angle brackets (<b>⟨ ⟩</b>) after the linked text.</p>
<p><b>MT</b>, <b>ME</b>, <b>UR</b>, and <b>UE</b> are GNU extensions supported by Heirloom Doctools <i>troff</i> (since Git snapshot 151218) and <i>mandoc</i> (<b>UR</b>/<b>UE</b> since 1.12.3; <b>MT</b>/<b>ME</b> since 1.14.2) but not by DWB, Plan 9 (original), or Solaris <i>troff</i>s. Plan 9 from User Space's <i>troff</i> implements <b>MR</b>. <br/>
</p>
<p>Prepare arguments to <b>MR</b>, <b>MT</b>, and <b>UR</b> for typesetting; they can appear in the output. Use special character escape sequences to encode Unicode basic Latin characters where necessary, particularly the hyphen-minus. (See subsection “Portability” below.) URIs can be lengthy; rendering them can result in jarring adjustment or variations in line length, or <i>troff</i> warnings when one is longer than an output line. The application of non-printing break point escape sequences <b>\:</b> after each slash (or series thereof), and before each dot (or series thereof) is recommended as a rule of thumb. The former practice avoids forcing a trailing slash in a URI onto a separate output line, and the latter helps the reader to avoid mistakenly interpreting a dot at the end of a line as a period (or multiple dots as an ellipsis). Thus,</p> <pre>.UR http://\:example\:.com/\:fb8afcfbaebc74e\:.cc
</pre><p>has several potential break points in the URI shown. Consider adding break points before or after at signs in email addresses, and question marks, ampersands, and number signs in HTTP(S) URIs.</p><dl> 
<dt><b>.MR</b><i> topic</i> [<i>manual-section</i> [<i>trailing-text</i>]]</dt> 
<dd><i>(since </i>groff<i> 1.23)</i> Set a man page cross reference as “<i>topic</i><b>(</b><i>manual-section</i><b>)</b>”. If <i>manual-section</i> is absent, the package omits the surrounding parentheses. If <i>trailing-text</i> (typically punctuation) is specified, it follows the closing parenthesis without intervening space. Hyphenation is disabled while the cross reference is set. <i>topic</i> is set in the font specified by the <b>MF</b> string. If <i>manual-section</i> is present, the cross reference hyperlinks to a URI of the form “<b>man:</b><i>topic</i>(<i>manual-section</i>)”.</dd>
<dd> <pre>The output driver
.MR grops 1
produces PostScript from
.I troff
output.
.
The Ghostscript program (\c
.MR gs 1 )
interprets PostScript and PDF.
    </pre> </dd></dl> <dl> 
<dt><b>.MT</b><i> address</i></dt> 
 
<dt><b>.ME</b> [<b></b><i>trailing-text</i>]</dt> 
<dd>Identify <i>address</i> as an RFC 6068 <i>addr-spec</i> for a “mailto:” URI with the text between the two macro calls as the link text. An argument to <b>ME</b> is placed after the link text without intervening space. <i>address</i> may not be visible in the rendered document if hyperlinks are enabled and supported by the output driver. If they are not, <i>address</i> is set in angle brackets after the link text and before <i>trailing-text.</i> If hyperlinking is enabled but there is no link text, <i>address</i> is formatted and hyperlinked <i>without</i> angle brackets, except when <i>address</i> appears as a <b>TP</b> paragraph tag.</dd>
<dd>When rendered by <i>groff</i> to a PostScript device,</dd><dd> <pre>Contact
.MT fred\:.foonly@\:fubar\:.net
Fred Foonly
.ME
for more information.
    </pre> </dd>
<dd>formats as “Contact Fred Foonly ⟨fred.foonly@fubar.net⟩ for more information.”.</dd></dl>
<dl> 
<dt><b>.UR</b><i> uri</i></dt> 
 
<dt><b>.UE</b> [<b></b><i>trailing-text</i>]</dt> 
<dd>Identify <i>uri</i> as an RFC 3986 URI hyperlink with the text between the two macro calls as the link text. An argument to <b>UE</b> is placed after the link text without intervening space. <i>uri</i> may not be visible in the rendered document if hyperlinks are enabled and supported by the output driver. If they are not, <i>uri</i> is set in angle brackets after the link text and before <i>trailing-text.</i> If hyperlinking is enabled but there is no link text, <i>uri</i> is formatted and hyperlinked <i>without</i> angle brackets, except when <i>uri</i> appears as a <b>TP</b> paragraph tag.</dd>
<dd>When rendered by <i>groff</i> to a PostScript device,</dd><dd> <pre>The GNU Project of the Free Software Foundation
hosts the
.UR https://\:www\:.gnu\:.org/\:software/\:groff/
.I groff
home page
.UE .
    </pre> </dd>
<dd>formats as “The GNU Project of the Free Software Foundation hosts the <i>groff</i> home page ⟨https://www.gnu.org/software/groff/⟩.”.</dd></dl>
<p>If a <b>UR</b>/<b>UE</b> or <b>MT</b>/<b>ME</b> pair occurs in a <b>TP</b> tag and hyperlinking is unavailable, <i>groff man</i> sets the link target at the beginning of the indented paragraph, not as part of the tag, unless there is no link text.</p> <h3>Font style macros</h3>
<p>The <i>man</i> macro package is limited in its font styling options, offering only <b>bold</b> (<b>B</b>), <i>italic</i> (<b>I</b>), and roman. Italic text may instead render underscored on terminals. <b>SM</b> sets text at a smaller type size, which differs visually from regular-sized text only on typesetters. The macros <b>BI</b>, <b>BR</b>, <b>IB</b>, <b>IR</b>, <b>RB</b>, and <b>RI</b> set their odd- and even-numbered arguments as text in the alternating styles their names indicate, with no space separating them.</p>
<p>Because font styles are presentational rather than semantic, conflicting traditions have arisen regarding which font styles should be used to mark file or path names, environment variables, and inlined literals.</p>
<p>The default type size and family for typesetters is 10-point Times, except on the <b>X75-12</b> and <b>X100-12</b> devices where the type size is 12 points. The default style is roman.</p>
<dl> 
<dt><b>.B</b> [<i>text</i>]</dt> 
<dd>Set <i>text</i> in bold. Given no argument, <b>B</b> plants a one-line input trap; text on the next line, which can be further formatted with a macro, is set in bold.</dd>
<dd>Use bold for literal portions of syntax synopses, for command-line options in running text, and for literals that are major topics of the subject under discussion; for example, this page uses bold for macro, string, and register names. In an <b>EX</b>/<b>EE</b> example of interactive I/O (such as a shell session), set only user input in bold.</dd></dl>
<dl> 
<dt><b>.I</b> [<i>text</i>]</dt> 
<dd>Set <i>text</i> in an italic or oblique face. Given no argument, <b>I</b> plants a one-line input trap; text on the next line, which can be further formatted with a macro, is set in an italic or oblique face.</dd>
<dd>Use italics for file and path names, for environment variables, for C data types, for enumeration or preprocessor constants in C, for variant (user-replaceable) portions of syntax synopses, for the first occurrence (only) of a technical concept being introduced, for names of journals and of literary works longer than an article, and anywhere a parameter requiring replacement by the user is encountered. An exception involves variant text in a context already typeset in italics, such as file or path names with replaceable components; in such cases, follow the convention of mathematical typography: set the file or path name in italics as usual but use roman for the variant part (see <b>IR</b> and <b>RI</b> below), and italics again in running roman text when referring to the variant material.</dd></dl>
<dl> 
<dt><b>.SM</b> [<i>text</i>]</dt> 
<dd>Set <i>text</i> one point smaller than the default type size on typesetters. Given no argument, <b>SM</b> plants a one-line input trap; text on the next line, which can be further formatted with a macro, is set smaller.</dd>
<dd><i>Note:</i> terminals render <i>text</i> at normal size instead. Do not rely upon <b>SM</b> to communicate semantic information distinct from using roman style at normal size; it is hidden from readers using such devices.</dd></dl>
<p>Observe what is <i>not</i> prescribed for setting in bold or italics above: elements of “synopsis language” such as ellipses and brackets around options; proper names and adjectives; titles of anything other than major works of literature; identifiers for standards documents or technical reports such as CSTR #54, RFC 1918, Unicode 16, or POSIX.1-2024; acronyms; and occurrences after the first of a technical term.</p>
<p>Use italics for emphasis rarely, and bold almost never. Brief specimens of literal text, such as article titles, inline examples, mentions of individual characters or short strings, and (sub)section headings in man pages, are suitable for quotation; see the <b>\[lq]</b>, <b>\[rq]</b>, <b>\[oq]</b>, and <b>\[cq]</b> escape sequences in subsection “Portability” below. <br/>
</p>
<p>Unlike the above font style macros, the font style alternation macros below set no input traps; they must be given arguments to have effect. They apply italic corrections as appropriate. If a space is required within an argument, first consider whether the same result could be achieved with as much clarity by using single-style macros on separate input lines. When it cannot, double-quote an argument containing embedded space characters. Setting all three different styles within a word presents challenges; it is possible with the <b>\c</b> and/or <b>\f</b> escape sequences. See subsection “Portability” below for approaches.</p>
<dl> 
<dt><b>.BI</b><i> bold-text italic-text </i><b></b>...</dt> 
<dd>Set each argument in bold and italics, alternately.</dd>
<dd> <pre>.BI -r\~ register = numeric-expression
    </pre> </dd></dl> <dl> 
<dt><b>.BR</b><i> bold-text roman-text </i><b></b>...</dt> 
<dd>Set each argument in bold and roman, alternately.</dd>
<dd> <pre>Set an ellipsis on the math axis with the GNU extension macro
.BR cdots .
    </pre> </dd></dl> <dl> 
<dt><b>.IB</b><i> italic-text bold-text </i><b></b>...</dt> 
<dd>Set each argument in italics and bold, alternately.</dd>
<dd> <pre>In places where
.IB n th
is allowed,
    </pre> </dd></dl> <dl> 
<dt><b>.IR</b><i> italic-text roman-text </i><b></b>...</dt> 
<dd>Set each argument in italics and roman, alternately.</dd>
<dd> <pre>Use GNU
.IR pic 's
.B figname
command to change the name of the vbox.
    </pre> </dd></dl> <dl> 
<dt><b>.RB</b><i> roman-text bold-text </i><b></b>...</dt> 
<dd>Set each argument in roman and bold, alternately.</dd>
<dd> <pre>.I file
is
.RB \[lq] \- \[rq],
.I groff
reads the standard input stream.</pre> </dd></dl> 
<dl> 
<dt><b>.RI</b><i> roman-text italic-text </i><b></b>...</dt> 
<dd>Set each argument in roman and italics, alternately.</dd>
<dd> <pre>.RI ( tpic
was a fork of AT&amp;T
.I pic
by Tim Morgan of the University of California at Irvine
    </pre> </dd></dl> <h3>Horizontal and vertical spacing</h3>
<p>The package sets all text inboard of the left edge of the output medium by the amount of the <i>page offset;</i> see register <b>PO</b> in section “Options” below. Headers, footers (both set with <b>TH</b>), and section headings (<b>SH</b>) lie at the page offset. <i>groff</i> <i>man</i> indents subsection headings (<b>SS</b>) by the amount in the <b>SN</b> register.</p>
<p>Ordinary paragraphs not within an <b>RS</b>/<b>RE</b> inset region are inset by the amount stored in the <b>BP</b> register; see section “Options” below. The <b>IN</b> register configures the default indentation amount used by <b>RS</b> (as the <i>inset-amount</i>), <b>IP</b>, <b>TP</b>, and <b>HP</b>; an overriding argument is a number plus an optional scaling unit. If no scaling unit is given, the <i>man</i> package assumes “n”; that is, roughly the width of a letter “n” in the font current when the macro is called—see section “Measurements” in <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7). An indentation specified in a call to <b>IP</b>, <b>TP</b>, or <b>HP</b> persists until (1) another of these macros is called with an <i>indentation</i> argument, or (2) <b>SH</b>, <b>SS</b>, or <b>P</b> or its synonyms is called; these clear the indentation entirely.</p>
<p>The inset amount and indentation are related but distinct parameters with the same defaults. The former is manipulated by <b>RS</b> and <b>RE</b> (and by <b>SH</b> and <b>SS</b>, which reset it to the default). Indentation is controlled by the paragraphing macros (though, again, <b>SH</b> and <b>SS</b> reset it); it is imposed by the <b>TP</b>, <b>IP</b>, and <b>HP</b> macros, and cancelled by <b>P</b> and its synonyms. An extensive example follows. <br/>
</p>
<p>This ordinary (<b>P</b>) paragraph is not in a relative inset nor does it possess an indentation.</p> <p>Now we have created a relative inset with <b>RS</b> and started another ordinary paragraph with <b>P</b>. We observe that all of its lines are inset and indented the same; contrast with a first-line indentation.</p>
<dl> 
<dt><b>tag</b></dt> 
<dd>This tagged paragraph, set with <b>TP</b>, is still within the <b>RS</b> region, but lines after the first have a supplementary indentation that the tag lacks.</dd>
</dl>
<dl> 
 
<dd>A paragraph like this one, set with <b>IP</b>, appears to the reader as also associated with the tag above, because <b>IP</b> re-uses the previous paragraph's indentation unless given an argument to change it. Both the inset amount (<b>RS</b>) and indentation (<b>IP</b>) affect this paragraph. <table style="border-style: solid;"> <tr> <td>This table is affected both by</td> </tr> <tr> <td>the inset amount and indentation.</td> </tr> </table> </dd> 
<dt>•</dt> 
<dd>This indented paragraph is marked with a bullet, contrasting the inset amount and the indentation; only the former affects the mark, but both affect the text of the paragraph.</dd>
</dl>
<p>This ordinary (<b>P</b>) paragraph resets the indentation, but the inset amount is unchanged.</p>
<table style="border-style: solid;"> <tr> <td>This table is affected only</td> </tr> <tr> <td>by the inset amount.</td> </tr>
</table> <p>Finally, we have ended the relative inset by using <b>RE</b>, which (because we used only one <b>RS</b>/<b>RE</b> pair) has restored the inset amount to its initial value. This is an ordinary <b>P</b> paragraph.</p>
<p>Resist the temptation to mock up tabular or multi-column output with tab characters or the indentation arguments to <b>IP</b>, <b>TP</b>, <b>RS</b>, or <b>HP</b>; the result may not be comprehensible on an output device you fail to check, or which is developed in the future. Consider the table preprocessor <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1) instead.</p>
<p>Several macros insert vertical space: <b>SH</b>, <b>SS</b>, <b>TP</b>, <b>P</b> (and its synonyms), <b>IP</b>, and <b>HP</b>. They then enable <i>no-space mode;</i> see <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7). The default inter-section and inter-paragraph spacing is 1v for terminals and 0.4v for typesetters. “v” is a unit of vertical distance, where 1v is the distance between adjacent text baselines. (The deprecated macro <b>PD</b> can change this vertical spacing, but we discourage its use.) Between <b>EX</b> and <b>EE</b> calls, the inter-paragraph spacing is 1v regardless of output device.</p> <h3>Registers</h3>
<p>Registers are described in section “Options” below. They can be set not only on the command line but in the site <i>man.local</i> file as well; see section “Files” below.</p> <h3>Strings</h3>
<p>The following strings are defined for use in man pages. <i>groff man</i> supports others for configuration of rendering parameters; see section “Options” below.</p>
<dl> 
<dt><b>\*R</b></dt> 
<dd>interpolates a special character escape sequence for the “registered sign” glyph, <b>\(rg</b>, if available, and “(Reg.)” otherwise.</dd> 
<dt><b>\*S</b></dt> 
<dd>interpolates an escape sequence setting the type size to the document default.</dd> 
<dt><b>\*(lq</b></dt> 
 
<dt><b>\*(rq</b></dt> 
<dd>interpolate special character escape sequences for left and right double-quotation marks, <b>\(lq</b> and <b>\(rq</b>, respectively.</dd> 
<dt><b>\*(Tm</b></dt> 
<dd>interpolates a special character escape sequence for the “trade mark sign” glyph, <b>\(tm</b>, if available, and “(TM)” otherwise.</dd>
</dl>
<p>A contemporary man page needs none of the above. <b>\*S</b> is superfluous; type size changes are invisible on terminals, and macros that change it restore its original value afterward. Better alternatives exist for the rest; simply use the <b>\[rg]</b>, <b>\[lq]</b>, <b>\[rq]</b>, and <b>\[tm]</b> special character escape sequences directly. Unless you are aiming for a pathological level of portability—perhaps composing a man page for consumption on simulators of 1980s Unix systems (or Solaris <i>troff</i>, though even it supports “<b>\(rg</b>”)—avoid using the above strings.</p> <h3>Use of extensions</h3>
<p>To ensure that your man page formats reliably on a wide variety of viewers, write it solely with the macros described in this page (except for the ones identified as deprecated, which you should avoid). Macros described as extensions might be unsupported by a formatter that is important to your audience. Nevertheless, <i>groff</i>'s extensions are present because they perform tasks that are otherwise difficult or tedious to achieve portably. If you require an extension but expect your man page to be rendered on a system that doesn't support it, write a configuration test to measure a property of the system, and use <i><a href="/docs/linux/man/1-m4/">m4</a></i>(1), <i><a href="/docs/linux/man/1-sed/">sed</a></i>(1), or a similar tool to generate a <i>.man</i> file from a <i>.man.in</i> file, defining page-local versions of extension macros only where necessary. You can copy extension macro definitions from <i>groff</i>; see <i>an-ext.tmac</i> in section “Files” below.</p>
<p>For example, we might put a line</p> <pre>@DEFINE_MR@
</pre><p>in our <i>man</i> document at the end of the “Name” section, test a system for the availability of the <i>groff man</i> <b>MR</b> macro, remove the line if the macro is present, and “inline” a definition otherwise, as follows. (This version is slightly simplified and does not attempt to disable hyphenation when setting arguments to <b>MR</b>.)</p><pre>have_MR=$(echo .pm | troff -man 2&gt;&amp;1 | grep 'MR[[:space:]]')
if [ -n &quot;$have_MR&quot; ]
then
  sed '/@DEFINE_MR@/d' myprog.man.in &gt; myprog.man
else
  sed 's/@DEFINE_MR@/.de MR\
.  ie \\\\n(.$=1 .I \\\\$1\
.  el .IR \\\\$1 (\\\\$2)\\\\$3\
../' myprog.man.in &gt; myprog.man
fi
</pre><p>(The profusion of backslashes is due to its status as an escape character in both <i>roff</i> and <i>sed</i>.)</p><p>If the foregoing method is too much trouble, you could apply the radical technique of reading your man page using every formatter of interest, confirming satisfactory output from each. Test documentation for syntactic validity and semantic correctness, just as you would test code.</p> <h3>Portability</h3>
<p>GNU <i>troff</i> expects its input to contain Unicode basic Latin code points exclusively. One can <i>maintain</i> it in a more convenient encoding, using <i><a href="/docs/linux/man/1-preconv/">preconv</a></i>(1), as with <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)'s <b>-k</b> option, to generate a basic Latin version that employs special character escape sequences to access other glyphs.</p>
<p>AT&amp;T <i>troff</i>'s <i>man</i> package and those of many of its descendants format man pages using a line length of 65 ens (character cells) on terminals, whereas <i>groff man</i> uses 80 ens (and <i><a href="/docs/linux/man/1-mandoc/">mandoc</a></i>(1) 78). Readers with low vision may also benefit from the narrower line length. Inspect your documents with “<b>nroff -t -r LL=65n -man</b>” to ensure that their output lines don't overrun.</p>
<p>In <i>roff</i> systems, elemental functions called <i>requests</i> and <i>escape sequences</i> control formatting operations. A request appears on a control line. An escape sequence starts with a backslash (<b>\</b>) and can appear almost anywhere. However, use of <i>roff</i> requests (apart from the empty request “<b>.</b>”) risks poor rendering when a page is processed by non-<i>roff</i> formatters that attempt to interpret page sources. (Historically, this was commonly attempted for HTML conversion.) Many of these programs don't interpret the full <i>roff</i> language (let alone extensions): they may be incapable of handling numeric expressions, control structures, or register, string, and macro definitions, causing a document's contents to be presented incomprehensibly or omitted entirely. If your document uses formatter requests, or escape sequences not shown below, it accepts responsibility for restoring formatter state to what the <i>man</i> macro package expects.</p>
<p>Do not put blank (empty) lines in a man page source document. They can produce excessive space in the output, or less than is attempted; some <i><a href="/docs/linux/man/1-man/">man</a></i>(1) programs “squeeze” multiple blank output lines into one.</p>
<p>The wise <i>man</i> author quotes multi-word section and subsection headings; the <b>SH</b> and <b>SS</b> macros of <i><a href="/docs/linux/man/7-man/">man</a></i>(7) implementations descended from Seventh Edition Unix supported six arguments at most. This restriction also applied to the <b>B</b>, <b>I</b>, <b>SM</b>, and font style alternation macros.</p>
<p>Exercise restraint with escape sequences as with requests. Some escape sequences are however required for correct typesetting even in man pages and usually do not cause portability problems. Several of these render glyphs corresponding to punctuation code points in the Unicode basic Latin range (U+0020–U+007F) that are handled specially in <i>roff</i> input; the escape sequences below must be used to render them correctly and portably when documenting material that uses them as literals—namely, any of the set <b>' - \ ^ ` ~</b> (apostrophe, dash or hyphen-minus, backslash, caret, grave accent, tilde).</p>
<dl> 
<dt><b>\&quot;</b></dt> 
<dd>Comment. The formatter ignores everything after the double quote to the end of the input line. Place whole-line comments on a control line immediately after the empty request (“<b>.</b>”).</dd> 
<dt><b>\</b><i>newline</i></dt> 
<dd>Join the next input line to the current one. Except for the update of the input line counter (used for diagnostic messages and related purposes), a series of lines ending in backslash-newline appears to <i>groff</i> as a single input line. Splitting excessively long input lines can ease document maintenance.</dd> 
<dt><b>\%</b></dt> 
<dd>Control hyphenation. The location of this escape sequence within a word marks a hyphenation point, supplementing <i>groff</i>'s automatic hyphenation patterns. At the beginning of a word, it suppresses any hyphenation breaks within <i>except</i> those specified with <b>\%</b>.</dd> 
<dt><b>\:</b></dt> 
<dd>Insert a non-printing break point. A word can break at such a point, but a hyphen glyph is not written to the output if it does. The remainder of the word is subject to hyphenation as normal. You can use <b>\:</b> and <b>\%</b> in combination to control breaking of a file name or URI or to permit hyphenation only after certain explicit hyphens within a word. See subsection “Hyperlink macros” above for an example.</dd>
<dd><b>\:</b> is a GNU extension also supported by Heirloom Doctools <i>troff</i> 050915 (September 2005), <i>mandoc</i> 1.13.1 (2014-08-10), and <i>neatroff</i> (commit 399a4936, 2014-02-17), but not by DWB, Plan 9, or Solaris <i>troff</i>s.</dd></dl>
<dl> 
<dt><b>\~</b></dt> 
<dd>Adjustable non-breaking space. Use this escape sequence to prevent a break inside a short phrase or between a numerical quantity and its corresponding unit(s).</dd>
<dd> <pre>Before starting the motor,
set the output speed to\~1.
There are 1,024\~bytes in 1\~KiB.
CSTR\~#8 documents the B\~language.
    </pre> </dd><dd><b>\~</b> is a GNU extension also supported by Heirloom Doctools <i>troff</i> 050915 (September 2005), <i>mandoc</i> 1.9.14 (2009-11-16), <i>neatroff</i> (commit 1c6ab0f6e, 2016-09-13), and Plan 9 from User Space <i>troff</i> (commit 93f8143600, 2022-08-12), but not by DWB or Solaris <i>troff</i>s.</dd></dl>
<dl> 
<dt><b>\&amp;</b></dt> 
<dd>Dummy character. Prefix an input line with it to prevent a dot or apostrophe from being interpreted as beginning a <i>roff</i> control line. Append <b>\&amp;</b> to an end-of-sentence punctuation sequence to keep it from being recognized as such.</dd> 
<dt><b>\|</b></dt> 
<dd>Thin space (one-sixth em on typesetters, zero-width on terminals); a non-breaking space. Used primarily in ellipses (“.\|.\|.”) to space the dots more pleasantly on typesetters.</dd> 
<dt><b>\c</b></dt> 
<dd>End a text line without inserting space or attempting a break. Nothing on the input line after this escape sequence is formatted. <b>\c</b> is useful when three font styles are needed in a single word, as in a command synopsis.</dd>
<dd> <pre>.RB [ \-\-stylesheet=\c
.IR name ]
    </pre> </dd><dd><b>\c</b> also helps when changing font styles in <b>EX</b>/<b>EE</b> examples, since they are not filled.</dd>
<dd> <pre>.EX
$ \c
.B groff \-T utf8 \-Z \c
.I file \c
.B | grotty \-i
.EE
    </pre> </dd><dd>Normally, if filling is enabled, the formatter treats the end of a text line like a space. It checks for the end of a sentence, and <i>may</i> break the output line (if not, it inserts an adjustable space). If filling is disabled, the formatter <i>will</i> break the output line, as in <b>EX</b>/<b>EE</b> examples. The formatter interprets the next input line as usual, recognizing control lines, including macro calls (contrast with <b>\</b><i>newline</i>).</dd> 
 
<dd>The <b>\f</b> font selection escape sequence is an alternative to <b>\c</b>; see below. Using <b>\c</b> to continue a <b>TP</b> paragraph tag across multiple input lines renders incorrectly with <i>groff</i> 1.22.3, <i>mandoc</i> 1.14.1, older versions of these programs, and perhaps with some other formatters.</dd></dl>
<dl> 
<dt><b>\e</b></dt> 
<dd>Format the <i>roff</i> escape character on the output; widely used in man pages to render a backslash glyph. It works reliably as long as the “ec” request is not used, which should never happen in man pages, and it is slightly more portable than the more explicit <b>\[rs]</b> (“reverse solidus”) special character escape sequence.</dd> 
<dt><b>\fB</b>, <b>\fI</b>, <b>\fR</b>, <b>\fP</b></dt> 
<dd>Switch to bold, italic, roman, or back to the previous style, respectively. Either <b>\f</b> or <b>\c</b> is needed when three different font styles are required in a word.</dd>
<dd> <pre>.RB [ \-\-reference\-dictionary=\fI\,name\/\fP ]</pre> </dd> 
 
<dd> <pre>.RB [ \-\-reference\-dictionary=\c
.IR name ]
    </pre> </dd><dd>Style escape sequences may be more portable than <b>\c</b>. As shown above, it is up to you to account for italic corrections with “<b>\/</b>” and “<b>\,</b>”, which are themselves GNU extensions, if desired and if supported by your implementation.</dd> 
 
<dd><b>\fP</b> reliably returns to the style in use immediately preceding the previous <b>\f</b> escape sequence only if no sectioning, paragraph, example, or style macro calls have intervened.</dd> 
 
<dd>As long as at most two styles are needed in a word, style macros like <b>B</b> and <b>BI</b> usually result in more readable <i>roff</i> source than <b>\f</b> escape sequences do.</dd></dl>
<p>Several special characters are also widely portable. Except for <b>\-</b>, <b>\[em]</b>, and <b>\[ga]</b>, AT&amp;T <i>troff</i> did not consistently define the characters listed below, but its descendants, like DWB, Plan 9, or Solaris <i>troff</i>, can be made to support them by defining them in font description files, making them aliases of existing glyphs if necessary; see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5). <i>groff</i>'s extended notation for special characters, <b>\[</b><i>xx</i><b>]</b>, is also supported by <i><a href="/docs/linux/man/1-mandoc/">mandoc</a></i>(1), Heirloom Doctools <i>troff</i>, and <i>neatroff</i>, but not DWB, Plan 9, or Solaris <i>troff</i>s.</p>
<dl> 
<dt><b>\-</b></dt> 
<dd>Minus sign. <b>\-</b> produces the basic Latin hyphen-minus (U+002D) specifying Unix command-line options and frequently used in file names. “<b>-</b>” is a hyphen in <i>roff</i>; some output devices format it as U+2010 (hyphen).</dd> 
<dt><b>\[aq]</b></dt> 
<dd>Basic Latin neutral apostrophe. Some output devices format “<b>'</b>” as a right single quotation mark.</dd> 
<dt><b>\[oq]</b></dt> 
 
<dt><b>\[cq]</b></dt> 
<dd>Opening (left) and closing (right) single quotation marks. Use these for paired directional single quotes, ‘like this’.</dd> 
<dt><b>\[dq]</b></dt> 
<dd>Basic Latin quotation mark (double quote). Employ it in macro calls to work around interpretation of ‘<b>&quot;</b>’ as an argument delimiter.</dd>
<dd> <pre>.TP
.BI &quot;split \[dq]&quot; text \[dq]
    </pre> </dd></dl><dl> 
<dt><b>\[lq]</b></dt> 
 
<dt><b>\[rq]</b></dt> 
<dd>Left and right double quotation marks. Use these for paired directional double quotes, “like this”.</dd> 
<dt><b>\[em]</b></dt> 
<dd>Em dash. Use for an interruption—such as this one—in a sentence.</dd> 
<dt><b>\[en]</b></dt> 
<dd>En dash. Use to separate the ends of a range, as between numbers; for example, “the digits 1–9”.</dd> 
<dt><b>\[ga]</b></dt> 
<dd>Basic Latin grave accent. Some output devices format “<b>`</b>” as a left single quotation mark.</dd> 
<dt><b>\[ha]</b></dt> 
<dd>Basic Latin circumflex accent (“hat”). Some output devices format “<b>^</b>” as U+02C6 (modifier letter circumflex accent).</dd> 
<dt><b>\[rs]</b></dt> 
<dd>Reverse solidus (backslash). The backslash is the default escape character in the <i>roff</i> language, so it does not represent itself in output. Also see <b>\e</b> above.</dd> 
<dt><b>\[ti]</b></dt> 
<dd>Basic Latin tilde. Some output devices format “<b>~</b>” as U+02DC (small tilde).</dd>
</dl>
<p>For maximum portability, avoid escape sequences (including special characters) not listed above.</p> <h3>Hooks</h3>
<p>Two macros, both GNU extensions, are called internally by the <i>groff man</i> package to format page headers and footers and can be redefined by the administrator in a site's <i>man.local</i> file (see section “Files” below). The presentation of <b>TH</b> above describes the default headers and footers. Because these macros are hooks for <i>groff man</i> internals, man pages have no reason to call them. Such hook definitions typically consist of “sp” and “tl” requests. <b>PT</b> furthermore has the responsibility of emitting a PDF bookmark after writing the first page header in a document. Consult the existing implementations in <i>an.tmac</i> when drafting replacements.</p>
<dl> 
<dt><b>.BT</b></dt> 
<dd>Set the page footer text (“bottom trap”).</dd> 
<dt><b>.PT</b></dt> 
<dd>Set the page header text (“page trap”).</dd>
</dl>
<p>To remove a page header or footer entirely, define the appropriate macro as empty rather than deleting it.</p> <h3>Deprecated features</h3>
<p>Use of the following in man pages for public distribution is discouraged.</p>
<dl> 
<dt><b>.AT</b> [<b></b><i>system</i> [<i>release</i>]]</dt> 
<dd>Alter the footer for use with legacy AT&amp;T man pages, overriding any definition of the <i>footer-inside</i> argument to <b>TH</b>. This macro exists only to render man pages from historical systems.</dd>
<dd>The inside footer is populated per the value of <i>system.</i></dd></dl> <dl> 
<dt>3</dt> 
<dd>7th edition <i>(default)</i></dd> 
<dt>4</dt> 
<dd>System III</dd> 
<dt>5</dt> 
<dd>System V</dd>
<dd>The optional <i>release</i> argument specifies the release number, as in “System V Release 3”.</dd></dl>
<dl> 
<dt><b>.DT</b></dt> 
<dd>Reset tab stops to the default (every 0.5i [inches]).</dd>
<dd>Use of this presentation-oriented macro is deprecated. It translates poorly to HTML, under which exact space control and tabulation are not readily available. Thus, information or distinctions that you use tab stops to express are likely to be lost. If you feel tempted to change the tab stops such that calling this macro later to restore them is desirable, consider composing a table using <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1) instead.</dd></dl>
<dl> 
<dt><b>.OP</b><i> option-name</i><b></b> [<i>option-argument</i>]</dt> 
<dd>Indicate an optional command parameter called <i>option-name</i>, which is set in bold. If the option takes an argument, specify <i>option-argument</i> using a noun, abbreviation, or hyphenated noun phrase. If present, <i>option-argument</i> is preceded by a space and set in italics. Square brackets in roman surround both arguments.</dd>
<dd>Use of this quasi-semantic macro, an extension whose name originated in DWB <i>troff</i>, is deprecated; <i>groff</i>'s interface differs. Neither can easily be used to annotate options that take optional arguments or options whose arguments have internal structure (such as a mixture of literal and variable components). One could work around these limitations with font selection escape sequences, but font style alternation macros are preferable; they are more flexible and perform italic corrections on typesetters.</dd></dl>
<dl> 
<dt><b>.PD</b> [<b></b><i>vertical-space</i>]</dt> 
<dd>Configure the amount of vertical space between paragraphs or (sub)sections. The optional argument <i>vertical-space</i> specifies the amount; the default scaling unit is “v”. Without an argument, inter-paragraph spacing resets to its default value; see subsection “Horizontal and vertical spacing” above.</dd>
<dd>Use of this presentation-oriented macro is deprecated. It translates poorly to HTML, under which exact control of inter-paragraph spacing is not readily available. Thus, information or distinctions that you use <b>PD</b> to express are likely to be lost.</dd></dl>
<dl> 
<dt><b>.SB</b> [<i>text</i>]</dt> 
<dd>Set <i>text</i> in bold and (on typesetters) one point smaller than the default type size. Given no argument, <b>SB</b> plants a one-line input trap; text on the next line, which can be further formatted with a macro, is set smaller and in bold. Use of this macro, an extension originating in SunOS 4.0 <i>troff</i>, is deprecated. <b>SM</b> without an argument, followed immediately by “<b>B</b> <i>text</i>”, produces the same output more portably. The macros' order is interchangeable; put <i>text</i> with the latter.</dd>
<dd><i>Note:</i> terminals render <i>text</i> in bold at the normal size instead. Do not rely upon <b>SB</b> to communicate semantic information distinct from using bold style at normal size; it is hidden from readers using such devices.</dd></dl>
<dl> 
<dt><b>.UC</b> [<b></b><i>version</i>]</dt> 
<dd>Alter the footer for use with legacy BSD man pages, overriding any definition of the <i>footer-inside</i> argument to <b>TH</b>. This macro exists only to render man pages from historical systems.</dd>
<dd>The inside footer is populated per the value of <i>version.</i></dd></dl> <dl> 
<dt>3</dt> 
<dd>3rd Berkeley Distribution <i>(default)</i></dd> 
<dt>4</dt> 
<dd>4th Berkeley Distribution</dd> 
<dt>5</dt> 
<dd>4.2 Berkeley Distribution</dd> 
<dt>6</dt> 
<dd>4.3 Berkeley Distribution</dd> 
<dt>7</dt> 
<dd>4.4 Berkeley Distribution</dd>
</dl> <h3>History</h3>
<p><a href="mailto:m.douglas.mcilroy@dartmouth.edu">M. Douglas McIlroy</a> designed, implemented, and documented the AT&amp;T <i>man</i> macros for Unix Version 7 (1979) and employed them to edit Volume 1 of its <i>Programmer's Manual</i>, a compilation of all man pages supplied by the system. The package supported the macros listed in this page not described as extensions, except <b>P</b> and the deprecated <b>AT</b> and <b>UC</b>. It documented no registers and defined only <b>R</b> and <b>S</b> strings.</p>
<p><b>UC</b> appeared in 3BSD (1980). Unix System III (1980) introduced <b>P</b> and exposed the registers <b>IN</b> and <b>LL</b>, which had been internal to Seventh Edition Unix <i>man</i>. PWB/Unix 2.0 (1980) added the <b>Tm</b> string. 4BSD (1980) added <b>lq</b> and <b>rq</b> strings. SunOS 2.0 (1985) recognized <b>C</b>, <b>D</b>, <b>P</b>, and <b>X</b> registers. 4.3BSD (1986) added <b>AT</b> and <b>P</b>. Ninth Edition Unix (1986) introduced <b>EX</b> and <b>EE</b>. SunOS 4.0 (1988) added <b>SB</b>. Unix System V (1988) incorporated the <b>lq</b> and <b>rq</b> strings.</p>
<p>Except for <b>EX</b>/<b>EE</b>, James Clark implemented the foregoing features in early versions of <i>groff.</i> Later, <i>groff</i> 1.20 (2009) resurrected <b>EX</b>/<b>EE</b> and originated <b>SY</b>/<b>YS</b>, <b>TQ</b>, <b>MT</b>/<b>ME</b>, and <b>UR</b>/<b>UE</b>. Plan 9 from User Space's <i>troff</i> introduced <b>MR</b> in 2020, and incorporated the <b>lq</b> and <b>rq</b> strings in 2025. <br/>
</p> <h2>Options</h2>
<p>The following <i>groff</i> options set registers (with <b>-r</b>) and strings (with <b>-d</b>) recognized and used by the <i>man</i> macro package. To ensure rendering consistent with output device capabilities and reader preferences, man pages should never manipulate them.</p>
<dl> 
<dt><b>-dAD=</b><i>adjustment-mode</i></dt> 
<dd>Set line adjustment to <i>adjustment-mode,</i> which is typically “<b>b</b>” for adjustment to both margins (the default), or “<b>l</b>” for left alignment (ragged right margin). Any valid argument to <i>groff</i>'s “ad” request may be used. See <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7) for less-common choices.</dd> 
<dt><b>-rBP=</b><i>base-paragraph-inset</i></dt> 
<dd>Set the inset amount for ordinary paragraphs not within an <b>RS</b>/<b>RE</b> inset. The default is 5n.</dd> 
<dt><b>-rcR=1</b></dt> 
<dd>Enable continuous rendering. Output is not paginated; instead, one (potentially very long) page is produced. This is the default for terminal and HTML devices. Use <b>-rcR=0</b> to disable it on terminals; on HTML devices, it cannot be disabled.</dd> 
<dt><b>-rC1</b></dt> 
<dd>Number output pages consecutively, in strictly increasing sequence, rather than resetting the page number to 1 (or the value of register <b>P</b>) with each new <i>man</i> document.</dd> 
<dt><b>-rCHECKSTYLE=</b><i>n</i></dt> 
<dd>Report problems with usage of this macro package exhibited by the input at verbosity level <i>n</i>, where <i>n</i> is an integer in the range 0–3, inclusive; <b>0</b> disables the messages and is the default. This feature is a development and debugging aid for man page maintainers; the problems diagnosed, and range and meanings of the supported levels, are subject to change.</dd> 
<dt><b>-rCS=1</b></dt> 
<dd>Set section headings (the argument(s) to <b>SH</b>) in full capitals. This transformation is off by default because it discards lettercase distinctions.</dd> 
<dt><b>-rCT=1</b></dt> 
<dd>Set the man page identifier (the first argument to <b>TH</b>) in full capitals in headers and footers. This transformation is off by default because it discards lettercase distinctions.</dd> 
<dt><b>-rD1</b></dt> 
<dd>Enable double-sided layout, formatting footers for even and odd pages differently; see the description of <b>TH</b> in subsection “Document structure macros” above.</dd> 
<dt><b>-rFT=</b><i>footer-distance</i></dt> 
<dd>Set distance of the footer relative to the bottom of the page to <i>footer-distance;</i> this amount is always negative. At one half-inch above this location, the page text is broken before writing the footer. Ignored if continuous rendering is enabled. The default is “-0.5i - 1v”.</dd> 
<dt><b>-dHF=</b><i>heading-font</i></dt> 
<dd>Select the font used for section and subsection headings; the default is “<b>B</b>” (bold style of the default family). Any valid argument to <i>groff</i>'s “ft” request may be used. See <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7).</dd> 
<dt><b>-rHY=0</b></dt> 
<dd>Disable automatic hyphenation. Normally, it is enabled (1). The hyphenation mode is determined by the <i>groff</i> locale; see section “Localization“ of <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7).</dd> 
<dt><b>-rIN=</b><i>standard-indentation</i></dt> 
<dd>Set the default indentation amount used by <b>IP</b>, <b>TP</b>, and <b>HP</b>, and the inset amount used by <b>RS</b>. The default is 7n on terminals and 7.2n on typesetters. Use only integer multiples of unit “n” on terminals for consistent indentation.</dd> 
<dt><b>-rLL=</b><i>line-length</i></dt> 
<dd>Set line length; the default is 80n on terminals and 6.5i on typesetters.</dd> 
<dt><b>-rLT=</b><i>title-length</i></dt> 
<dd>Set the line length for titles. (“Titles” is the <i>roff</i> term for headers and footers.) By default, it is set to the line length (see <b>-rLL</b> above).</dd> 
<dt><b>-dMF=</b><i>man-page-topic-font</i></dt> 
<dd>Select the font used for man page identifiers in <b>TH</b> calls and topics named in <b>MR</b> calls; the default is “<b>I</b>” (italic style of the default family). Any valid argument to <i>groff</i>'s “ft” request may be used. If the <b>MF</b> string ends in “I”, the package assumes it to be an oblique typeface, and applies italic corrections before and after man page topics and identifiers.</dd> 
<dt><b>-rP</b><i>n</i></dt> 
<dd>Start enumeration of pages at <i>n</i>. The default is 1.</dd> 
<dt><b>-rPO=</b><i>page-offset</i></dt> 
<dd>Set page offset; the default is 0 on terminals and 1i on typesetters.</dd> 
<dt><b>-rS</b><i>type-size</i></dt> 
<dd>Use <i>type-size</i> for the document's body text; acceptable values are 10, 11, or 12 points. See subsection “Font style macros” above for the default.</dd> 
<dt><b>-rSN=</b><i>subsection-indentation</i></dt> 
<dd>Set indentation of subsection headings to <i>subsection-indentation.</i> The default is 3n.</dd> 
<dt><b>-rTS=</b><i>separation</i></dt> 
<dd>Require the given <i>separation</i> between a <b>TP</b> paragraph's tag and its body. The default is 2n.</dd> 
<dt><b>-rU0</b></dt> 
<dd>Disable generation of URI hyperlinks in output drivers capable of them, making the arguments to <b>MT</b> and <b>UR</b> calls visible as formatted text. <i><a href="/docs/linux/man/1-grohtml/">grohtml</a></i>(1), <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1), and <i><a href="/docs/linux/man/1-grotty/">grotty</a></i>(1) enable hyperlinks by default (the last only if not in its legacy output mode).</dd> 
<dt><b>-rX</b><i>p</i></dt> 
<dd>Number successors of page <i>p</i> as <i>p</i>a, <i>p</i>b, <i>p</i>c, and so forth. The register tracking the suffixed page letter uses format “a” (see the “af” request in <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7)). For example, the option <b>-rX2</b> produces the following page numbers: 1, 2, 2a, 2b, ..., 2aa, 2ab, and so on.</dd>
</dl> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/tmac/an.tmac</i></dt> 
<dd>Most <i>man</i> macros are defined in this file. It also loads extensions from <i>an-ext.tmac</i> (see below).</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/andoc.tmac</i></dt> 
<dd>This brief <i>groff</i> program detects whether the <i>man</i> or <i>mdoc</i> macro package is used by a document and loads the correct macro definitions, taking advantage of the fact that pages using them must call <b>TH</b> or <b>Dd</b>, respectively, before any other macros. A <i>man</i> program or a user typing, for example, “<b>groff -mandoc page.1</b>”, need not know which package the file <i>page.1</i> uses. Multiple man pages, in either format, can be handled; <i>andoc</i> reloads each macro package as necessary. Page-local redefinitions of names used by the <i>man</i> or <i>mdoc</i> packages prior to <b>TH</b> or <b>Dd</b> calls are “clobbered” by the reloading process. If you want to provide your own definition of an extension macro to ensure its availability, the <i>an-ext.tmac</i> entry below offers advice.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/an-ext.tmac</i></dt> 
<dd>Definitions of macros described above as extensions (and not deprecated) are contained in this file; in some cases, they are simpler versions of definitions appearing in <i>an.tmac</i>, and are ignored if the formatter is GNU <i>troff</i>. They are written to be compatible with AT&amp;T <i>troff</i> and permissively licensed—not copylefted. To reduce the risk of name space collisions, string and register names begin only with “<b>m</b>”. We encourage man page authors who are concerned about portability to legacy Unix systems to copy these definitions into their pages, and maintainers of <i>troff</i> implementations or work-alike systems that format man pages to re-use them. To ensure reliable rendering, define them after your page calls <b>TH</b>; see the discussion of <i>andoc.tmac</i> above. Further, it is wise to define such page-local macros (if at all) after the “Name” section to accommodate timid <i><a href="/docs/linux/man/8-makewhatis/">makewhatis</a></i>(8) or <i><a href="/docs/linux/man/8-mandb/">mandb</a></i>(8) implementations that easily give up scanning for indexing material.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/man.tmac</i></dt> 
<dd>is a wrapper enabling the package to be loaded with the option “<b>-m man</b>”.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/mandoc.tmac</i></dt> 
<dd>is a wrapper enabling <i>andoc.tmac</i> to be loaded with the option “<b>-m mandoc</b>”.</dd> 
<dt><i>/usr/share/groff/site-tmac/man.local</i></dt> 
<dd>Put site-local changes and customizations into this file.</dd>
</dl> 
<pre>.\&quot; Put only one space after the end of a sentence.
.ss 12 0 \&quot; See groff(7).
.\&quot; Keep pages narrow even on wide terminals.
.if n .if \n[LL]&gt;80n .nr LL 80n
</pre> <dl> 
 
<dd>On multi-user systems, it is more considerate to users whose preferences may differ from the administrator's to be less aggressive with such settings, or to permit their override with a user-specific <i>man.local</i> file. Place the requests below at the end of the site-local file to manifest courtesy.</dd>
</dl> <pre>.soquiet \V[XDG_CONFIG_HOME]/man.local
.soquiet \V[HOME]/.man.local
</pre>
<p>However, a security-sandboxed <i><a href="/docs/linux/man/1-man/">man</a></i>(1) program may lack permission to open such files.</p> <h2>Notes</h2>
<p>Some tips on composing and troubleshooting your man pages follow.</p>
<dl> 
<dt>•</dt> 
<dd>What's the difference between a man page topic and identifier?</dd> 
 
<dd>A single man page may document several related but distinct topics. For example, <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3) and <i><a href="/docs/linux/man/3-fprintf/">fprintf</a></i>(3) are often presented together. Moreover, multiple programming languages have functions named “printf”, and may document these in a man page. The identifier is intended to (with the section) uniquely identify a page on the system; it may furthermore correspond closely to the file name of the document.</dd> 
 
<dd>The <i><a href="/docs/linux/man/1-man/">man</a></i>(1) librarian makes access to man pages convenient by resolving topics to man page identifiers. Thus, you can type “<b>man fprintf</b>”, and other pages can refer to it, without knowing whether the installed document uses “printf”, “fprintf”, or even “c_printf” as its identifier.</dd> 
<dt>•</dt> 
<dd>Some ASCII characters look funny or copy and paste wrong.</dd> 
 
<dd>On devices with large glyph repertoires, like UTF-8-capable terminals and PDF, GNU <i>troff</i>, like AT&amp;T <i>troff</i> before it, maps several keycaps to code points outside the Unicode basic Latin range (historically “ASCII”) because that usually results in better typography in the general case. When documenting GNU/Linux command or C language syntax, however, this translation is sometimes not desirable.</dd> 
 
<dd> <table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>To get a “literal”...</b></td> <td style="text-align: center;"><b>...should be input.</b></td> </tr> <tr> <td style="text-align: right;">'</td> <td>\[aq]</td> </tr> <tr> <td style="text-align: right;">-</td> <td>\-</td> </tr> <tr> <td style="text-align: right;">\</td> <td>\[rs]</td> </tr> <tr> <td style="text-align: right;">^</td> <td>\[ha]</td> </tr> <tr> <td style="text-align: right;">`</td> <td>\[ga]</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">~</td> <td>\[ti]</td> </tr> </table> </dd> 
 
<dd>If a neutral double quote (&quot;) is needed in a macro argument, you can use <b>\[dq]</b> to get it. Do <i>not</i> use <b>\[aq]</b> for an ordinary apostrophe (as in “can't”) or <b>\-</b> for an ordinary hyphen (as in “word-aligned”).</dd> 
<dt>•</dt> 
<dd>Do I ever need to use an empty macro argument (&quot;&quot;)?</dd> 
 
<dd>Probably not. When this seems necessary, often a shorter or clearer alternative is available.</dd>
</dl> <table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Instead of...</b></td> <td style="text-align: center;"><b>...should be considered.</b></td> </tr> <tr style="border-bottom-style: solid;"> <td>.TP &quot;&quot;</td> <td>.TP</td> </tr> <tr style="border-bottom-style: solid;"> <td>.BI &quot;&quot; <i>italic-text bold-text</i></td> <td>.IB <i>italic-text bold-text</i></td> </tr> <tr style="border-bottom-style: solid;"> <td>.TH foo 1 &quot;&quot; &quot;foo 1.2.3&quot;</td> <td>.TH foo 1 <i>yyyy</i>-<i>mm</i>-<i>dd</i> &quot;foo 1.2.3&quot;</td> </tr> <tr style="border-bottom-style: solid;"> <td>.IP &quot;&quot; 4n</td> <td>.IP</td> </tr> <tr> <td>.IP &quot;&quot; 4n</td> <td>.RS 4n</td> </tr> <tr> <td><i>paragraph</i></td> <td>.P</td> </tr> <tr> <td>...</td> <td><i>paragraph</i></td> </tr> <tr style="border-bottom-style: solid;"> <td>...</td> <td>.RE</td> </tr> <tr> <td>.B one two &quot;&quot; three</td> <td>.B one two three</td> </tr>
</table> <dl> 
 
<dd>In the title heading (<b>TH</b>), the date of the page's last revision is more important than packaging information; it should not be omitted. Ideally, a page maintainer keeps both up to date.</dd> 
 
<dd><b>IP</b> is sometimes ill-understood and misused, especially when no mark argument is supplied—an indentation argument is not required. By setting an explicit indentation, you may be overriding the reader's preference as set with the <b>-rIN</b> option. If your page renders adequately without one, use the simpler form. If you need to indent multiple (unmarked) paragraphs, consider setting an inset region with <b>RS</b> and <b>RE</b> instead.</dd> 
 
<dd>In the last example, the empty argument does have a subtly different effect than its suggested replacement: the empty argument causes an additional space character to be interpolated between the arguments “two” and “three”—but it is a regular breaking space, so it can be discarded at the end of an output line. It is better not to be subtle, particularly with space, which can be overlooked in source and rendered forms.</dd> 
<dt>•</dt> 
<dd><b>RS</b> doesn't indent relative to my indented paragraph.</dd> 
 
<dd>The <b>RS</b> macro determines the <i>inset amount,</i> the position at which an <i>ordinary</i> paragraph (<b>P</b> and its synonyms) is set; the value of the <b>IN</b> register determines its default amount. This register also determines the default indentation used by <b>IP</b>, <b>TP</b>, and <b>HP</b>. To create an inset relative to an indented paragraph, call <b>RS</b> repeatedly until an acceptable indentation is achieved, or give <b>RS</b> an indentation argument that is at least as much as the paragraph's indentation amount relative to an adjacent ordinary (<b>P</b>) paragraph.</dd> 
 
<dd>Another approach to tagged paragraphs places an <b>RS</b> call immediately after the tag; this also forces a break regardless of the tag's width, which some authors prefer. Follow-up paragraphs under the tag can then be set with <b>P</b> instead of <b>IP</b>. Remember to use <b>RE</b> to end the indented region before starting the next tagged paragraph (at the appropriate nesting level).</dd> 
<dt>•</dt> 
<dd><b>RE</b> doesn't move the inset back to the expected level.</dd> 
 
<dd><b>RE</b> takes an inset <i>level</i> as an argument, unlike <b>RS</b>'s inset <i>amount.</i> “<b>.RE 1</b>” goes to the level before any <b>RS</b> macros were called, <b>RE 2</b> goes to the level of the first <b>RS</b> call you made, and so forth. If you desire symmetry in your macro calls, simply issue one <b>RE</b> without an argument for each <b>RS</b> that precedes it.</dd> 
 
<dd>The <b>SH</b> and <b>SS</b> sectioning macros clear relative insets; <b>RE</b> calls have no effect until <b>RS</b> is used again.</dd> 
<dt>•</dt> 
<dd>Do I need to keep typing the indentation in a series of <b>IP</b> calls?</dd> 
 
<dd>Not if you don't want to change it. Review subsection “Horizontal and vertical spacing” above.</dd> 
 
<dd> <table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Instead of...</b></td> <td style="text-align: center;"><b>...should be considered.</b></td> </tr> <tr> <td>.IP \[bu] 4n</td> <td>.IP \[bu] 4n</td> </tr> <tr> <td><i>paragraph</i></td> <td><i>paragraph</i></td> </tr> <tr> <td>.IP \[bu] 4n</td> <td>.IP \[bu]</td> </tr> <tr style="border-bottom-style: solid;"> <td><i>another-paragraph</i></td> <td><i>another-paragraph</i></td> </tr> </table> </dd> 
<dt>•</dt> 
<dd>Why doesn't the package provide a string to insert an ellipsis?</dd> 
 
<dd>Examples of ellipsis usage are shown above, in subsection “Synopsis macros”. The idiomatic <i>roff</i> ellipsis is three dots (periods) with thin space escape sequences <b>\|</b> internally separating them. Since dots both begin control lines and are candidate end-of-sentence characters, however, it is sometimes necessary to prefix and/or suffix an ellipsis with the dummy character escape sequence <b>\&amp;</b>. That fact stands even if a string is defined to contain the sequence; further, if the string ends with <b>\&amp;</b>, end-of-sentence detection is defeated when you use the string at the end of an actual sentence. (Ending a sentence with an ellipsis is often poor style, but not always.) A hypothetical string <b>EL</b> that contained an ellipsis, but not the trailing dummy character <b>\&amp;</b>, would then need to be suffixed with the latter when not ending a sentence.</dd> 
 
<dd> <table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Instead of...</b></td> <td style="text-align: center;"><b>...do this.</b></td> </tr> <tr> <td>.ds EL \&amp;.\|.\|.</td> <td>Arguments are</td> </tr> <tr> <td>Arguments are</td> <td>.IR src-file\~ .\|.\|.\&amp;</td> </tr> <tr> <td>.IR src-file\~ \*(EL\&amp;</td> <td>.IR dest-dir .</td> </tr> <tr style="border-bottom-style: solid;"> <td>.IR dest-dir .</td> </tr> </table> </dd> 
 
<dd>The first column practices a false economy; the savings in typing is offset by the cost of obscuring even the suggestion of an ellipsis to a casual reader of the source document, and reduced portability to non-<i>roff</i> man page formatters that cannot handle string definitions.</dd> 
 
<dd>Unicode defines an ellipsis code point, and some fonts have an ellipsis glyph, which some man pages have accessed non-portably with the font-dependent <b>\N</b> escape sequence. We discourage their use; on terminals, they may crowd the dots into a half-width character cell, and do not render at all if the output device lacks the glyph. In synopses, missing ellipses can mislead the reader. Dots and space are universally supported.</dd> 
<dt>•</dt> 
<dd>When and how should I use quotation marks?</dd> 
 
<dd>As noted above in subsection “Font style macros”, apply quotation marks to “brief specimens of literal text, such as article titles, inline examples, mentions of individual characters or short strings, and (sub)section headings in man pages”. Multi-word literals, such as Unix commands with arguments, when set inline (as opposed to displayed between <b>EX</b> and <b>EE</b>), should be quoted to ensure that the boundaries of the literal are clear even when the material is stripped of font styling by, for example, copy-and-paste operations. <i>groff</i>, Heirloom Doctools <i>troff</i>, <i>neatroff</i>, and <i>mandoc</i> support all of the special characters <b>\[oq]</b>, <b>\[cq]</b>, <b>\[lq]</b>, <b>\[rq]</b>, <b>\[aq]</b>, and <b>\[dq]</b> described in subsection “Portability” above. DWB, Plan 9, and Solaris <i>troff</i>s do not. Interpolating the strings <b>\*(lq</b> and <b>\*(rq</b> portably yields directional double quotation marks, if available, in all these formatters (though <i>neatroff</i> does not supply a <i>man</i> macro package), but they cannot reliably be used in macro arguments.</dd> 
 
<dd>Obtaining directional single quotation marks is more of a challenge. Historically, man pages used <b>`</b> and <b>',</b> which <i>troff</i> rendered on typesetters as ‘ and ’, exclusively for them. However, in recent years, some distributors of <i>groff</i> have chosen to override the meanings of these characters in man pages, remapping them to their Unicode Basic Latin code points. Unfortunately, <b>`</b> and <b>'</b> are the <i>only</i> reliable means of obtaining directional single quotation marks in AT&amp;T <i>troff</i>; in that implementation, often no special character escape sequences exist to obtain them. Further, AT&amp;T <i>troff</i>'s special character identifiers, like its font names, were device-specific. To achieve quotation portably in man pages rendered both by AT&amp;T and more modern <i>troff</i>s, consider adding a preamble to your page after the <b>TH</b> call as follows.</dd>
</dl>  <pre>.ie \n(.g \{\
.  ds oq \[oq]\&quot;
.  ds cq \[cq]\&quot;
.\}
.el \{\
.  ds oq `\&quot;
.  ds cq '\&quot;
.\}
</pre> <p>You must then use the <b>\*</b> escape sequence to interpolate the quotation mark strings.</p>
 <pre>The command
.RB \*(oq &quot;while !\&amp; git pull; do sleep 10; done&quot; \*(cq
retries an update from the repository until it succeeds.
</pre> <p>If this procedure seems complex, petition your distributor to revert their remapping of the ` and ' characters.</p> <dl> 
<dt>•</dt> 
<dd>Escape sequences of the form <b>\[</b><i>xx</i><b>]</b> don't format correctly.</dd> 
 
<dd>The <b>\[</b><i>xx</i><b>]</b> special character escape sequence is a GNU <i>troff</i> extension also supported by <i>mandoc,</i> Heirloom Doctools <i>troff,</i> and <i>neatroff.</i> DWB, Plan 9, and Solaris <i>troff</i>s don't implement it. If your man page requires portability to these formatters, spell such escape sequences as “<b>\(</b><i>xx</i>”; no closing parenthesis is used. <i>xx</i> must be exactly two characters; <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7) lists portable special character identifiers.</dd>
</dl> <h2>Authors</h2>
<p>James Clark wrote the initial GNU implementation of the <i>man</i> macro package. Later, <a href="mailto:wl@gnu.org">Werner Lemberg</a> supplied the <b>S</b>, <b>LT</b>, and <b>cR</b> registers, the last a 4.3BSD-Reno <i><a href="/docs/linux/man/7-mdoc/">mdoc</a></i>(7) feature. <a href="mailto:kollar@alltel.net">Larry Kollar</a> added the <b>FT</b>, <b>HY</b>, and <b>SN</b> registers; the <b>HF</b> string; and the <b>PT</b> and <b>BT</b> macros in <i>groff</i> 1.19 (2003). Lemberg and <a href="mailto:esr@thyrsus.com">Eric S. Raymond</a> contributed <b>EX</b>/<b>EE</b>, <b>MT</b>/<b>ME</b>, <b>UR</b>/<b>UE</b>, <b>TQ</b>, and an early version of the <b>SY</b>/<b>YS</b> macros to <i>groff</i> 1.20 (2009). <a href="mailto:g.branden.robinson@gmail.com">G. Branden Robinson</a> implemented the <b>AD</b> and <b>MF</b> strings; <b>CS</b>, <b>CT</b>, and <b>U</b> registers; and the <b>MR</b> macro for <i>groff</i> 1.23 (2023), and the <b>BP</b>, <b>PO</b>, and <b>TS</b> registers and a revised implementation of the <b>SY</b>/<b>YS</b> macros for <i>groff</i> 1.24 (2026).</p>
<p><a href="mailto:sgk@debian.org">Susan G. Kleinmann</a> wrote the initial version of this document for the Debian GNU/Linux system. Lemberg imported it to <i>groff.</i> He and Robinson revised and updated it. Raymond and Robinson documented the extension macros. Raymond also originated the portability section, to which <a href="mailto:schwarze@usta.de">Ingo Schwarze</a> contributed most of the material on escape sequences.</p> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1), <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1), and <i><a href="/docs/linux/man/1-refer/">refer</a></i>(1) are preprocessors used with man pages. <i><a href="/docs/linux/man/1-man/">man</a></i>(1) describes the man page librarian on your system. <i><a href="/docs/linux/man/7-groff_mdoc/">groff_mdoc</a></i>(7) details the <i>groff</i> version of BSD's alternative macro package for man pages.</p>
<p><i><a href="/docs/linux/man/7-groff_man/">groff_man</a></i>(7), <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7), <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7)</p>
