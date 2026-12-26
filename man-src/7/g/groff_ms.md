---

title: "groff_ms(7)"
name: "groff_ms"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff_ms/"
description: "groff_ms – GNU roff manuscript macro package for formatting documents"
---

<p>groff_ms - GNU <i>roff</i> manuscript macro package for formatting documents</p> <h2>Synopsis</h2>
<table> <tr> <td><code>groff -ms</code></td> <td>[<i>option </i>...] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>groff -m ms</code></td> <td>[<i>option </i>...] [<i>file </i>...]</td> </tr>
</table><h2>Description</h2>
<p>The GNU implementation of the <i>ms</i> macro package is part of the <i>groff</i> document formatting system. The <i>ms</i> package is suitable for the composition of letters, memoranda, reports, and books.</p>
<p>These <i>groff</i> macros support cover page and table of contents generation, automatically numbered headings, several paragraph styles, a variety of text styling options, footnotes, and multi-column page layouts. <i>ms</i> supports the <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1), <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1), <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1), and <i><a href="/docs/linux/man/1-refer/">refer</a></i>(1) preprocessors for inclusion of tables, mathematical equations, diagrams, and consistently formatted bibliographic citations.</p>
<p><i>groff ms</i> is mostly compatible with the documented interface and behavior of AT&amp;T Unix Version 7 <i>ms</i>. It recreates most extensions from 4.2BSD (Berkeley) and Research Tenth Edition Unix.</p> <h2>Document structure</h2>
<p>The <i>ms</i> macro package expects a certain amount of structure: a well-formed document contains at least one paragraphing or heading macro call. To compose a simple document from scratch, begin it by calling <b>LP</b> or <b>PP</b>. Organize longer documents as follows.</p>
<dl> 
<dt><b>Document type</b></dt> 
<dd>Calling the <b>RP</b> macro at the beginning of your document puts the document description (see below) on a cover page. Otherwise, <i>ms</i> places this information on the first page, followed immediately by the body text. Some document types found in other <i>ms</i> implementations are specific to AT&amp;T or Berkeley, and are not supported in <i>groff ms</i>.</dd> 
<dt><b>Format and layout</b></dt> 
<dd>By setting registers and strings, you can configure your document's typeface, margins, spacing, headers and footers, and footnote arrangement. See subsection “Document control settings” below.</dd> 
<dt><b>Document description</b></dt> 
<dd>A document description consists of any of: a title, one or more authors' names and affiliated institutions, an abstract, and a date or other identifier. See subsection “Document description macros” below.</dd> 
<dt><b>Body text</b></dt> 
<dd>The main matter of your document follows its description (if any). <i>ms</i> supports highly structured text consisting of paragraphs interspersed with multi-level headings (chapters, sections, subsections, and so forth) and augmented by lists, footnotes, tables, diagrams, and similar material. The preponderance of subsections below covers these matters.</dd> 
<dt><b>Table of contents</b></dt> 
<dd>Macros enable the collection of entries for a table of contents (or index) as the material they discuss appears in the document. A macro call at the end of the document emits the collected entries. This material necessarily follows the rest of the text since GNU <i>troff</i> is a single-pass formatter; it cannot determine the page number of a division of the text until it has been set and output. Since <i>ms</i> output was designed for the production of hard copy, the traditional procedure was to manually relocate the pages containing the table of contents between the cover page and the body text. Today, page resequencing is more often done in the digital domain. An index works similarly, but because it typically needs to be sorted after collection, its preparation requires separate processing.</dd>
</dl> <h3>Document control settings</h3>
<p>The following tables list the document control registers, strings, and special characters. For any parameter whose default is unsatisfactory, define it before calling any <i>ms</i> macro other than <b>RP</b>.</p>

<table> <tr> <td colspan="4" style="text-align: center;"><b>Margin settings</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Parameter</b></td> <td style="text-align: center;"><b>Definition</b></td> <td style="text-align: center;"><b>Effective</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>\n[PO]</td> <td>Page offset (left margin)</td> <td>next page</td> <td>1i (0)</td> </tr> <tr> <td>\n[LL]</td> <td>Line length</td> <td>next paragraph</td> <td>6.5i (65n)</td> </tr> <tr> <td>\n[LT]</td> <td>Title line length</td> <td>next paragraph</td> <td>6.5i (65n)</td> </tr> <tr> <td>\n[HM]</td> <td>Top (header) margin</td> <td>next page</td> <td>1i</td> </tr> <tr style="border-bottom-style: solid;"> <td>\n[FM]</td> <td>Bottom (footer) margin</td> <td>next page</td> <td>1i</td> </tr>
</table>

<table> <tr> <td colspan="4" style="text-align: center;"><b>Titles (headers, footers)</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Parameter</b></td> <td style="text-align: center;"><b>Definition</b></td> <td style="text-align: center;"><b>Effective</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>\*[LH]</td> <td>Left header text</td> <td>next header</td> <td><i>empty</i></td> </tr> <tr> <td>\*[CH]</td> <td>Center header text</td> <td>next header</td> <td>-\n[%]-</td> </tr> <tr> <td>\*[RH]</td> <td>Right header text</td> <td>next header</td> <td><i>empty</i></td> </tr> <tr> <td>\*[LF]</td> <td>Left footer text</td> <td>next footer</td> <td><i>empty</i></td> </tr> <tr> <td>\*[CF]</td> <td>Center footer text</td> <td>next footer</td> <td><i>empty</i></td> </tr> <tr style="border-bottom-style: solid;"> <td>\*[RF]</td> <td>Right footer text</td> <td>next footer</td> <td><i>empty</i></td> </tr>
</table>

<table> <tr> <td colspan="4" style="text-align: center;"><b>Text settings</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Parameter</b></td> <td style="text-align: center;"><b>Definition</b></td> <td style="text-align: center;"><b>Effective</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>\n[PS]</td> <td>Point (type) size</td> <td>next paragraph</td> <td>10p</td> </tr> <tr> <td>\n[VS]</td> <td>Vertical spacing (leading)</td> <td>next paragraph</td> <td>12p</td> </tr> <tr> <td>\n[HY]</td> <td>Hyphenation mode</td> <td>next paragraph</td> <td>6</td> </tr> <tr style="border-bottom-style: solid;"> <td>\*[FAM]</td> <td>Font family</td> <td>next paragraph</td> <td>T</td> </tr>
</table>

<table> <tr> <td colspan="4" style="text-align: center;"><b>Paragraph settings</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Parameter</b></td> <td style="text-align: center;"><b>Definition</b></td> <td style="text-align: center;"><b>Effective</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>\n[PI]</td> <td>Indentation</td> <td>next paragraph</td> <td>5n</td> </tr> <tr> <td>\n[PD]</td> <td>Paragraph distance (spacing)</td> <td>next paragraph</td> <td>0.3v (1v)</td> </tr> <tr> <td>\n[QI]</td> <td>Quotation indentation</td> <td>next paragraph</td> <td>5n</td> </tr> <tr style="border-bottom-style: solid;"> <td>\n[PORPHANS]</td> <td># of initial lines kept</td> <td>next paragraph</td> <td>1</td> </tr>
</table>

