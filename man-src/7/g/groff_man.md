---
title: "groff_man(7)"
name: "groff_man"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff_man/"
description: "groff_man – compose manual pages with GNU roff"
---

<p>groff_man - compose manual pages with GNU <i>roff</i></p> <h2>Synopsis</h2>
<table> <tr> <td><code>groff -man</code></td> <td>[<i>option </i>...] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>groff -m man</code></td> <td>[<i>option </i>...] [<i>file </i>...]</td> </tr>
</table><h2>Description</h2>
<p>The GNU implementation of the <i>man</i> macro package is part of the <i>groff</i> document formatting system. It is used to compose manual pages (“man pages”) like the one you are reading. This document presents the macros thematically; for those needing only a quick reference, the following table lists them alphabetically, with references to appropriate subsections below.</p>
<p>Readers who are not already experienced <i>groff</i> users should consult <i>groff_man_style</i>(7), an expanded version of this document, for additional explanations and advice. It covers only those concepts required for man page document maintenance, and not the full breadth of the <i>groff</i> typesetting system.</p>
 <table> <tr style="border-bottom-style: solid;"> <td>Macro</td> <td>Meaning</td> <td>Subsection</td> </tr> <tr> <td><b>.B</b></td> <td>Bold</td> <td>Font style macros</td> </tr> <tr> <td><b>.BI</b></td> <td>Bold, italic alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.BR</b></td> <td>Bold, roman alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.EE</b></td> <td>Example end</td> <td>Document structure macros</td> </tr> <tr> <td><b>.EX</b></td> <td>Example begin</td> <td>Document structure macros</td> </tr> <tr> <td><b>.HP</b></td> <td>Begin hanging paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.I</b></td> <td>Italic</td> <td>Font style macros</td> </tr> <tr> <td><b>.IB</b></td> <td>Italic, bold alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.IP</b></td> <td>Indented paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.IR</b></td> <td>Italic, roman alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.LP</b></td> <td>Begin paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.ME</b></td> <td>Mail-to end</td> <td>Hyperlink macros</td> </tr> <tr> <td><b>.MR</b></td> <td>Man page cross reference</td> <td>Hyperlink macros</td> </tr> <tr> <td><b>.MT</b></td> <td>Mail-to start</td> <td>Hyperlink macros</td> </tr> <tr> <td><b>.P</b></td> <td>Begin paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.PP</b></td> <td>Begin paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.RB</b></td> <td>Roman, bold alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.RE</b></td> <td>Relative inset end</td> <td>Document structure macros</td> </tr> <tr> <td><b>.RI</b></td> <td>Roman, italic alternating</td> <td>Font style macros</td> </tr> <tr> <td><b>.RS</b></td> <td>Relative inset start</td> <td>Document structure macros</td> </tr> <tr> <td><b>.SH</b></td> <td>Section heading</td> <td>Document structure macros</td> </tr> <tr> <td><b>.SM</b></td> <td>Small</td> <td>Font style macros</td> </tr> <tr> <td><b>.SS</b></td> <td>Subsection heading</td> <td>Document structure macros</td> </tr> <tr> <td><b>.SY</b></td> <td>Synopsis start</td> <td>Synopsis macros</td> </tr> <tr> <td><b>.TH</b></td> <td>Title heading</td> <td>Document structure macros</td> </tr> <tr> <td><b>.TP</b></td> <td>Tagged paragraph</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.TQ</b></td> <td>Supplemental paragraph tag</td> <td>Paragraphing macros</td> </tr> <tr> <td><b>.UE</b></td> <td>URI end</td> <td>Hyperlink macros</td> </tr> <tr> <td><b>.UR</b></td> <td>URI start</td> <td>Hyperlink macros</td> </tr> <tr> <td><b>.YS</b></td> <td>Synopsis end</td> <td>Synopsis macros</td> </tr>