<table> <tr> <td colspan="4" style="text-align: center;"><b>Heading settings</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Parameter</b></td> <td style="text-align: center;"><b>Definition</b></td> <td style="text-align: center;"><b>Effective</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>\n[PSINCR]</td> <td>Point (type) size increment</td> <td>next heading</td> <td>1p</td> </tr> <tr> <td>\n[GROWPS]</td> <td>Size increase depth limit</td> <td>next heading</td> <td>0</td> </tr> <tr> <td>\n[HORPHANS]</td> <td># of following lines kept</td> <td>next heading</td> <td>1</td> </tr> <tr style="border-bottom-style: solid;"> <td>\*[SN-STYLE]</td> <td>Numbering style (alias)</td> <td>next heading</td> <td>\*[SN-DOT]</td> </tr>
</table>
<p><b>\*[SN-STYLE]</b> can alternatively be made an alias of <b>\*[SN-NO-DOT]</b> with the <b>als</b> request.</p>

<table> <tr> <td colspan="4" style="text-align: center;"><b>Footnote settings</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Parameter</b></td> <td style="text-align: center;"><b>Definition</b></td> <td style="text-align: center;"><b>Effective</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>\n[FI]</td> <td>Indentation</td> <td>next footnote</td> <td>2n</td> </tr> <tr> <td>\n[FF]</td> <td>Format</td> <td>next footnote</td> <td>0</td> </tr> <tr> <td>\n[FPS]</td> <td>Point (type) size</td> <td>next footnote</td> <td>\n[PS]-2p</td> </tr> <tr> <td>\n[FVS]</td> <td>Vertical spacing (leading)</td> <td>next footnote</td> <td>\n[FPS]+2p</td> </tr> <tr> <td>\n[FPD]</td> <td>Paragraph distance (spacing)</td> <td>next footnote</td> <td>\n[PD]/2</td> </tr> <tr style="border-bottom-style: solid;"> <td>\*[FR]</td> <td>Line length ratio</td> <td><i>special</i></td> <td>11/12</td> </tr>
</table>

<table> <tr> <td colspan="4" style="text-align: center;"><b>Display settings</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Parameter</b></td> <td style="text-align: center;"><b>Definition</b></td> <td style="text-align: center;"><b>Effective</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>\n[DD]</td> <td>Display distance (spacing)</td> <td><i>special</i></td> <td>0.5v (1v)</td> </tr> <tr style="border-bottom-style: solid;"> <td>\n[DI]</td> <td>Display indentation</td> <td><i>special</i></td> <td>0.5i</td> </tr>
</table>

<table> <tr> <td colspan="4" style="text-align: center;"><b>Other settings</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Parameter</b></td> <td style="text-align: center;"><b>Definition</b></td> <td style="text-align: center;"><b>Effective</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>\n[MINGW]</td> <td>Minimum gutter width</td> <td>next page</td> <td>2n</td> </tr> <tr> <td>\n[TC-MARGIN]</td> <td>TOC page number margin width</td> <td>next <b>PX</b> call</td> <td>\w'000'</td> </tr> <tr style="border-bottom-style: solid;"> <td>\[TC-LEADER]</td> <td>TOC leader character</td> <td>next <b>PX</b> call</td> <td>.\h'1m'</td> </tr>
</table>
<p>For entries marked “<i>special</i>” in the “Effective” column, see the discussion in the applicable section below. The <b>PO</b>, <b>LL</b>, and <b>LT</b> register defaults vary by output device and paper format; the values shown are for typesetters using U.S. letter paper, and then terminals. See section “Paper format” of <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1). The <b>PD</b> and <b>DD</b> registers use the larger value if the vertical motion quantum of the output device is too coarse for the smaller one; usually, this is the case only for output to terminals. The “gutter” affected by <b>\n[MINGW]</b> is the gap between columns in multiple-column page arrangements. The <b>TC-MARGIN</b> register and <b>TC-LEADER</b> special character affect the formatting of tables of contents assembled by the <b>XS</b>, <b>XA</b>, and <b>XE</b> macros.</p> <h3>Document description macros</h3>
<p>Define information describing the document by calling the macros below in the order shown; <b>DA</b> or <b>ND</b> can be called to set the document date (or other identifier) at any time before (a) the abstract, if present, or (b) its information is required in a header or footer. Use of these macros is optional, except that <b>TL</b> is mandatory if any of <b>RP</b>, <b>AU</b>, <b>AI</b>, or <b>AB</b> is called, and <b>AE</b> is mandatory if <b>AB</b> is called.</p>
<dl> 
<dt><b>.RP </b>[<b>no-repeat-info</b>] [<b>no-renumber</b>]</dt> 
<dd>Use the “report” (AT&amp;T: “released paper”) format for your document, creating a separate cover page. The default arrangement is to place most of the document description (title, author names and institutions, and abstract, but not the date) at the top of the first page. If the optional <b>no-repeat-info</b> argument is given, <i>ms</i> produces a cover page but does not repeat any of its information subsequently (but see the <b>DA</b> macro below regarding the date). Normally, <b>RP</b> sets the page number following the cover page to 1. Specifying the optional <b>no-renumber</b> argument suppresses this alteration. Optional arguments can occur in any order. <i>ms</i> recognizes <b>no</b> as a synonym of <b>no-repeat-info</b> to maintain AT&amp;T compatibility. Options other than <b>no</b> are GNU extensions.</dd> 
<dt><b>.TL</b></dt> 
<dd>Specify the document title. <i>ms</i> collects text on input lines following this call into the title until reaching <b>AU</b>, <b>AB</b>, or a heading or paragraphing macro call.</dd> 
<dt><b>.AU</b></dt> 
<dd>Specify an author's name. <i>ms</i> collects text on input lines following this call into the author's name until reaching <b>AI</b>, <b>AB</b>, another <b>AU</b>, or a heading or paragraphing macro call. Call it repeatedly to specify multiple authors.</dd> 
<dt><b>.AI</b></dt> 
<dd>Specify the preceding author's institutional affiliation. An <b>AU</b> call is usefully followed by at most one <b>AI</b> call; if there are more, the last <b>AI</b> call controls. <i>ms</i> collects text on input lines following this call into the author's institution until reaching <b>AU</b>, <b>AB</b>, or a heading or paragraphing macro call.</dd> 
<dt><b>.DA</b> [<i>x</i> ...]</dt> 
<dd>Typeset the current date, or any arguments <i>x</i>, in the center footer, and, if <b>RP</b> is also called, left-aligned at the end of the document description on the cover page.</dd> 
<dt><b>.ND</b> [<i>x</i> ...]</dt> 
<dd>Typeset the current date, or any arguments <i>x</i>, if <b>RP</b> is also called, left-aligned at the end of the document description on the cover page. This is <i>groff ms</i>'s default.</dd> 
<dt><b>.AB </b>[<b>no</b>]</dt> 
<dd>Begin the abstract. <i>ms</i> collects text on input lines following this call into the abstract until reaching an <b>AE</b> call. By default, <i>ms</i> places the word “ABSTRACT” centered and in italics above the text of the abstract. The optional argument “<b>no</b>” suppresses this heading.</dd> 
<dt><b>.AE</b></dt> 
<dd>End the abstract.</dd>
</dl> <h3>Text settings</h3>
<p>The <b>FAM</b> string, a GNU extension, sets the font family for body text; the default is “<b>T</b>”. The <b>PS</b> and <b>VS</b> registers set the type size and vertical spacing (distance between text baselines), respectively. The font family and type size are ignored on terminals. Set these parameters before the first call of a heading, paragraphing, or (non-date) document description macro to apply them to headers, footers, and (for <b>FAM</b>) footnotes. <br/>
</p>
<p>The <b>HY</b> register defines the automatic hyphenation mode used with the <b>hy</b> request. Setting <b>\n[HY]</b> to <b>0</b> disables automatic hyphenation. This is a Research Tenth Edition Unix extension.</p> <h3>Typographical symbols</h3>
<p><i>ms</i> provides a few strings to obtain typographical symbols not easily entered with the keyboard. These and many others are available as special character escape sequences—see <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7).</p>
<dl> 
<dt><b>\*[-]</b></dt> 
<dd>Interpolate an em dash.</dd> 
<dt><b>\*[Q]</b></dt> 
 
<dt><b>\*[U]</b></dt> 
<dd>Interpolate typographer's quotation marks where available, and neutral double quotes otherwise. <b>\*[Q]</b> is the left quote and <b>\*[U]</b> the right.</dd>
</dl> <h3>Paragraphs</h3>
<p>Paragraphing macros <i>break</i>, or terminate, any pending output line so that a new paragraph can begin. Several paragraph types are available, differing in how indentation applies to them: to left, right, or both margins; to the first output line of the paragraph, all output lines, or all but the first. These calls insert vertical space in the amount stored in the <b>PD</b> register, except at page or column breaks, or adjacent to displays.</p>
<p>The <b>PORPHANS</b> register defines the minimum number of initial lines of any paragraph that must be kept together to avoid isolated lines at the bottom of a page. If a new paragraph starts close to the bottom of a page, and there is insufficient space to accommodate <b>\n[PORPHANS]</b> lines before an automatic page break, <i>groff ms</i> forces a page break before formatting the paragraph. This is a GNU extension.</p>
<dl> 
<dt><b>.LP</b></dt> 
<dd>Set a paragraph without any (additional) indentation.</dd> 
<dt><b>.PP</b></dt> 
<dd>Set a paragraph with a first-line left indentation in the amount stored in the <b>PI</b> register.</dd> 
<dt><b>.IP</b> [<i>mark</i> [<i>width</i>]]</dt> 
<dd>Set a paragraph with a left indentation. The optional <i>mark</i> is not indented, is useful in the construction of lists, and is empty by default. <i>width</i> overrides the indentation amount in <b>\n[PI]</b>; its default unit is “<b>n</b>”. Once specified, <i>width</i> applies to further <b>IP</b> calls until specified again or a heading or different paragraphing macro is called.</dd> 
<dt><b>.QP</b></dt> 
<dd>Set a paragraph indented from both left and right margins by <b>\n[QI]</b>.</dd> 
<dt><b>.QS</b></dt> 
 
<dt><b>.QE</b></dt> 
<dd>Begin (<b>QS</b>) and end (<b>QE</b>) a region where each paragraph is indented from both margins by <b>\n[QI]</b>. The text between <b>QS</b> and <b>QE</b> can be structured further by use of other paragraphing macros.</dd> 
<dt><b>.XP</b></dt> 
<dd>Set an “exdented” paragraph—one with a left indentation of <b>\n[PI]</b> on every line <i>except</i> the first (also known as a hanging indent). This is a Berkeley extension.</dd>
</dl> <h3>Headings</h3>
<p>Use headings to create a hierarchical structure for your document. The <i>ms</i> macros print headings in <b>bold</b> using the same font family and, by default, type size as the body text. Headings are available with and without automatic numbering. Text on input lines following the macro call becomes the heading's title. Call a paragraphing macro to end the heading text and start the section's content.</p>
<dl> 
<dt><b>.NH</b> [<i>depth</i>]</dt> 
<dd>Set an automatically numbered heading. <i>ms</i> produces a numbered heading in the form <i>a</i>.<i>b</i>.<i>c</i>..., to any level desired, with the numbering of each depth increasing automatically and being reset to zero when a more significant depth is increased. “<b>1</b>” is the most significant or coarsest division of the document. Only non-zero values are output. If <i>depth</i> is omitted, <i>ms</i> assumes “<b>1</b>”. If you specify <i>depth</i> such that an ascending gap occurs relative to the previous <b>NH</b> call—that is, you “skip a depth”, as by “<b>.NH 1</b>” and then “<b>.NH 3</b>”, <i>groff ms</i> emits a warning on the standard error stream.</dd> 
<dt><b>.NH S </b><i>heading-depth-index </i>...</dt> 
<dd>Alternatively, you can give <b>NH</b> a first argument of “<b>S</b>”, followed by integers to number the heading depths explicitly. Further automatic numbering, if used, resumes using the specified indices as their predecessors. This feature is a Berkeley extension.</dd>
</dl>
<p>After <b>NH</b> is called, the assigned number is made available in the strings <b>SN-DOT</b> (as it appears in a printed heading with default formatting, followed by a terminating period) and <b>SN-NO-DOT</b> (with the terminating period omitted). These, and <b>SN-STYLE</b>, are GNU extensions.</p>
<p>You can control the style used to print numbered headings by defining an appropriate alias for the string <b>SN-STYLE</b>. By default, <b>\*[SN-STYLE]</b> is aliased to <b>\*[SN-DOT]</b>. If you prefer to omit the terminating period from numbers appearing in numbered headings, you may alias it to <b>\*[SN-NO-DOT]</b>. Any such change in numbering style becomes effective from the next use of <b>NH</b> following redefinition of the alias for <b>\*[SN-STYLE]</b>. The formatted number of the current heading is available in <b>\*[SN]</b> (a feature first documented by Berkeley); this string facilitates its inclusion in, for example, table captions, equation labels, and <b>XS</b>/<b>XA</b>/<b>XE</b> table of contents entries.</p>
<dl> 
<dt><b>.SH</b> [<i>depth</i>]</dt> 
<dd>Set an unnumbered heading. The optional <i>depth</i> argument is a GNU extension indicating the heading depth corresponding to the <i>depth</i> argument of <b>NH</b>. It matches the type size at which the heading is set to that of a numbered heading at the same depth when the <b>\n[GROWPS]</b> and <b>\n[PSINCR]</b> heading size adjustment mechanism is in effect.</dd>
</dl>
<p>The <b>PSINCR</b> register defines an increment in type size to be applied to a heading at a lesser depth than that specified in <b>\n[GROWPS]</b>. The value of <b>\n[PSINCR]</b> should be specified in points with the “<b>p</b>” scaling unit and may include a fractional component.</p>
<p>The <b>GROWPS</b> register defines the heading depth above which the type size increment set by <b>\n[PSINCR]</b> becomes effective. For each heading depth less than the value of <b>\n[GROWPS]</b>, the type size is increased by <b>\n[PSINCR]</b>. Setting <b>\n[GROWPS]</b> to a value less than 2 disables the incremental heading size feature.</p>
<p>In other words, if the value of <b>GROWPS</b> register is greater than the <i>depth</i> argument to a <b>NH</b> or <b>SH</b> call, the type size of a heading produced by these macros increases by <b>\n[PSINCR]</b> units over <b>\n[PS]</b> multiplied by the difference of <b>\n[GROWPS]</b> and <i>depth</i>. <b>GROWPS</b> and <b>PSINCR</b> are GNU extensions.</p>
<p>In <i>groff ms,</i> the <b>NH</b> and <b>SH</b> macros consult the <b>HORPHANS</b> register to prevent the output of isolated headings at the bottom of a page; it specifies the minimum number of lines of the subsequent paragraph that must be kept on the same page as the heading. If insufficient space remains on the current page to accommodate the heading and this number of lines of paragraph text, <i>groff ms</i> forces a page break before setting the heading. Any display macro call or <i>tbl</i>, <i>pic</i>, or <i>eqn</i> region between the heading and the subsequent paragraph suppresses this grouping. This is a GNU extension.</p> <h3>Typeface and decoration</h3>
<p>The <i>ms</i> macros provide a variety of ways to style text. Attend closely to the ordering of arguments labeled <i>pre</i> and <i>post,</i> which is not intuitive. Support for <i>pre</i> arguments is a GNU extension.</p>
<dl> 
<dt><b>.B</b> [<i>text</i> [<i>post</i> [<i>pre</i>]]]</dt> 
<dd>Style <i>text</i> in bold, followed by <i>post</i> in the previous font style without intervening space, and preceded by <i>pre</i> similarly. Without arguments, <i>ms</i> styles subsequent text in bold until the next paragraphing, heading, or no-argument typeface macro call.</dd> 
<dt><b>.R</b> [<i>text</i> [<i>post</i> [<i>pre</i>]]]</dt> 
<dd>As <b>B</b>, but use the roman style (upright text of normal weight) instead of bold. Argument recognition is a GNU extension.</dd> 
<dt><b>.I</b> [<i>text</i> [<i>post</i> [<i>pre</i>]]]</dt> 
<dd>As <b>B</b>, but use an italic or oblique style instead of bold.</dd> 
<dt><b>.BI</b> [<i>text</i> [<i>post</i> [<i>pre</i>]]]</dt> 
<dd>As <b>B</b>, but use a bold italic or bold oblique style instead of upright bold. This is a Research Tenth Edition Unix extension.</dd> 
<dt><b>.CW</b> [<i>text</i> [<i>post</i> [<i>pre</i>]]]</dt> 
<dd>As <b>B</b>, but use a constant-width (monospaced) roman typeface instead of bold. This is a Research Tenth Edition Unix extension.</dd> 
<dt><b>.BX</b> [<i>text</i>]</dt> 
<dd>Typeset <i>text</i> and draw a box around it. On terminals, reverse video is used instead. If you want <i>text</i> to contain space, use unbreakable space or horizontal motion escape sequences (<b>\~</b>, <b>\</b><i>space</i>, <b>\^</b>, <b>\|</b>, <b>\0</b>, or <b>\h</b>).</dd> 
<dt><b>.UL</b> [<i>text</i> [<i>post</i>]]</dt> 
<dd>Typeset <i>text</i> with an underline. On terminals, <i>text</i> is bracketed with underscores (“_”). <i>post,</i> if present, is set after <i>text</i> with no intervening space.</dd> 
<dt><b>.LG</b></dt> 
<dd>Set subsequent text in larger type (2 points larger than the current size) until the next type size, paragraphing, or heading macro call. Call the macro multiple times to enlarge the type size further.</dd> 
<dt><b>.SM</b></dt> 
<dd>Set subsequent text in smaller type (2 points smaller than the current size) until the next type size, paragraphing, or heading macro call. Call the macro multiple times to reduce the type size further.</dd> 
<dt><b>.NL</b></dt> 
<dd>Set subsequent text at the normal type size (<b>\n[PS]</b>).</dd>
</dl>
<p>When <i>pre</i> is used, a hyphenation control escape sequence <b>\%</b> that would ordinarily start <i>text</i> must start <i>pre</i> instead.</p>
<p><i>groff ms</i> also offers strings to begin and end super- and subscripting. These are GNU extensions.</p>
<dl> 
<dt><b>\*{</b></dt> 
 
<dt><b>\*}</b></dt> 
<dd>Begin and end superscripting, respectively.</dd> 
<dt><b>\*&lt;</b></dt> 
 