</table> <p>We discuss other macros (<b>AT</b>, <b>DT</b>, <b>OP</b>, <b>PD</b>, <b>SB</b>, and <b>UC</b>) in subsection “Deprecated features” below.</p>
<p>Throughout Unix documentation, a manual entry is referred to simply as a “man page”, regardless of its length, without gendered implication, and irrespective of the macro package selected for its composition.</p> <h3>Macro reference preliminaries</h3>
<p>A tagged paragraph describes each macro. We present coupled pairs together, as with <b>EX</b> and <b>EE</b>. If you require an empty macro argument, specify it as a pair of neutral double quotes (<b>&quot;&quot;</b>). Most macro arguments are formatted as text in the output; exceptions are noted.</p> <h3>Document structure macros</h3>
<p>Document structure macros organize a man page's content. All of them break the output line. <b>TH</b> (title heading) identifies the document as a man page and configures the page headers and footers. Section headings (<b>SH</b>), one of which is mandatory and many of which are conventionally expected, facilitate location of material by the reader and aid the man page writer to discuss all essential aspects of the topics presented. Subsection headings (<b>SS</b>) are optional and permit sections that grow long to develop in a controlled way. Many technical discussions benefit from examples; lengthy ones, especially those reflecting multiple lines of input to or output from the system, are usefully bracketed by <b>EX</b> and <b>EE</b>. When none of the foregoing meets a structural demand, use <b>RS</b>/<b>RE</b> to inset a region within a (sub)section.</p>
<dl> 
<dt><b>.TH</b><i> identifier section</i><b> </b>[<i>footer-middle</i> [<i>footer-inside</i> [<i>header-middle</i>]]]</dt> 
<dd>Break the page, reset the page number to 1 (unless the <b>-rC1</b> option is given), and use the arguments to populate the page header and footer. Together, <i>identifier</i> and the <i>section</i> of the manual to which it belongs can uniquely identify a <i>man</i> document on the system. See <i><a href="/docs/linux/man/1-man/">man</a></i>(1) or <i><a href="/docs/linux/man/1-intro/">intro</a></i>(1) for the manual sectioning applicable to your system. <i>identifier</i> and <i>section</i> are positioned at the left and right in the header; the latter is set after the former, in parentheses and without space. <i>footer-middle</i> is centered in the footer. By default, <i>footer-inside</i> is positioned at the bottom left. Use of the double-sided layout option <b>-rD1</b> places <i>footer-inside</i> at the bottom left on recto (odd-numbered) pages, and the bottom right on verso (even-numbered) pages. By default, the outside footer is the page number. Use of the continuous-rendering option <b>-rcR=1</b> replaces it with <i>identifier</i> and <i>section,</i> as in the header. <i>header-middle</i> is centered in the header. If <i>section</i> is an integer between 1 and 9 (inclusive), there is no need to specify <i>header-middle;</i> <i>an.tmac</i> supplies text for it. If <i>identifier</i> or <i>footer-inside</i> would overrun the space available in the header and/or footer, this package may abbreviate them with ellipses. <i>groff man</i> suppresses headers and footers in HTML output.</dd>
<dd>A valid <i>man</i> document calls <b>TH</b> only once, early in the file, prior to any other macro calls.</dd></dl>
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
<dd>Ninth Edition Unix introduced the <b>EX</b> and <b>EE</b> extensions. Documenter's Workbench (DWB), Heirloom Doctools, and Plan 9 <i>troff</i>s, and <i>mandoc</i> (since 1.12.2) support them. Solaris <i>troff</i> does not.</dd></dl>
<dl> 
<dt><b>.RS</b> [<b></b><i>inset-amount</i>]</dt> 
<dd>Start new relative inset. <i>man</i> saves any current inset amount and moves right by: <i>inset-amount,</i> if specified; the <i>indentation</i> amount of the preceding <b>IP</b>, <b>TP</b>, or <b>HP</b> macro call if no (sub-)sectioning or ordinary paragraphing macro has intervened; or the amount of the <b>IN</b> register. <b>RS</b> calls can nest; each increments by 1 the <i>level</i> used by <b>RE</b>. The level prior to any <b>RS</b> call is 1.</dd> 
<dt><b>.RE</b> [<b></b><i>inset-level</i>]</dt> 
<dd>End a relative inset, reducing it to that of <i>inset-level</i> (or by 1 if not specified) and restoring the corresponding inset amount.</dd>
</dl> <h3>Paragraphing macros</h3>
<p>These macros break the output line. An <i>ordinary</i> paragraph (<b>P</b>) indents all output lines by the same amount. A hanging paragraph (<b>HP</b>) is a cosmetic variant of <b>P</b> with a hanging indent. Definition lists frequently occur in man pages; these can be set as <i>tagged paragraphs,</i> which have one (<b>TP</b>) or more (<b>TQ</b>) leading tags followed by a paragraph that has an additional indentation. The indented paragraph (<b>IP</b>) macro can continue the indented content of a narrative started with <b>TP</b>, or present an itemized or ordered list. If a paragraphing macro has been called since <b>SH</b> or <b>SS</b>, all except <b>TQ</b> follow the break with vertical space (in an amount configured by the deprecated <b>PD</b> macro); see subsection “Horizontal and vertical spacing” below. Except for <b>TQ</b>, these macros reset the type size, hyphenation, and adjustment to (configured) defaults, and the font style to roman. <br/>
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
<dt><b>.TQ</b></dt> 
<dd>Set an additional tag for a paragraph tagged with <b>TP</b>, planting a one-line input trap as with <b>TP</b>.</dd>
<dd><b>TQ</b> is a GNU extension supported by Heirloom Doctools <i>troff</i> (since Git snapshot 151218) and <i>mandoc</i> (since 1.14.5) but not by DWB, Plan 9, or Solaris <i>troff</i>s.</dd></dl>
<dl> 
<dt><b>.IP </b>[<i>mark</i> [<i>indentation</i>]]</dt> 
<dd>Set an indented paragraph with an optional mark. Arguments, if present, are handled as with <b>TP</b>, except that the <i>mark</i> argument to <b>IP</b> cannot include a macro call, and the tag separation amount stored in the <b>TS</b> register is not enforced.</dd>
</dl> <h3>Synopsis macros</h3>
<p>Use <b>SY</b> and <b>YS</b> to summarize syntax using familiar Unix conventions. Heirloom Doctools <i>troff</i> (since Git snapshot 151218) and <i>mandoc</i> (since 1.14.5) support these GNU extensions; DWB, Plan 9, and Solaris <i>troff</i>s do not.</p>
<dl> 
<dt><b>.SY </b><i>keyword </i>[<i>suffix</i>]</dt> 
<dd>Begin synopsis. Adjustment and automatic hyphenation are disabled. If <b>SY</b> has already been called without a corresponding <b>YS</b>, a break is performed. <i>keyword</i> and any <i>suffix</i> are set in bold. When <i>suffix</i> is present, the package sets the next word after it without intervening space. If a break is required in subsequent text (up to a paragraphing, sectioning, or <b>YS</b> macro call), lines after the first are indented. Unless the previous synopsis's indentation is reused (see <b>YS</b> below), output lines after the first indent by the width of the pending output line up to the end of <i>keyword</i> plus a space, if <i>keyword</i> is the only argument, and up to the end of <i>suffix</i> otherwise.</dd> 
<dt><b>.YS </b>[<i>reuse-indentation</i>]</dt> 
<dd>End synopsis, breaking the line and restoring indentation, adjustment, and hyphenation to their previous states. If an argument is given, the indentation corresponding to the previous <b>SY</b> call is reused by the next <b>SY</b> call instead of being computed.</dd>
</dl> <h3>Hyperlink macros</h3>
<p>Man page cross references are best presented with <b>MR</b>. Mark email addresses with <b>MT</b>/<b>ME</b> and other sorts of URI with <b>UR</b>/<b>UE</b>. To hyperlink text, terminals and pager programs must support ECMA-48 OSC 8 escape sequences (see <i><a href="/docs/linux/man/1-grotty/">grotty</a></i>(1)). When device support is unavailable or disabled with the <b>U</b> register (see section “Options” below), <i>groff man</i> renders these URIs between angle brackets (<b>⟨ ⟩</b>) after the linked text.</p>
<p><b>MT</b>, <b>ME</b>, <b>UR</b>, and <b>UE</b> are GNU extensions supported by Heirloom Doctools <i>troff</i> (since Git snapshot 151218) and <i>mandoc</i> (<b>UR</b>/<b>UE</b> since 1.12.3; <b>MT</b>/<b>ME</b> since 1.14.2) but not by DWB, Plan 9 (original), or Solaris <i>troff</i>s. Plan 9 from User Space's <i>troff</i> implements <b>MR</b>. <br/>
</p>
<p>Prepare arguments to <b>MR</b>, <b>MT</b>, and <b>UR</b> for typesetting; they can appear in the output. Use special character escape sequences to encode Unicode basic Latin characters where necessary, particularly the hyphen-minus.</p>
<dl> 
<dt><b>.MR</b><i> topic</i> [<i>manual-section</i> [<i>trailing-text</i>]]</dt> 
<dd><i>(since </i>groff<i> 1.23)</i> Set a man page cross reference as “<i>topic</i><b>(</b><i>manual-section</i><b>)</b>”. If <i>manual-section</i> is absent, the package omits the surrounding parentheses. If <i>trailing-text</i> (typically punctuation) is specified, it follows the closing parenthesis without intervening space. Hyphenation is disabled while the cross reference is set. <i>topic</i> is set in the font specified by the <b>MF</b> string. If <i>manual-section</i> is present, the cross reference hyperlinks to a URI of the form “<b>man:</b><i>topic</i>(<i>manual-section</i>)”.</dd> 
<dt><b>.MT</b><i> address</i></dt> 
 