<dt><b>\*&gt;</b></dt> 
<dd>Begin and end subscripting, respectively.</dd>
</dl> <h3>Indented regions</h3>
<p>You can indent a region of text while otherwise formatting it normally. Such indented regions can be nested.</p>
<dl> 
<dt><b>.RS</b></dt> 
<dd>Begin a region where headings, paragraphs, and displays are indented (further) by <b>\n[PI]</b>.</dd> 
<dt><b>.RE</b></dt> 
<dd>End the (next) most recent indented region.</dd>
</dl> <h3>Keeps, boxed keeps, and displays</h3>
<p>On occasion, you may want to <i>keep</i> several lines of text, or a region of a document, together on a single page, preventing an automatic page break within certain boundaries. This can cause a page break to occur earlier than it normally would.</p>
<p>You can alternatively specify a <i>floating keep:</i> if a keep cannot fit on the current page, <i>ms</i> holds it, allowing text following the keep (in the source document) to fill in the remainder of the current page. When the page breaks by reaching its bottom or by <b>bp</b> request, <i>ms</i> puts the floating keep at the beginning of the next page.</p>
<dl> 
<dt><b>.KS</b></dt> 
<dd>Begin a keep.</dd> 
<dt><b>.KF</b></dt> 
<dd>Begin a floating keep.</dd> 
<dt><b>.KE</b></dt> 
<dd>End (floating) keep.</dd>
</dl>
<p>As an alternative to the keep mechanism, the <b>ne</b> request forces a page break if there is not at least the amount of vertical space specified in its argument remaining on the page. <br/>
</p>
<p>A <i>boxed keep</i> has a frame drawn around it.</p>
<dl> 
<dt><b>.B1</b></dt> 
<dd>Begin a keep with a box drawn around it.</dd> 
<dt><b>.B2</b></dt> 
<dd>End boxed keep.</dd>
</dl>
<p>Boxed keep macros cause breaks; to box words within a line, recall <b>BX</b> in section “Highlighting” above. <i>ms</i> draws box lines close to the text they enclose so that they are usable within paragraphs. When boxing entire paragraphs thus, you may improve their appearance by calling <b>B1</b> after the first paragraphing macro, and invoking the <b>sp</b> request before calling <b>B2</b>.</p>
<p>If you want a boxed keep to float, enclose the <b>B1</b> and <b>B2</b> calls within a pair of <b>KF</b> and <b>KE</b> calls. <br/>
</p>
<p><i>Displays</i> turn off filling; lines of verse or program code are shown with their lines broken as in the source document without requiring <b>br</b> requests between lines. Displays can be kept on a single page or allowed to break across pages. The <b>DS</b> macro begins a kept display of the layout specified in its first argument; non-kept displays are begun with dedicated macros corresponding to their layout.</p>
<dl> 
<dt><b>.DS L</b></dt> 
 
<dt><b>.LD</b></dt> 
<dd>Begin (<b>DS</b>: kept) left-aligned display.</dd> 
<dt><b>.DS</b> [<b>I</b> [<i>indent</i>]]</dt> 
 
<dt><b>.ID</b> [<i>indent</i>]</dt> 
<dd>Begin (<b>DS</b>: kept) display indented by <i>indent</i> if specified, <b>\n[DI]</b> otherwise.</dd> 
<dt><b>.DS B</b></dt> 
 
<dt><b>.BD</b></dt> 
<dd>Begin (<b>DS</b>: kept) block display: the entire display is left-aligned, but indented such that the longest line in the display is centered on the page.</dd> 
<dt><b>.DS C</b></dt> 
 
<dt><b>.CD</b></dt> 
<dd>Begin (<b>DS</b>: kept) centered display: each line in the display is centered.</dd> 
<dt><b>.DS R</b></dt> 
 