<dt><b>.ME</b> [<b></b><i>trailing-text</i>]</dt> 
<dd>Identify <i>address</i> as an RFC 6068 <i>addr-spec</i> for a “mailto:” URI with the text between the two macro calls as the link text. An argument to <b>ME</b> is placed after the link text without intervening space. <i>address</i> may not be visible in the rendered document if hyperlinks are enabled and supported by the output driver. If they are not, <i>address</i> is set in angle brackets after the link text and before <i>trailing-text.</i> If hyperlinking is enabled but there is no link text, <i>address</i> is formatted and hyperlinked <i>without</i> angle brackets, except when <i>address</i> appears as a <b>TP</b> paragraph tag.</dd> 
<dt><b>.UR</b><i> uri</i></dt> 
 
<dt><b>.UE</b> [<b></b><i>trailing-text</i>]</dt> 
<dd>Identify <i>uri</i> as an RFC 3986 URI hyperlink with the text between the two macro calls as the link text. An argument to <b>UE</b> is placed after the link text without intervening space. <i>uri</i> may not be visible in the rendered document if hyperlinks are enabled and supported by the output driver. If they are not, <i>uri</i> is set in angle brackets after the link text and before <i>trailing-text.</i> If hyperlinking is enabled but there is no link text, <i>uri</i> is formatted and hyperlinked <i>without</i> angle brackets, except when <i>uri</i> appears as a <b>TP</b> paragraph tag.</dd>
</dl>
<p>If a <b>UR</b>/<b>UE</b> or <b>MT</b>/<b>ME</b> pair occurs in a <b>TP</b> tag and hyperlinking is unavailable, <i>groff man</i> sets the link target at the beginning of the indented paragraph, not as part of the tag, unless there is no link text.</p> <h3>Font style macros</h3>
<p>The <i>man</i> macro package is limited in its font styling options, offering only <b>bold</b> (<b>B</b>), <i>italic</i> (<b>I</b>), and roman. Italic text may instead render underscored on terminals. <b>SM</b> sets text at a smaller type size, which differs visually from regular-sized text only on typesetters. The macros <b>BI</b>, <b>BR</b>, <b>IB</b>, <b>IR</b>, <b>RB</b>, and <b>RI</b> set their odd- and even-numbered arguments as text in the alternating styles their names indicate, with no space separating them.</p>
<p>The default type size and family for typesetters is 10-point Times, except on the <b>X75-12</b> and <b>X100-12</b> devices where the type size is 12 points. The default style is roman.</p>
<dl> 
<dt><b>.B</b> [<i>text</i>]</dt> 
<dd>Set <i>text</i> in bold. Given no argument, <b>B</b> plants a one-line input trap; text on the next line, which can be further formatted with a macro, is set in bold.</dd> 
<dt><b>.I</b> [<i>text</i>]</dt> 
<dd>Set <i>text</i> in an italic or oblique face. Given no argument, <b>I</b> plants a one-line input trap; text on the next line, which can be further formatted with a macro, is set in an italic or oblique face.</dd> 
<dt><b>.SM</b> [<i>text</i>]</dt> 
<dd>Set <i>text</i> one point smaller than the default type size on typesetters. Given no argument, <b>SM</b> plants a one-line input trap; text on the next line, which can be further formatted with a macro, is set smaller.</dd>
</dl>
<p>Unlike the above font style macros, the font style alternation macros below set no input traps; they must be given arguments to have effect. They apply italic corrections as appropriate.</p>
<dl> 
<dt><b>.BI</b><i> bold-text italic-text </i><b></b>...</dt> 
<dd>Set each argument in bold and italics, alternately.</dd> 
<dt><b>.BR</b><i> bold-text roman-text </i><b></b>...</dt> 
<dd>Set each argument in bold and roman, alternately.</dd> 
<dt><b>.IB</b><i> italic-text bold-text </i><b></b>...</dt> 
<dd>Set each argument in italics and bold, alternately.</dd> 
<dt><b>.IR</b><i> italic-text roman-text </i><b></b>...</dt> 
<dd>Set each argument in italics and roman, alternately.</dd> 
<dt><b>.RB</b><i> roman-text bold-text </i><b></b>...</dt> 
<dd>Set each argument in roman and bold, alternately.</dd> 
<dt><b>.RI</b><i> roman-text italic-text </i><b></b>...</dt> 
<dd>Set each argument in roman and italics, alternately.</dd>
</dl> <h3>Horizontal and vertical spacing</h3>
<p>The package sets all text inboard of the left edge of the output medium by the amount of the <i>page offset;</i> see register <b>PO</b> in section “Options” below. Headers, footers (both set with <b>TH</b>), and section headings (<b>SH</b>) lie at the page offset. <i>groff</i> <i>man</i> indents subsection headings (<b>SS</b>) by the amount in the <b>SN</b> register.</p>
<p>Ordinary paragraphs not within an <b>RS</b>/<b>RE</b> inset region are inset by the amount stored in the <b>BP</b> register; see section “Options” below. The <b>IN</b> register configures the default indentation amount used by <b>RS</b> (as the <i>inset-amount</i>), <b>IP</b>, <b>TP</b>, and <b>HP</b>; an overriding argument is a number plus an optional scaling unit. If no scaling unit is given, the <i>man</i> package assumes “n”. An indentation specified in a call to <b>IP</b>, <b>TP</b>, or <b>HP</b> persists until (1) another of these macros is called with an <i>indentation</i> argument, or (2) <b>SH</b>, <b>SS</b>, or <b>P</b> or its synonyms is called; these clear the indentation entirely.</p>
<p>Several macros insert vertical space: <b>SH</b>, <b>SS</b>, <b>TP</b>, <b>P</b> (and its synonyms), <b>IP</b>, and <b>HP</b>. They then enable <i>no-space mode;</i> see <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7). The default inter-section and inter-paragraph spacing is 1v for terminals and 0.4v for typesetters. (The deprecated macro <b>PD</b> can change this vertical spacing, but we discourage its use.) Between <b>EX</b> and <b>EE</b> calls, the inter-paragraph spacing is 1v regardless of output device.</p> <h3>Registers</h3>
<p>Registers are described in section “Options” below. They can be set not only on the command line but in the site <i>man.local</i> file as well; see section “Files” below.</p> <h3>Strings</h3>
<p>The following strings are defined for use in man pages. None of these is necessary in a contemporary man page; see <i>groff_man_style</i>(7). <i>groff man</i> supports others for configuration of rendering parameters; see section “Options” below.</p>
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
</dl> <h3>Hooks</h3>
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
<dd>Reset tab stops to the default (every 0.5i).</dd>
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
<dd>Set the line length for titles. By default, it is set to the line length (see <b>-rLL</b> above).</dd> 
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
<dd>Number successors of page <i>p</i> as <i>p</i>a, <i>p</i>b, <i>p</i>c, and so forth. The register tracking the suffixed page letter uses format “a” (see the “af” request in <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7)).</dd>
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
</dl> <h2>Authors</h2>
<p>James Clark wrote the initial GNU implementation of the <i>man</i> macro package. Later, <a href="mailto:wl@gnu.org">Werner Lemberg</a> supplied the <b>S</b>, <b>LT</b>, and <b>cR</b> registers, the last a 4.3BSD-Reno <i><a href="/docs/linux/man/7-mdoc/">mdoc</a></i>(7) feature. <a href="mailto:kollar@alltel.net">Larry Kollar</a> added the <b>FT</b>, <b>HY</b>, and <b>SN</b> registers; the <b>HF</b> string; and the <b>PT</b> and <b>BT</b> macros in <i>groff</i> 1.19 (2003). Lemberg and <a href="mailto:esr@thyrsus.com">Eric S. Raymond</a> contributed <b>EX</b>/<b>EE</b>, <b>MT</b>/<b>ME</b>, <b>UR</b>/<b>UE</b>, <b>TQ</b>, and an early version of the <b>SY</b>/<b>YS</b> macros to <i>groff</i> 1.20 (2009). <a href="mailto:g.branden.robinson@gmail.com">G. Branden Robinson</a> implemented the <b>AD</b> and <b>MF</b> strings; <b>CS</b>, <b>CT</b>, and <b>U</b> registers; and the <b>MR</b> macro for <i>groff</i> 1.23 (2023), and the <b>BP</b>, <b>PO</b>, and <b>TS</b> registers and a revised implementation of the <b>SY</b>/<b>YS</b> macros for <i>groff</i> 1.24 (2026).</p>
<p><a href="mailto:sgk@debian.org">Susan G. Kleinmann</a> wrote the initial version of this document for the Debian GNU/Linux system. Lemberg imported it to <i>groff.</i> He and Robinson revised and updated it. Raymond and Robinson documented the extension macros.</p> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1), <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1), and <i><a href="/docs/linux/man/1-refer/">refer</a></i>(1) are preprocessors used with man pages. <i><a href="/docs/linux/man/1-man/">man</a></i>(1) describes the man page librarian on your system. <i><a href="/docs/linux/man/7-groff_mdoc/">groff_mdoc</a></i>(7) details the <i>groff</i> version of BSD's alternative macro package for man pages.</p>
<p><i>groff_man_style</i>(7), <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7), <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7)</p>