<dt><b>.RD</b></dt> 
<dd>Begin (<b>DS</b>: kept) right-aligned display. This is a GNU extension.</dd> 
<dt><b>.DE</b></dt> 
<dd>End any display.</dd>
</dl>
<p><i>groff ms</i> inserts the distance stored in <b>\n[DD]</b> before and after each pair of display macros; this is a Berkeley extension. This distance replaces any adjacent inter-paragraph distance or subsequent spacing prior to a section heading. The <b>DI</b> register is a GNU extension; its value is an indentation applied to displays created with <b>DS</b> and <b>ID</b> without arguments, to “<b>.DS I</b>” without an indentation argument, and to equations set with “<b>.EQ I</b>”. Changes to either register take effect at the next display boundary.</p> <h3>Tables, figures, equations, and references</h3>
<p><i>ms</i> often sees use with the <i>tbl</i>, <i>pic</i>, <i>eqn</i>, and <i>refer</i> preprocessors. <i>groff ms</i> applies the <b>\n[DD]</b> distance to regions of the document preprocessed with <i>eqn</i>, <i>pic</i>, and <i>tbl</i>. Mark text meant for preprocessors by enclosing it in pairs of tokens as follows, with nothing between the dot and the macro name. Preprocessors match these tokens only at the start of an input line. The formatter interprets them as macro calls.</p>
<dl> 
<dt><b>.TS</b> [<b>H</b>]</dt> 
 
<dt><b>.TE</b></dt> 
<dd>Demarcate a table to be processed by the <i>tbl</i> preprocessor. The optional <b>H</b> argument instructs <i>ms</i> to repeat table rows (often column headings) at the top of each new page the table spans, if applicable; calling the <b>TH</b> macro marks the end of such rows. <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1) provides a comprehensive reference to the preprocessor and offers examples of its use.</dd> 
<dt><b>.PS </b><i>h v</i></dt> 
 
<dt><b>.PE</b></dt> 
 
<dt><b>.PF</b></dt> 
<dd><b>PS</b> marks the start of a <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1) preprocessor diagram; either of <b>PE</b> or <b>PF</b> ends it, the latter with “flyback” to the vertical position at its top. <i>h</i> and <i>v</i> are the horizontal and vertical dimensions of the picture; <i>pic</i> supplies them automatically.</dd> 
<dt><b>.EQ</b> [<i>align</i> [<i>label</i>]]</dt> 
 
<dt><b>.EN</b></dt> 
<dd>Demarcate mathematics to be processed by the <i>eqn</i> preprocessor. <i>ms</i> centers the equation by default; <i>align</i> can be <b>C</b>, <b>L</b>, or <b>I</b> to (explicitly) center, left-align, or indent it by <b>\n[DI]</b>, respectively. <i>ms</i> right-aligns any <i>label</i>. See <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1).</dd> 
<dt><b>.[</b></dt> 
 
<dt><b>.]</b></dt> 
<dd>Demarcate a bibliographic citation to be processed by the <i>refer</i> preprocessor. <i><a href="/docs/linux/man/1-refer/">refer</a></i>(1) provides a comprehensive reference to the preprocessor and the format of its bibliographic database.</dd>
</dl>
<p>When <i>refer</i> emits collected references (as might be done on a “Works Cited” page), it interpolates the string <b>\*[REFERENCES]</b> as an unnumbered heading (<b>.SH</b>). <br/>
</p>
<p>Attempting to place a multi-page table inside a keep can lead to unpleasant results, particularly if the <i>tbl</i> “<b>allbox</b>” option is used.</p> <h3>Footnotes</h3>
<p>A footnote is typically anchored to a place in the text with a <i>mark,</i> which is a small integer, a symbol, or arbitrary user-specified text.</p>
<dl> 
<dt><b>\**</b></dt> 
<dd>Place an <i>automatic number,</i> an automatically generated numeric footnote mark, in the text. Each time this string is interpolated, the number it produces increments by one. Automatic numbers start at 1. This is a Berkeley extension.</dd>
</dl>
<p>Enclose the footnote text in <b>FS</b> and <b>FE</b> macro calls to set it at the nearest available “foot”, or bottom, of a text column or page.</p>
<dl> 
<dt><b>.FS</b> [<i>mark</i>]</dt> 
<dd>Begin a footnote. The <b>FS-MARK</b> hook (see below) is called with any supplied <i>mark</i> argument, which is then also placed at the beginning of the footnote text. If <i>mark</i> is omitted, the next pending automatic number enqueued by interpolation of the <b>*</b> string is used, and if none exists, nothing is prefixed.</dd> 
<dt><b>.FE</b></dt> 
<dd>End footnote text.</dd>
</dl>
<p><i>groff ms</i> provides a hook macro, <b>FS-MARK</b>, for user-determined operations to be performed when the <b>FS</b> macro is called. It is passed the same arguments as <b>FS</b> itself. By default, this macro has an empty definition. <b>FS-MARK</b> is a GNU extension.</p>
<p>Footnote text is formatted as paragraphs are, using analogous parameters. The registers <b>FI</b>, <b>FPD</b>, <b>FPS</b>, and <b>FVS</b> correspond to <b>PI</b>, <b>PD</b>, <b>PS</b>, and <b>VS</b>, respectively; <b>FPD</b>, <b>FPS</b>, and <b>FVS</b> are GNU extensions.</p>
<p>The <b>FF</b> register controls the formatting of automatically numbered footnote paragraphs, and those for which <b>FS</b> is given a <i>mark</i> argument, at the bottom of a column or page as follows.</p> <dl> 
<dt>0</dt> 
<dd>Set an automatic number, or a specified <b>FS</b> <i>mark</i> argument, as a superscript (on typesetters) or surrounded by square brackets (on terminals). The footnote paragraph is indented as with <b>PP</b> if there is an <b>FS</b> argument or an automatic number, and as with <b>LP</b> otherwise. This is the default.</dd> 
<dt>1</dt> 
<dd>As <b>0</b>, but set <i>mark</i> as regular text, and follow an automatic number with a period.</dd> 
<dt>2</dt> 
<dd>As <b>1</b>, but without indentation (like <b>LP</b>).</dd> 
<dt>3</dt> 
<dd>As <b>1</b>, but set the footnote paragraph with <i>mark</i> hanging (like <b>IP</b>).</dd>
</dl> <h3>Language and localization</h3>
<p><i>groff ms</i> provides several strings that you can customize for your own purposes, or redefine to adapt the macro package to languages other than English. It is already localized for Czech, German, Spanish, French, Italian, Polish, Russian, and Swedish. Load the desired localization macro package after <i>ms</i>; see <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5).</p>
 <table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>String</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>\*[REFERENCES]</td> <td>References</td> </tr> <tr> <td>\*[ABSTRACT]</td> <td>\f[I]ABSTRACT\f[]</td> </tr> <tr> <td>\*[TOC]</td> <td>Table of Contents</td> </tr> <tr> <td>\*[MONTH1]</td> <td>January</td> </tr> <tr> <td>\*[MONTH2]</td> <td>February</td> </tr> <tr> <td>\*[MONTH3]</td> <td>March</td> </tr> <tr> <td>\*[MONTH4]</td> <td>April</td> </tr> <tr> <td>\*[MONTH5]</td> <td>May</td> </tr> <tr> <td>\*[MONTH6]</td> <td>June</td> </tr> <tr> <td>\*[MONTH7]</td> <td>July</td> </tr> <tr> <td>\*[MONTH8]</td> <td>August</td> </tr> <tr> <td>\*[MONTH9]</td> <td>September</td> </tr> <tr> <td>\*[MONTH10]</td> <td>October</td> </tr> <tr> <td>\*[MONTH11]</td> <td>November</td> </tr> <tr style="border-bottom-style: solid;"> <td>\*[MONTH12]</td> <td>December</td> </tr>
</table><p>The default for <b>ABSTRACT</b> includes font selection escape sequences to set the word in italics.</p><h3>Headers and footers</h3>
<p>There are multiple ways to produce headers and footers. One is to define the strings <b>LH</b>, <b>CH</b>, and <b>RH</b> to set the left, center, and right headers, respectively; and <b>LF</b>, <b>CF</b>, and <b>RF</b> to set the left, center, and right footers. This approach suffices for documents that do not distinguish odd- and even-numbered pages.</p>
<p>Another method is to call macros that set headers or footers for odd- or even-numbered pages. Each such macro takes a delimited argument separating the left, center, and right header or footer texts from each other. You can replace the neutral apostrophes (') shown below with any character not appearing in the header or footer text. These macros are Berkeley extensions. <br/>
</p>
<dl> 
<dt><b>.OH</b> '<i>left</i>'<i>center</i>'<i>right</i>'</dt> 
 
<dt><b>.OF</b> '<i>left</i>'<i>center</i>'<i>right</i>'</dt> 
 
<dt><b>.EH</b> '<i>left</i>'<i>center</i>'<i>right</i>'</dt> 
 
<dt><b>.EF</b> '<i>left</i>'<i>center</i>'<i>right</i>'</dt> 
<dd>The <b>OH</b> and <b>EH</b> macros define headers for odd- (recto) and even-numbered (verso) pages, respectively; the <b>OF</b> and <b>EF</b> macros define footers for them.</dd>
</dl>
<p>With either method, a percent sign <b>%</b> in header or footer text is replaced by the current page number. By default, <i>ms</i> places no header on a page numbered “1” (regardless of its number format).</p>
<dl> 
<dt><b>.P1</b></dt> 
<dd>Typeset the header even on page 1. To be effective, this macro must be called before the header trap is sprung on any page numbered “1”. This is a Berkeley extension.</dd>
</dl>
<p>For even greater flexibility, <i>ms</i> is designed to permit the redefinition of the macros that are called when formatter traps that ordinarily cause the headers and footers to be output are sprung. <b>PT</b> (“page trap”) is called by <i>ms</i> when the header is to be written, and <b>BT</b> (“bottom trap”) when the footer is to be. The <i>groff</i> page location trap that <i>ms</i> sets up to format the header also calls the (normally undefined) <b>HD</b> macro after <b>PT</b>; you can define <b>HD</b> if you need additional processing after setting the header. The <b>HD</b> hook is a Berkeley extension. Any such macros you (re)define must implement any desired specialization for odd-, even-, or first numbered pages.</p> <h3>Tab stops</h3>
<p>Use the <b>ta</b> request to set tab stops as needed.</p>
<dl> 
<dt><b>.TA</b></dt> 
<dd>Reset the tab stops to the <i>ms</i> default (every 5 ens). Redefine this macro to create a different set of default tab stops.</dd>
</dl> <h3>Margins</h3>
<p>Control margins using the registers summarized in the “Margins” portion of the table in section “Document control settings” above. There is no setting for the right margin; the combination of page offset <b>\n[PO]</b> and line length <b>\n[LL]</b> determines it.</p> <h3>Multiple columns</h3>
<p><i>ms</i> can set text in as many columns as reasonably fit on the page. The following macros force a page break if a multi-column layout is active when they are called. <b>\n[MINGW]</b> is the default minimum gutter width; it is a GNU extension. When multiple columns are in use, keeps and the <b>HORPHANS</b> and <b>PORPHANS</b> registers work with respect to column breaks instead of page breaks.</p>
<dl> 
<dt><b>.1C</b></dt> 
<dd>Arrange page text in a single column (the default).</dd> 
<dt><b>.2C</b></dt> 
<dd>Arrange page text in two columns.</dd> 
<dt><b>.MC</b> [<i>column-width</i> [<i>gutter-width</i>]]</dt> 
<dd>Arrange page text in multiple columns. If you specify no arguments, it is equivalent to the <b>2C</b> macro. Otherwise, <i>column-width</i> is the width of each column and <i>gutter-width</i> is the minimum distance between columns.</dd>
</dl> <h3>Creating a table of contents</h3>
<p>Define an entry to appear in the table of contents by bracketing its text between calls to the <b>XS</b> and <b>XE</b> macros. A typical application is to call them immediately after <b>NH</b> or <b>SH</b> and repeat the heading text within them. The <b>XA</b> macro, used within <b>XS</b>/<b>XE</b> pairs, supplements an entry—for instance, when it requires multiple output lines, whether because a heading is too long to fit or because style dictates that page numbers not be repeated. You may wish to indent the text thus wrapped to correspond to its heading depth; this can be done in the entry text by prefixing it with tabs or horizontal motion escape sequences, or by providing a second argument to the <b>XA</b> macro. <b>XS</b> and <b>XA</b> automatically associate the page number where they are called with the text following them, but they accept arguments to override this behavior. At the end of the document, call <b>TC</b> or <b>PX</b> to emit the table of contents; <b>TC</b> resets the page number to <b>i</b> (Roman numeral one), and then calls <b>PX</b>. All of these macros are Berkeley extensions.</p>
<dl> 
<dt><b>.XS</b> [<i>page-number</i>]</dt> 
 
<dt><b>.XA</b> [<i>page-number</i> [<i>indentation</i>]]</dt> 
 
<dt><b>.XE</b></dt> 
<dd>Begin, supplement, and end a table of contents entry. Each entry is associated with <i>page-number</i> (otherwise the current page number); a <i>page-number</i> of “<b>no</b>” prevents a leader and page number from being emitted for that entry. Use of <b>XA</b> within <b>XS</b>/<b>XE</b> is optional; it can be repeated. If <i>indentation</i> is present, a supplemental entry is indented by that amount; ens are assumed if no unit is indicated. Text on input lines between <b>XS</b> and <b>XE</b> is stored for later recall by <b>PX</b>.</dd> 
<dt><b>.PX</b> [<b>no</b>]</dt> 
<dd>Switch to single-column layout. Unless “<b>no</b>” is specified, center and interpolate <b>\*[TOC]</b> in bold and two points larger than the body text. Emit the table of contents entries.</dd> 
<dt><b>.TC</b> [<b>no</b>]</dt> 
<dd>Set the page number to 1, the page number format to lowercase Roman numerals, and call <b>PX</b> (with a “<b>no</b>” argument, if present).</dd>
</dl>
<p>The remaining features in this subsection are GNU extensions. <i>groff ms</i> obviates the need to repeat heading text after <b>XS</b> calls. Call <b>XN</b> and <b>XH</b> after <b>NH</b> and <b>SH</b>, respectively. Text to be appended to the formatted section heading, but not to appear in the table of contents entry, can follow these calls.</p>
<dl> 
<dt><b>.XN </b><i>heading-text</i></dt> 
<dd>Format <i>heading-text</i> and create a corresponding table of contents entry; the indentation is computed from the <i>depth</i> argument of the preceding <b>NH</b> call.</dd> 
<dt><b>.XH </b><i>depth heading-text</i></dt> 
<dd>As <b>XN</b>, but use <i>depth</i> to determine the indentation.</dd>
</dl>
<p><i>groff ms</i> encourages customization of table of contents entry production. (Re-)define any of the following macros as desired.</p>
<dl> 
<dt><b>.XN-REPLACEMENT </b><i>heading-text</i></dt> 
 
<dt><b>.XH-REPLACEMENT </b><i>depth heading-text</i></dt> 
<dd>These hook macros implement <b>XN</b> and <b>XH</b>, and call <b>XN-INIT</b> and <b>XH-INIT</b>, respectively, then call <b>XH-UPDATE-TOC</b> with the arguments given them.</dd> 
<dt><b>.XH-INIT</b></dt> 
 
<dt><b>.XN-INIT</b></dt> 
<dd>These hook macros do nothing by default.</dd> 
<dt><b>.XH-UPDATE-TOC </b><i>depth heading-text</i></dt> 
<dd>Bracket <i>heading-text</i> with <b>XS</b> and <b>XE</b> calls, indenting it by 2 ens per level of <i>depth</i> beyond the first.</dd>
</dl>
<p>You can customize the style of the leader that bridges each table of contents entry with its page number; define the <b>TC-LEADER</b> special character by using the <b>char</b> request. A typical leader combines the dot glyph “<b>.</b>” with a horizontal motion escape sequence to spread the dots. The width of the page number field is stored in the <b>TC-MARGIN</b> register.</p> <h2>Differences from AT&amp;T <i>ms</i></h2>
<p>The <i>groff ms</i> macros are an independent reimplementation, using no AT&amp;T code. Since they take advantage of the extended features of <i>groff</i>, they cannot be used with AT&amp;T <i>troff</i>. <i>groff ms</i> supports features described above as Berkeley and Research Tenth Edition Unix extensions, and adds several of its own.</p>
<dl> 
<dt>•</dt> 
<dd>The internals of <i>groff ms</i> differ from those of AT&amp;T <i>ms</i>. Documents that depend upon implementation details of AT&amp;T <i>ms</i> may not format properly with <i>groff ms</i>. Such details include macros whose function was not documented in the AT&amp;T <i>ms</i> manual (“Typing Documents on the UNIX System: Using the -ms Macros with Troff and Nroff”, M. E. Lesk, Bell Laboratories, 1978).</dd> 
<dt>•</dt> 
<dd>The error-handling policy of <i>groff ms</i> is to detect and report errors, rather than to ignore them silently.</dd> 
<dt>•</dt> 
<dd>Research Tenth Edition Unix supported <b>P1</b>/<b>P2</b> macros to bracket code examples; <i>groff ms</i> does not.</dd> 
<dt>•</dt> 
<dd><i>groff ms</i> does not work in GNU <i>troff</i>'s AT&amp;T compatibility mode. If loaded when that mode is enabled, it aborts processing with a diagnostic message.</dd> 
<dt>•</dt> 
<dd>Multiple line spacing is not supported. Use a larger vertical spacing instead.</dd> 
<dt>•</dt> 
<dd><i>groff ms</i> uses the same header and footer defaults in both <i>nroff</i> and <i>troff</i> modes as AT&amp;T <i>ms</i> does in <i>troff</i> mode; AT&amp;T's default in <i>nroff</i> mode is to put the date, in U.S. traditional format (e.g., “January 1, 2021”), in the center footer (the <b>CF</b> string).</dd> 
<dt>•</dt> 
<dd>Many <i>groff ms</i> macros, including those for paragraphs, headings, and displays, cause a reset of paragraph rendering parameters, and may change the indentation; they do so not by incrementing or decrementing it, but by setting it absolutely. This can cause problems for documents that define additional macros of their own that manipulate indentation. Use <b>RS</b> and <b>RE</b> instead of the <b>in</b> request.</dd> 
<dt>•</dt> 
<dd>AT&amp;T <i>ms</i> interpreted the values of the registers <b>PS</b> and <b>VS</b> in points, and did not support the use of scaling units with them. <i>groff ms</i> interprets values of the registers <b>PS</b>, <b>VS</b>, <b>FPS</b>, and <b>FVS</b>, equal to or larger than 1,000 (one thousand) as decimal fractions multiplied by 1,000. (Register values are converted to and stored as basic units. See “Measurements” in the <i>groff</i> Texinfo manual or in <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7)). This threshold makes use of a scaling unit with these parameters practical for high-resolution devices while preserving backward compatibility. It also permits expression of non-integral type sizes. For example, “<b>groff -rPS=10.5p</b>” at the shell prompt is equivalent to placing “<b>.nr PS 10.5p</b>” at the beginning of the document.</dd> 
<dt>•</dt> 
<dd>AT&amp;T <i>ms</i>'s <b>AU</b> macro supported arguments whose values were used with some non-<b>RP</b> document types; that of <i>groff ms</i> does not.</dd> 
<dt>•</dt> 
<dd>Right-aligned displays are available. The AT&amp;T <i>ms</i> manual observes that “it is tempting to assume that “<b>.DS R</b>” will right adjust lines, but it doesn't work”. In <i>groff ms</i>, it does.</dd> 
<dt>•</dt> 
<dd>To make <i>groff ms</i> use the default page offset (which also specifies the left margin), the <b>PO</b> register must stay undefined until the first <i>ms</i> macro is called. This implies that <b>\n[PO]</b> should not be used early in the document, unless it is changed also: accessing an undefined register automatically defines it.</dd> 
<dt>•</dt> 
<dd><i>groff ms</i> supports the <b>PN</b> register, but it is not necessary; you can access the page number via the usual <b>%</b> register and invoke the <b>af</b> request to assign a different format to it if desired. (If you redefine the <i>ms</i> <b>PT</b> macro and desire special treatment of certain page numbers—like “<b>1</b>”—you may need to handle a non-Arabic page number format, as <i>groff ms</i>'s <b>PT</b> does; see the macro package source. <i>groff ms</i> aliases the <b>PN</b> register to <b>%</b>.)</dd> 
<dt>•</dt> 
<dd>The AT&amp;T <i>ms</i> manual documents registers <b>CW</b> and <b>GW</b> as setting the default column width and “intercolumn gap”, respectively, and which applied when <b>MC</b> was called with fewer than two arguments. <i>groff ms</i> instead treats <b>MC</b> without arguments as synonymous with <b>2C</b>; there is thus no occasion for a default column width register. Further, the <b>MINGW</b> register and the second argument to <b>MC</b> specify a <i>minimum</i> space between columns, not the fixed gutter width of AT&amp;T <i>ms</i>.</dd> 
<dt>•</dt> 
<dd>The AT&amp;T <i>ms</i> manual did not document the <b>QI</b> register; Berkeley and <i>groff ms</i> do.</dd> 
<dt>•</dt> 
<dd><i>groff ms</i> sets the register <b>GS</b> to 1; the AT&amp;T <i>ms</i> package does not use it. A document can test its value to determine whether it is being formatted with <i>groff ms</i> or another implementation.</dd>
</dl> <h3>Unix Version 7 macros unimplemented by <i>groff ms</i></h3>
<p>Several macros described in the Unix Version 7 <i>ms</i> documentation are unimplemented by <i>groff ms</i> because they are specific to the requirements of documents produced internally by Bell Laboratories, some of which also require a glyph for the Bell System logo that <i>groff</i> does not support. These macros implemented several document type formats (<b>EG</b>, <b>IM</b>, <b>MF</b>, <b>MR</b>, <b>TM</b>, <b>TR</b>), were meaningful only in conjunction with the use of certain document types (<b>AT</b>, <b>CS</b>, <b>CT</b>, <b>OK</b>, <b>SG</b>), stored the postal addresses of Bell Labs sites (<b>HO</b>, <b>IH</b>, <b>MH</b>, <b>PY</b>, <b>WH</b>), or lacked a stable definition over time (<b>UX</b>).</p> <h2>Legacy features</h2>
<p><i>groff ms</i> retains some legacy features solely to support formatting of historical documents; contemporary ones should not use them because they can render poorly. See <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7) instead.</p> <h3>AT&amp;T <i>ms</i> accent mark strings</h3>
<p>AT&amp;T <i>ms</i> defined accent mark strings as follows.</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>String</b></td> <td><b>Description</b></td> </tr> <tr> <td>\*[']</td> <td>Apply acute accent to subsequent glyph.</td> </tr> <tr> <td>\*[`]</td> <td>Apply grave accent to subsequent glyph.</td> </tr> <tr> <td>\*[:]</td> <td>Apply dieresis (umlaut) to subsequent glyph.</td> </tr> <tr> <td>\*[^]</td> <td>Apply circumflex accent to subsequent glyph.</td> </tr> <tr> <td>\*[~]</td> <td>Apply tilde accent to subsequent glyph.</td> </tr> <tr> <td>\*[C]</td> <td>Apply caron to subsequent glyph.</td> </tr> <tr> <td>\*[,]</td> <td>Apply cedilla to subsequent glyph.</td> </tr>
</table> <h3>Berkeley <i>ms</i> accent mark and glyph strings</h3>
<p>Berkeley <i>ms</i> offered an <b>AM</b> macro; calling it redefined the AT&amp;T accent mark strings (except for <b>\*C</b>), applied them to the <i>preceding</i> glyph, and defined additional strings, some for spacing glyphs.</p>
<dl> 
<dt><b>.AM</b></dt> 
<dd>Enable alternative accent mark and glyph-producing strings.</dd>
</dl>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>String</b></td> <td><b>Description</b></td> </tr> <tr> <td>\*[']</td> <td>Apply acute accent to preceding glyph.</td> </tr> <tr> <td>\*[`]</td> <td>Apply grave accent to preceding glyph.</td> </tr> <tr> <td>\*[:]</td> <td>Apply dieresis (umlaut) to preceding glyph.</td> </tr> <tr> <td>\*[^]</td> <td>Apply circumflex accent to preceding glyph.</td> </tr> <tr> <td>\*[~]</td> <td>Apply tilde accent to preceding glyph.</td> </tr> <tr> <td>\*[,]</td> <td>Apply cedilla to preceding glyph.</td> </tr> <tr> <td>\*[/]</td> <td>Apply stroke (slash) to preceding glyph.</td> </tr> <tr> <td>\*[v]</td> <td>Apply caron to preceding glyph.</td> </tr> <tr> <td>\*[_]</td> <td>Apply macron to preceding glyph.</td> </tr> <tr> <td>\*[.]</td> <td>Apply underdot to preceding glyph.</td> </tr> <tr style="border-bottom-style: solid;"> <td>\*[o]</td> <td>Apply ring accent to preceding glyph.</td> </tr> <tr> <td>\*[?]</td> <td>Interpolate inverted question mark.</td> </tr> <tr> <td>\*[!]</td> <td>Interpolate inverted exclamation mark.</td> </tr> <tr> <td>\*[8]</td> <td>Interpolate small letter sharp s.</td> </tr> <tr> <td>\*[q]</td> <td>Interpolate small letter o with hook accent (ogonek).</td> </tr> <tr> <td>\*[3]</td> <td>Interpolate small letter yogh.</td> </tr> <tr> <td>\*[d-]</td> <td>Interpolate small letter eth.</td> </tr> <tr> <td>\*[D-]</td> <td>Interpolate capital letter eth.</td> </tr> <tr> <td>\*[th]</td> <td>Interpolate small letter thorn.</td> </tr> <tr> <td>\*[TH]</td> <td>Interpolate capital letter thorn.</td> </tr> <tr> <td>\*[ae]</td> <td>Interpolate small ae ligature.</td> </tr> <tr> <td>\*[AE]</td> <td>Interpolate capital ae ligature.</td> </tr> <tr> <td>\*[oe]</td> <td>Interpolate small oe ligature.</td> </tr> <tr> <td>\*[OE]</td> <td>Interpolate capital oe ligature.</td> </tr>
</table> <h2>Naming conventions</h2>
<p>External names available to documents that use the <i>groff ms</i> macros contain only uppercase letters and digits. The package reserves for internal use the following identifiers:</p>
<dl> 
<dt>•</dt> 
<dd>those containing the characters <b>*</b>, <b>@</b>, and <b>:</b>; and</dd> 
<dt>•</dt> 
<dd>those containing only uppercase letters and digits.</dd>
</dl>
<p>When selecting a name for your document's own macros, strings, and registers, avoid those reserved by <i>groff ms</i> and those defined by GNU <i>troff</i>. See <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7) for complete lists thereof.</p>
<p><i>groff ms</i> organizes most of its internal names into modules. The naming convenion is as follows.</p>
<dl> 
<dt>•</dt> 
<dd>Names used only within one module are of the form <i>module</i><b>*</b><i>name</i>.</dd> 
<dt>•</dt> 
<dd>Names used outside the module in which they are defined are of the form <i>module</i><b>@</b><i>name</i>.</dd> 
<dt>•</dt> 
<dd>Names associated with a particular environment are of the form <i>environment</i><b>:</b><i>name</i>; these are used only within the <b>par</b> module.</dd> 
<dt>•</dt> 
<dd><i>name</i> does not have a module prefix.</dd> 
<dt>•</dt> 
<dd>Names constructed to implement arrays are of the form <i>array</i><b>!</b><i>index</i>.</dd>
</dl> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/tmac/s.tmac</i></dt> 
<dd>implements the package.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/refer-ms.tmac</i></dt> 
<dd>implements <i><a href="/docs/linux/man/1-refer/">refer</a></i>(1) support for <i>ms</i>.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/ms.tmac</i></dt> 
<dd>is a wrapper enabling the package to be loaded with the option “<b>-m ms</b>”.</dd>
</dl> <h2>Authors</h2>
<p>The GNU version of the <i>ms</i> macro package was written by James Clark and contributors. This document was written by Clark, <a href="mailto:lkollar@despammed.com">Larry Kollar</a>, and <a href="mailto:g.branden.robinson@gmail.com">G. Branden Robinson</a>.</p> <h2>See also</h2>
<p>A manual is available in source and rendered form. On your system, it may be compressed and/or available in additional formats.</p>
<dl> 
<dt><i>/usr/share/doc/groff-base/ms.ms</i></dt> 
 
<dt><i>/usr/share/doc/groff-base/ms.ps</i></dt> 
<dd>“Using <i>groff</i> with the <i>ms</i> Macro Package”; Larry Kollar and G. Branden Robinson.</dd> 
<dt><i>/usr/share/doc/groff-base/msboxes.ms</i></dt> 
 
<dt><i>/usr/share/doc/groff-base/msboxes.pdf</i></dt> 
<dd>“Using PDF boxes with <i>groff</i> and the <i>ms</i> macros”; Deri James. <b>BOXSTART</b> and <b>BOXSTOP</b> macros are available via the <i>sboxes</i> extension package, enabling colored, bordered boxes when the <b>pdf</b> output device is used.</dd>
</dl>
<p><i>Groff: The GNU Implementation of troff</i>, by Trent A. Fisher and Werner Lemberg, is the primary <i>groff</i> manual. You can browse it interactively with “info groff”.</p>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1), <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1), <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1), <i><a href="/docs/linux/man/1-refer/">refer</a></i>(1)</p>
