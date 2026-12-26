---
title: "groff_mm(7)"
name: "groff_mm"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff_mm/"
description: "groff_mm – memorandum macros for GNU roff"
---

<p>groff_mm - memorandum macros for GNU <i>roff</i></p> <h2>Synopsis</h2>
<table> <tr> <td><code>groff -mm</code></td> <td>[<i>option </i>...] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>groff -m mm</code></td> <td>[<i>option </i>...] [<i>file </i>...]</td> </tr>
</table><h2>Description</h2>
<p>The <i>mm</i> macro package distributed with the <i>groff</i> document formatting system is suitable for the composition of letters, memoranda, reports, and books.</p>
<p>Call an <i>mm</i> macro at the beginning of a document to initialize the package. A simple <i>mm</i> document might use only <b>P</b> for paragraphing. Set numbered and unnumbered section headings with <b>H</b> and <b>HU</b>, respectively. Change the style of the typeface with <b>B</b>, <b>I</b>, and <b>R</b>; you can alternate styles within a word with <b>BI</b>, <b>BR</b>, <b>IB</b>, <b>IR</b>, <b>RB</b>, and <b>RI</b>. Several nestable list types are available via <b>AL</b>, <b>BL</b>, <b>BVL</b>, <b>DL</b>, <b>ML</b>, <b>RL</b>, and <b>VL</b>; each of these begins a list, to which <b>LI</b> adds an item and <b>LE</b> ends the (nested) list. <b>LB</b> begins a list with customizable layout parameters. <b>DS</b> and <b>DF</b> start static and floating displays, respectively; <b>DE</b> terminates either.</p>
<p><i>groff mm</i> is intended to be compatible with the <i>mm</i> implementation found in the AT&amp;T Documenter's Workbench 3.3 (“DWB”), with the following limitations and changes.</p>
<dl> 
<dt>•</dt> 
<dd>Omitted features include the logo and company name strings, <b>}Z</b> and <b>]S</b>, respectively; the encoded company site location addresses recognized as the third argument to the <b>AU</b> macro; the <b>Pv</b> (“private” heading) register; and the <b>OK</b> (other keywords) and <b>PM</b> (proprietary markings) macros.</dd> 
<dt>•</dt> 
<dd><i>groff mm</i> implements the <b>CS</b> (output cover page or “sheet”) macro only for memorandum type 4.</dd> 
<dt>•</dt> 
<dd>The <i>grap</i> preprocessor is not explicitly supported; <i>groff mm</i> defines no <b>G1</b> or <b>G2</b> macros.</dd> 
<dt>•</dt> 
<dd>Registers <b>A</b>, <b>C</b>, <b>T</b>, and <b>U</b>, set from the <i>troff</i> or <i>nroff</i> command lines with DWB, are not recognized.</dd> 
<dt>•</dt> 
<dd>When setting the registers <b>L</b> or <b>W</b> from the command line, use an explicit scaling unit to avoid surprises.</dd> 
<dt>•</dt> 
<dd>The <b>Le</b> register defaults to <b>1</b>, consistently with <b>Lf</b>, <b>Lt</b>, and <b>Lx</b> in DWB; equations captioned with <b>EC</b> appear in tables of contents produced by <b>TC</b>.</dd> 
<dt>•</dt> 
<dd>The <b>Li</b> register configures the text indentation of <b>RL</b> list items; DWB used a hard-coded value of 6 ens.</dd> 
<dt>•</dt> 
<dd><i>groff mm</i> uses the same adjustment and font style defaults in <i>nroff</i> and <i>troff</i> modes.</dd> 
<dt>•</dt> 
<dd>Cut marks are not supported.</dd>
</dl>
<p>DWB supported only seven heading levels. As a compatible extension, <i>groff mm</i> supports fourteen, introducing new registers <b>H8</b> through <b>H14</b>, and affecting the interpretation of the <b>HF</b> and <b>HP</b> strings.</p>
<p><i>groff mm</i> features a citation (or “bookmark”) system, permitting the document to make (customizable) internal references like “See chapter 5, page 128.”. Forward references require two-pass formatting. See the <b>INITR</b> macro description below and <i><a href="/docs/linux/man/1-mmroff/">mmroff</a></i>(1).</p>
<p>Macro, register, and string descriptions in this page frequently mention each other; most references are to macros. Where a register or string is referenced, its type is explicitly identified. <i>mm</i>'s macro names are usually in full capitals; registers and strings tend to have mixed-case names.</p>
<p>Except where noted, <i>mm</i> assumes that horizontal measurements are reckoned in ens (scaling unit <b>n</b>) and vertical ones in vees (scaling unit <b>v</b>). <i>groff mm</i> permits use of non-integral <i>typographical points</i> (scaling unit <b>z</b>). Use explicit scaling units for clarity and predictable behavior.</p> <h3>Document styles</h3>
<p><i>groff mm</i> offers three frameworks for document organization. <b>COVER</b>/<b>COVEND</b> is a flexible means of preparing any document requiring a cover page. <b>LT</b>/<b>LO</b> aids preparation of typical Anglophone correspondence (business letters, for example). The <b>MT</b> memorandum type mechanism implements a group of formal styles historically used by AT&amp;T Bell Laboratories. Your document can select at most one of these approaches; when used, each disables the others.</p> <h3>Localization</h3>
<p><i>groff mm</i> is designed to be easily localized. For languages other than English, strings that can appear in output are collected in the file <i>/usr/share/groff/1.24.1/tmac/</i>xx<i>.tmac</i>, where <i>xx</i> is an ISO 639 two-letter language identifier. Localization packages should be loaded after <i>mm</i>; for example, you might format a Swedish <i>mm</i> document with the command “<b>groff -mm -msv</b>”.</p>
<p>This package can also be localized by site or territory; for example, <i>/usr/share/groff/1.24.1/tmac/mse.tmac</i> illustrates how to adapt the output to a national standard using its ISO 3166 territory code. Such a package can define a string that causes a macro file <i>/usr/share/groff/1.24.1/tmac/mm/</i>territory<i>_locale</i> to be loaded at package initialization. If this mechanism is not used, <i>/usr/share/groff/1.24.1/tmac/mm/locale</i> is loaded instead. No diagnostic is produced if these files do not exist.</p> <h3>Registers and strings</h3>
<p>Much <i>mm</i> behavior can be configured by registers and strings. The <b>nr</b> request assigns a value to a register.</p> <p><b>.nr</b> <i>ident</i> [<b>±</b>]<i>n</i> [<i>i</i>]</p> <p><i>ident</i> is the name of the register, and <i>n</i> is the value to be assigned. Prefixing <i>n</i> with a plus or minus sign increments or decrements (respectively) its existing value. If assignment of a (possibly) negative <i>n</i> is required, further prefix it with a zero or enclose it in parentheses. If <i>i</i> is specified, the register's value automatically changes by<i> i</i> prior to interpolation if a plus or minus sign is included in the escape sequence as follows.</p> <p><b>\n</b>[<b>±</b>]<b>[</b><i>ident</i><b>]</b></p> <p><i>i</i> can be negative; it combines algebraically with the sign in the interpolation escape sequence. The brackets around <i>ident</i> are literal.</p>
<p>Many of the registers <i>mm</i> provides are as Boolean-valued, meaning that they are considered “true” (on, enabled) when they have a positive value, and “false” (off, disabled) otherwise.</p>
<p>Define strings with the <b>ds</b> request.</p> <p><b>.ds</b> <i>ident contents</i></p> <p><i>contents</i> consumes everything up to the end of the line, including trailing spaces. It is a good practice to end <i>contents</i> with a comment escape sequence (<b>\&quot;</b>) so that extraneous spaces do not intrude during document maintenance. To include leading spaces in <i>contents</i>, prefix it with a double quote. Interpolate strings with the <b>\*</b> escape sequence.</p> <p><b>\*</b><b>[</b><i>ident</i><b>]</b></p> <p>Register and string name spaces are distinct, but strings and macros share a name space. Defining a string with the same name as an <i>mm</i> macro is not supported and may cause incorrect rendering, the emission of diagnostic messages, and an error exit status from <i>troff</i>.</p> <h3>Register format</h3>
<p>A register is interpolated using Arabic numerals if no other format has been assigned to it. Assign a format to a register with the <b>af</b> request.</p> <p><b>.af </b><i>R c</i></p> <p><i>R</i> is the name of the register, and <i>c</i> is the format. If <i>c</i> is a sequence of Arabic numerals, their quantity defines a zero-padded minimum width for the interpolated register value.</p> 
<table> <tr> <td><b>Form</b></td> <td><b>Sequence</b></td> </tr> <tr> <td>1</td> <td>0, 1, 2, 3, ..., 10, ...</td> </tr> <tr> <td>001</td> <td>000, 001, 002, 003, ..., 1000, ...</td> </tr> <tr> <td>i</td> <td>0, i, ii, iii, iv, ...</td> </tr> <tr> <td>I</td> <td>0, I, II, III, IV, ...</td> </tr> <tr> <td>a</td> <td>0, a, b, c, ..., z, aa, ab, ...</td> </tr> <tr> <td>A</td> <td>0, A, B, C, ..., Z, AA, AB, ...</td> </tr>
</table> <h3>Fonts</h3>
<p><i>mm</i> assumes that the font styles <b>R</b> (roman), <b>I</b> (italic), and <b>B</b> (bold) are mounted at font positions <b>1</b>, <b>2</b>, and <b>3</b>, respectively. Use the <b>fp</b> request to mount substitute fonts at these positions as desired. The default font family is “<b>T</b>” (Times). To select a different one, invoke <i>groff</i>'s <b>fam</b> request or use its <b>-f</b> command-line option.</p> <h2>Macros</h2>
<p>Double-quote macro arguments that contain space characters. An explicitly empty argument may be specified with an empty pair of double quotes; for example, the following macro call has three arguments.</p>
 <pre>.XX &quot;foo bar&quot; &quot;&quot; baz
</pre> <p>Some macros are documented as causing a page break; this does not occur if such a macro is called when the drawing position is already at the top of a page (after a page heading, if any).</p>
<p><i>Hook</i> macros are undefined by default; <i>mm</i> calls them to enable customization of its behavior. (DWB termed these “exits”.)</p>
<p>Macro names longer than two characters are extensions; some shorter names were not part of DWB's published interface but are documented aspects of <i>groff mm.</i></p>
<dl> 
<dt><b>1C </b>[<b>1</b>]</dt> 
<dd>Format page text in one column (the default layout). The page is broken. A <b>1</b> argument suppresses this break; its use may cause body text and a pending footnote to overprint. See <b>2C</b>, <b>MC</b>, and <b>NCOL</b>.</dd> 
<dt><b>2C</b></dt> 
<dd>Begin two-column formatting. This is a special case of <b>MC</b>. See <b>1C</b> and <b>NCOL</b>.</dd> 
<dt><b>AE</b></dt> 
<dd>Abstract end; stop collecting abstract text. See <b>AS</b>.</dd> 
<dt><b>AF</b> [<i>org-name</i>]</dt> 
<dd>Specify a memorandum's organizational affiliation. At most one can be declared; <i>org-name</i> is used by <b>MT</b> memoranda and available to cover pages. See <b>COVER</b>.</dd> 
<dt><b>AFX</b></dt> 
<dd>Define this hook macro to assume responsibility for formatting the affiliated firm name defined by <b>AF</b> in memorandum types 0 and 4 and documents using the <i>ms</i> cover page style. If not defined (the default), internally defined macros handle this task; see subsection “Internals” and section “Files” below. Applications include setting the firm name in a different font family or at a larger type size, drawing a rule across the page, and including a logo image using <i>groff</i>'s <b>PDFPIC</b> or <b>PSPIC</b> macros. See <b>MT</b>, <b>COVER</b>, and <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5).</dd> 
<dt><b>AL</b> [<i>number-format</i> [<i>text-indent</i> [<b>1</b>]]]</dt> 
<dd>Begin an auto-incrementing numbered list, where item numbers start at one and are followed by a dot. <i>number-format</i> assigns the register format (see above) <i>mm</i> uses for the list item enumerators. The default is <b>0</b>. A <i>text-indent</i> argument overrides register <b>Li</b>. A third argument suppresses the vertical space that normally precedes each list item; see register <b>Lsp</b>. Vertical space in the amount of <b>Lsp</b> precedes the list itself, but does not accumulate with pre-item space when this list is nested in another. <b>AL</b> calls <b>LB</b>; use <b>LI</b> to declare list items, and <b>LE</b> to end the list.</dd> 
<dt><b>APP</b> [<i>sequence-number </i>[<i>title</i>]]</dt> 
<dd>Begin an appendix. If <i>sequence-number</i> is omitted, it increments (or is initialized to <b>1</b>, if necessary). The register format used for <i>sequence-number</i> is “A”. The page is broken. The register <b>Aph</b> determines whether an appendix heading is then formatted. This heading uses the string <b>App</b> followed by <i>sequence-number</i>. Appendices appear in any table of contents (see <b>TC</b>). The string <b>Apptxt</b> is set to <i>title</i> if the latter is present, and made empty otherwise.</dd> 
<dt><b>APPSK </b><i>sequence-number n</i><b> </b>[<i>title</i>]</dt> 
<dd>As <b>APP</b>, but increment the page number by <i>n</i>. Use this macro to “skip pages” when diagrams or other materials not formatted by <i>troff</i> are included in appendices.</dd> 
<dt><b>AS </b>[<i>placement</i> [<i>indentation</i>]]</dt> 
<dd>Abstract start; begin collecting abstract. Input up to the next <b>AE</b> call is included in the abstract. <i>placement</i> influences the location of the abstract on the cover page of a memorandum (see <b>MT</b>). <b>COVER</b>, by contrast, ignores <i>placement</i> by default, but can be customized to interpret it.</dd>
<dd> <table> <tr> <td>placement</td> <td><b>Effect</b></td> </tr> <tr> <td>0</td> <td>The abstract appears on page 1 and cover page if the document is a “released paper” memorandum (“ &quot;.MT 4&quot; ”); otherwise, it appears on page 1 without a cover page.</td> </tr> <tr> <td>1</td> <td>The abstract appears only on the cover page (“ &quot;.MT 4&quot; ” only).</td> </tr> </table> </dd> 
 
<dd>An abstract does not appear at all in external letters (“<b>.MT 5</b>”). A <i>placement</i> of <b>2</b> was supported by DWB, but is not by <i>groff mm</i>.</dd> 
 
<dd>A second argument increases the indentation by <i>indentation</i> and reduces the line length by twice this amount. The default is <b>0</b>.</dd></dl>
<dl> 
<dt><b>AT </b><i>title</i> ...</dt> 
<dd>Specify author's title(s). If present, <b>AT</b> must appear just after the corresponding author's <b>AU</b>. Each <i>title</i> occupies an output line beneath the author's name in the signature block used by <b>LT</b> letters (see <b>SG</b>) and in <b>MT</b> memoranda. The <i>ms</i> cover page style also formats these data.</dd> 
<dt><b>AU</b> [<i>name </i>[<i>initials </i>[<i>loc </i>[<i>dept </i>[<i>ext </i>[<i>room </i>[<i>arg1 </i>[<i>arg2 </i>[<i>arg3</i>]]]]]]]]]</dt> 
<dd>Specify author. <b>AU</b> terminates a document title started with <b>TL</b>, and can be called without arguments for that purpose. Author information is used by cover pages, <b>MT</b> memoranda, and <b>SG</b>. Further arguments comprise initials, location, department, telephone extension, room number or name, and up to three additional items. Repeat <b>AU</b> to identify multiple authors.</dd>
<dd>Use <b>WA</b>/<b>WE</b> instead to identify the author for documents employing <b>LT</b>.</dd></dl>
<dl> 
<dt><b>AV</b> [<i>name</i> [<b>1</b>]]</dt> 
<dd>Format approval lines for a handwritten signature and date. Two horizontal rules are drawn, with the specified <i>name</i> and the text of the string <b>Letdate</b>, respectively, beneath them. Above these rules, <i>mm</i> formats the text in the string <b>Letapp</b>; a second argument replaces this text with one vee of vertical space. See <b>LT</b>.</dd> 
<dt><b>AVL</b> [<i>name</i>]</dt> 
<dd>As <b>AV</b>, but omitting the approval notation (the <b>Letapp</b> string), the date rule, and the label below the date rule (the <b>Letdate</b> string).</dd> 
<dt><b>B</b> [<i>bold-text </i>[<i>previous-font-text</i>]] ...</dt> 
<dd>Join <i>bold-text</i> in boldface with <i>previous-font-text</i> in the previous font, without space between the arguments. If no arguments, switch font to bold style.</dd> 
<dt><b>B1</b></dt> 
<dd>Begin boxed static display. The text is indented by <b>1n</b>, and the line length reduced by <b>2n</b>. See <b>DS</b>. This is a <i>groff mm</i> extension.</dd> 
<dt><b>B2</b></dt> 
<dd>End boxed static display. See <b>B1</b>. This is a <i>groff mm</i> extension.</dd> 
<dt><b>BE</b></dt> 
<dd>End bottom block; see <b>BS</b>.</dd> 
<dt><b>BI</b> [<i>bold-text </i>[<i>italic-text</i>]] ...</dt> 
<dd>Join <i>bold-text</i> in boldface with <i>italic-text</i> in italics, without space between the arguments.</dd> 
<dt><b>BL</b> [<i>text-indent</i> [<b>1</b>]]</dt> 
<dd>Begin bulleted list. <i>mm</i> marks each item with the string <b>BU</b>. A <i>text-indent</i> argument overrides register <b>Pi</b>. A second argument suppresses the vertical space that normally precedes each list item; see register <b>Lsp</b>. Vertical space in the amount of <b>Lsp</b> precedes the list itself, but does not accumulate with pre-item space when this list is nested in another. <b>BL</b> calls <b>LB</b>; use <b>LI</b> to declare list items, and <b>LE</b> to end the list.</dd> 
<dt><b>BR</b> [<i>bold-text </i>[<i>roman-text</i>]] ...</dt> 
<dd>Join <i>bold-text</i> in boldface with <i>roman-text</i> in roman style, without space between the arguments.</dd> 
<dt><b>BS</b></dt> 
<dd>Begin bottom block. <i>mm</i> collects input into the bottom block until the document calls <b>BE</b>, and outputs it between the footnote area and footer of each page.</dd> 
<dt><b>BVL</b> [<i>text-indent</i> [<i>mark-indent</i> [<b>1</b>]]]</dt> 
<dd>Begin broken variable-item (or “tagged”) list. Each item should supply its own mark. The line is always broken after the mark; contrast <b>VL</b>. A <i>text-indent</i> argument overrides register <b>Pi</b>; <i>mark-indent</i> sets the distance from the indentation of the current list to the mark. A third argument suppresses the vertical space that normally precedes each list item; see register <b>Lsp</b>. Vertical space in the amount of <b>Lsp</b> precedes the list itself, but does not accumulate with pre-item space when this list is nested in another. <b>BVL</b> calls <b>LB</b>; use <b>LI</b> to declare list items, and <b>LE</b> to end the list.</dd> 
<dt><b>COVER</b> [<i>style</i>]</dt> 
<dd>Begin a cover page description. <b>COVER</b> must appear before the body text (or main matter) of a document. The argument <i>style</i> is used to construct the file name <i>/usr/share/groff/1.24.1/tmac/mm/</i>style<i>.cov</i> and load it with the <b>mso</b> request. The default <i>style</i> is “<b>ms</b>”; the <i>ms.cov</i> file prepares a cover page resembling that of the <i>ms</i> package. A <i>.cov</i> file must define a <b>COVEND</b> macro, which a document must call at the end of the cover description. Use cover description macros in the following order; only <b>TL</b> and <b>AU</b> are required.</dd>
<dd> <pre>.COVER
.AF
.TL
.AU
.AT
.\&quot; Add additional AU and AT calls as needed.
.AS
.AE
.COVEND
    </pre> </dd></dl>
<dl> 
<dt><b>COVEND</b></dt> 
<dd>End the cover description.</dd> 
<dt><b>DE</b></dt> 
<dd>End static or floating display begun with <b>DS</b> or <b>DF</b>.</dd> 
<dt><b>DF </b>[<i>format</i> [<i>fill</i> [<i>right-indentation</i>]]]</dt> 
<dd>Begin floating display. A floating display is saved in a queue and output in the order entered. Arguments are handled as in <b>DS</b>. Floating displays cannot be nested. Placement of floating displays is controlled by the registers <b>De</b> and <b>Df</b>.</dd> 
<dt><b>DL</b> [<i>text-indent</i> [<b>1</b>]]</dt> 
<dd>Begin dashed list. <i>mm</i> marks each item with the string <b>EM</b>. A <i>text-indent</i> argument overrides register <b>Pi</b>. A second argument suppresses the vertical space that normally precedes each list item; see register <b>Lsp</b>. Vertical space in the amount of <b>Lsp</b> precedes the list itself, but does not accumulate with pre-item space when this list is nested in another. <b>DL</b> calls <b>LB</b>; use <b>LI</b> to declare list items, and <b>LE</b> to end the list.</dd> 
<dt><b>DS</b> [<i>format</i> [<i>fill</i> [<i>right-indentation</i>]]]</dt> 
<dd>Begin static display. <i>mm</i> collects input into a display until the document calls <b>DE</b>. The display is output on a single page unless it is taller than the height of the page. <b>DS</b> can be nested (contrast with <b>DF</b>).</dd>
<dd> <table> <tr> <td>format</td> <td><b>Effect</b></td> </tr> <tr> <td><i>none</i></td> <td>Do not indent the display.</td> </tr> <tr> <td>L</td> <td>Do not indent the display.</td> </tr> <tr> <td>I</td> <td>Indent text by \n[Si] .</td> </tr> <tr> <td>C</td> <td>Center each line.</td> </tr> <tr> <td>CB</td> <td>Center the whole display as a block.</td> </tr> <tr> <td>R</td> <td>Right-align each line.</td> </tr> <tr> <td>RB</td> <td>Right-align the whole display as a block.</td> </tr> </table> </dd> 
 
<dd>The values “L”, “I”, “C”, and “CB” can also be specified as “0”, “1”, “2”, and “3”, respectively, for compatibility with DWB.</dd> 
 
<dd> <table> <tr> <td>fill</td> <td><b>Effect</b></td> </tr> <tr> <td><i>none</i></td> <td>Disable filling.</td> </tr> <tr> <td>N</td> <td>Disable filling.</td> </tr> <tr> <td>F</td> <td>Enable filling.</td> </tr> </table> </dd> 
 
<dd>“N” and “F” can also be specified as “0” and “1”, respectively, for compatibility with DWB.</dd> 
 
<dd>A third argument reduces the line length by <i>right-indentation.</i></dd> 
 
<dd><i>mm</i> normally places vertical space before and after the display. Set register <b>Ds</b> to “0” to suppress it.</dd></dl>
<dl> 
<dt><b>EC</b> [<i>title</i> [<i>override</i> [<i>flag</i> [<i>ref-name</i>]]]]</dt> 
<dd>Caption an equation. A caption comprises the string <b>Capec</b> followed by an automatically incrementing counter stored in the register <b>Ec</b>, punctuation configured by the register <b>Of</b>, then <i>title</i> (if any). Use the <b>af</b> request to configure <b>Ec</b>'s number format. <i>override</i> and <i>flag</i> alter the equation number as follows. Omitting <i>flag</i> and specifying <b>0</b> in its place are equivalent.</dd>
<dd> <table> <tr> <td>flag</td> <td><b>Effect</b></td> </tr> <tr> <td>0</td> <td>Prefix number with override .</td> </tr> <tr> <td>1</td> <td>Suffix number with override .</td> </tr> <tr> <td>2</td> <td>Replace number with override .</td> </tr> </table> </dd> 
 
<dd><i>mm</i> centers equation captions irrespective of the alignment of any enclosing display.</dd> 
 
<dd>Specifying <i>ref-name</i> stores the equation number as if by “<b>.SETR</b> <i>ref-name</i> <b>\n[Ec]</b>”. Recognition of this argument is a <i>groff mm</i> extension.</dd> 
 
<dd>The package lists captioned equations in a table of contents (see <b>TC</b>) if the Boolean register <b>Le</b> is true. The string <b>Le</b> captions this list.</dd></dl>
<dl> 
<dt><b>EF </b>[<b>&quot;'</b><i>left</i><b>'</b><i>center</i><b>'</b><i>right</i><b>'&quot;</b>]</dt> 
<dd>Define the even-page footer, which is formatted just above the normal page footer on even-numbered pages. See <b>PF</b>. <b>EF</b> defines the string <b>EOPef</b>.</dd> 
<dt><b>EH </b>[<b>&quot;'</b><i>left</i><b>'</b><i>center</i><b>'</b><i>right</i><b>'&quot;</b>]</dt> 
<dd>Define the even-page header, which is formatted just below the normal page header on even-numbered pages. See <b>PH</b>. <b>EH</b> defines the string <b>TPeh</b>.</dd> 
<dt><b>EN</b></dt> 
<dd>End mathematical expression input preprocessed by <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1); see <b>EQ</b>.</dd> 
<dt><b>EOP</b></dt> 
<dd><i>groff mm</i> calls this hook macro in lieu of normal page footer layout. The package uses a separate environment to format headers and footers. See <b>TP</b>.</dd>
<dd> <table> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center;"><b>Strings available to EOP</b></td> </tr> <tr> <td><b>EOPf</b></td> <td>argument to <b>PF</b></td> </tr> <tr> <td><b>EOPef</b></td> <td>argument to <b>EF</b></td> </tr> <tr> <td><b>EOPof</b></td> <td>argument to <b>OF</b></td> </tr> </table> </dd></dl>
<dl> 
<dt><b>EPIC </b>[<b>-L</b>] <i>width height</i> [<i>name</i>]</dt> 
<dd>Draw a box with the given <i>width</i> and <i>height</i>. The text <i>name</i> (or default text) is formatted inside the box; no attempt is made to size the box to fit the text. An application of this macro is to indicate the placement of an image to be determined later, or externally composited in postprocessing. <b>-L</b> as the first argument left-aligns the box; the default is to center it. See <b>PIC</b>.</dd> 
<dt><b>EQ</b> [<i>label</i>]</dt> 
<dd>Start mathematical expression input preprocessed by <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1). <b>EQ</b> and <b>EN</b> macro calls bracket an equation region. Such regions must be contained in displays (<b>DS</b>/<b>DE</b>), except when the region is used only to configure <i>eqn</i> and not to produce output. If present, <i>label</i> appears aligned to the right and centered vertically within the display; see register <b>Eq</b>. If multiple <i>eqn</i> regions occur within a display, only the last <i>label</i> (if any) is used.</dd> 
<dt><b>EX</b> [<i>title</i> [<i>override</i> [<i>flag</i> [<i>ref-name</i>]]]]</dt> 
<dd>Caption an exhibit. Arguments are handled analogously to <b>EC</b>. The register <b>Ex</b> is the exhibit counter. The string <b>Capex</b> precedes the exhibit number and any <i>title.</i> <i>mm</i> centers exhibit captions irrespective of the alignment of any enclosing display.</dd>
<dd>The package lists captioned exhibits in a table of contents (see <b>TC</b>) if the Boolean register <b>Lx</b> is true. The string <b>Lx</b> captions this list.</dd></dl>
<dl> 
<dt><b>FC</b> [<i>closing-text</i>]</dt> 
<dd>Output the string <b>Letfc</b>, or the specified <i>closing-text,</i> as the formal closing of a letter or memorandum. See <b>LT</b> and <b>MT</b>.</dd> 
<dt><b>FD</b> [<i>arg</i> [<b>1</b>]]</dt> 
<dd>Configure display of footnotes. The first argument encodes enablement of automatic hyphenation, adjustment to both margins, indentation of footnote text, and left- vs. right-alignment of the footnote label within the space allocated for it.</dd>
<dd> <table> <tr> <td>arg</td> <td><b>Hyphenate?</b></td> <td><b>Adjust?</b></td> <td><b>Indent?</b></td> <td><b>Label alignment</b></td> </tr> <tr> <td>0</td> <td>no</td> <td>yes</td> <td>yes</td> <td>left</td> </tr> <tr> <td>1</td> <td>yes</td> <td>yes</td> <td>yes</td> <td>left</td> </tr> <tr> <td>2</td> <td>no</td> <td>no</td> <td>yes</td> <td>left</td> </tr> <tr> <td>3</td> <td>yes</td> <td>no</td> <td>yes</td> <td>left</td> </tr> <tr> <td>4</td> <td>no</td> <td>yes</td> <td>no</td> <td>left</td> </tr> <tr> <td>5</td> <td>yes</td> <td>yes</td> <td>no</td> <td>left</td> </tr> <tr> <td>6</td> <td>no</td> <td>no</td> <td>no</td> <td>left</td> </tr> <tr> <td>7</td> <td>yes</td> <td>no</td> <td>no</td> <td>left</td> </tr> <tr> <td>8</td> <td>no</td> <td>yes</td> <td>yes</td> <td>right</td> </tr> <tr> <td>9</td> <td>yes</td> <td>yes</td> <td>yes</td> <td>right</td> </tr> <tr> <td>10</td> <td>no</td> <td>no</td> <td>yes</td> <td>right</td> </tr> <tr> <td>11</td> <td>yes</td> <td>no</td> <td>yes</td> <td>right</td> </tr> </table> </dd> 
 
<dd>An <i>arg</i> greater than 11 is treated as <b>0</b>. <i>mm</i>'s default is <b>0</b>.</dd> 
 
<dd>A second argument resets footnote numbering when a first-level heading is encountered. See <b>FS</b>.</dd></dl>
<dl> 
<dt><b>FE</b></dt> 
<dd>End footnote; see <b>FS</b>.</dd> 
<dt><b>FG</b> [<i>title</i> [<i>override</i> [<i>flag</i> [<i>ref-name</i>]]]]</dt> 
<dd>Caption a figure. Arguments are handled analogously to <b>EC</b>. The register <b>Fg</b> is the figure counter. The string <b>Capfg</b> precedes the figure number and any <i>title.</i> <i>mm</i> centers figure captions irrespective of the alignment of any enclosing display.</dd>
<dd>The package lists captioned figures in a table of contents (see <b>TC</b>) if the Boolean register <b>Lf</b> is true. The string <b>Lf</b> captions this list.</dd></dl>
<dl> 
<dt><b>FS</b> [<i>mark</i>]</dt> 
<dd>Start footnote. <i>mm</i> collects input into a footnote until the document calls <b>FE</b>, outputting it when the vertical drawing position nears the page bottom. By default, <i>mm</i> automatically numbers footnotes starting at 1; the number is available in register <b>Ftnum</b> and, with a trailing period, in string <b>F</b>. If desired, interpolate this string in the body text to format the footnote mark. <i>mm</i> interpolates string <b>F</b> prior to the footnote text. Footnotes are vertically separated by the product of registers <b>Fs</b> and <b>Lsp</b>. In <i>groff mm</i>, footnotes may be used in displays.</dd>
<dd>A <i>mark</i> argument, which need not be numeric, replaces the default footnote mark, leaving the string <b>F</b> unchanged. In that event, you must explicitly write any footnote mark to appear in the footnote itself.</dd></dl>
<dl> 
<dt><b>GETHN </b><i>ref-name </i>[<i>string</i>]</dt> 
<dd>Interpolate <i>ref-name</i>'s heading mark, or, if <i>string</i> is specified, store it there. In neither case does <b>GETHN</b> suffix the interpolation with space. See <b>INITR</b>.</dd> 
<dt><b>GETPN </b><i>ref-name </i>[<i>string</i>]</dt> 
<dd>Interpolate <i>ref-name</i>'s page number, or, if <i>string</i> is specified, store it there. In neither case does <b>GETPN</b> suffix the interpolation with space. See <b>INITR</b>.</dd> 
<dt><b>GETR </b><i>ref-name</i></dt> 
<dd>Retrieve location data for reference <i>ref-name</i>, call <b>GETHN</b> and <b>GETPN</b> to populate strings <b>Qrfh</b> and <b>Qrfn</b>, respectively, and interpolate string <b>Qrf</b> as an internal reference to it. See <b>INITR</b>.</dd> 
<dt><b>GETST </b><i>ref-name </i>[<i>string</i>]</dt> 
<dd>Interpolate <i>ref-name</i>'s auxiliary reference datum, or, if <i>string</i> is specified, store it there. In neither case does <b>GETST</b> suffix the interpolation with space. See <b>INITR</b>.</dd> 
<dt><b>H </b><i>level </i>[<i>title</i> [<i>suffix</i>]]</dt> 
<dd>Set a numbered section heading at <i>level</i>. <i>mm</i> calls <b>LC</b> to clear any lists, then produces numbered <i>heading marks</i> of the form <i>a</i>.<i>b</i>.<i>c</i>..., with up to fourteen levels of nesting. Each level's number increments automatically with each <b>H</b> call and is reset to zero when a more significant <i>level</i> is specified. “<b>1</b>” is the most significant or coarsest division of the document. Text after an <b>H</b> call is formatted as a paragraph; calling <b>P</b> is unnecessary.</dd>
<dd>The optional <i>title</i> must be double-quoted if it contains spaces. <i>mm</i> appends <i>suffix</i> to <i>title</i> in the body of the document, but omits it from any table of contents (see <b>TC</b>). This facility can be used to annotate the heading title with a footnote. <i>suffix</i> should not interpolate the <b>F</b> string; specify a footnote mark explicitly. See <b>FS</b>.</dd> 
 
<dd>Heading behavior is configurable. Several registers set <i>thresholds,</i> where heading levels at or below a threshold value are handled in one way, and those above it another. For example, <i>mm</i> populates a table of contents (see <b>TC</b>) with the title of a heading if its level is within the <b>Cl</b> register threshold.</dd> 
 
<dd><i>Heading layout.</i> Register <b>Ej</b> sets a threshold for page breaking (ejection) prior to a heading. If not preceded by a page break, a heading level within the threshold in register <b>Hps</b> is preceded by the amount of vertical space in register <b>Hps1</b>, and by the amount in <b>Hps2</b> otherwise. The <b>Hb</b> register sets a threshold at which a break occurs after the heading, and register <b>Hs</b> sets a threshold within which vertical space follows it. If the heading level is above both of these, and the paragraph is not numbered, <i>mm</i> produces a <i>run-in heading</i>; paragraph text follows on the same output line. Otherwise, register <b>Hi</b> configures the indentation of text after headings. Threshold register <b>Hc</b> permits centering; <i>mm</i> centers a heading with a level within both of the <b>Hb</b> and <b>Hc</b> thresholds.</dd> 
 
<dd><i>Heading typeface and size.</i> The <b>HF</b> string configures the fonts used for heading marks and titles at each level. The string <b>HP</b> likewise assigns a type size to each heading level. The hook macros <b>HX</b> and/or <b>HZ</b> can control the vertical spacing used by headings.</dd> 
 
<dd><i>Heading number format.</i> Registers named <b>H1</b> through <b>H14</b> store counters for each heading level. Their values are printed using Arabic numerals by default; see <b>HM</b>. The heading levels are catenated with dots for formatting; to typeset only the deepest, set the <b>Ht</b> register. Heading numbers are not suffixed with a trailing dot except when only the first level is output; to omit a dot in this case as well, clear the <b>H1dot</b> register.</dd> 
 
<dd><i>Customizing heading behavior.</i> <b>H</b> calls <b>HX</b>, <b>HY</b>, and <b>HZ</b> hook macros to further customize headings. These can change the heading's <i>mark</i> (the numbered portion before any heading title), its vertical spacing, and its vertical space requirements (for instance, to require a minimum quantity of subsequent output lines on the page, breaking the page otherwise). Define hook macros in expectation of the following parameters. The argument <i>declared-level</i> is the <i>level</i> argument to <b>H</b>, or <b>0</b> for unnumbered headings (see <b>HU</b>). <i>actual-level</i> is the same as <i>declared-level</i> for numbered headings, and the value of register <b>Hu</b> for unnumbered headings. <i>title-suffix</i> is the catenation of the corresponding arguments to <b>H</b> or <b>HU</b>.</dd></dl> <dl> 
<dt><b>HX </b><i>declared-level actual-level title-suffix</i></dt> 
<dd><i>mm</i> calls <b>HX</b> before setting the heading. Your definition may alter <b>}0</b>, <b>}2</b>, and <b>;3</b>.</dd>
</dl> <dl> 
<dt><b>}0 </b>(string)</dt> 
<dd>contains the heading mark plus two spaces if <i>declared-level</i> is non-zero, and otherwise is empty.</dd> 
<dt><b>;0 </b>(register)</dt> 
<dd>encodes a position for the text after the heading. 0 means that the heading is to be run in, 1 means that a break is to occur before the text, and 2 means that vertical space is to separate heading and text.</dd> 
<dt><b>}2 </b>(string)</dt> 
<dd>is the suffix that separates a run-in heading from the text. It contains two spaces if register <b>;0</b> is 0, and otherwise is empty.</dd> 
<dt><b>;3 </b>(register)</dt> 
<dd>contains the vertical space required for the heading to be typeset. If that amount is not available, the page is broken prior to the heading. The default is <b>2v</b>.</dd>
</dl> <dl> 
<dt><b>HY </b><i>declared-level actual-level title-suffix</i></dt> 
<dd><i>mm</i> calls <b>HY</b> after determining the heading typeface and size. It could be used to change indentation.</dd> 
<dt><b>HZ </b><i>declared-level actual-level title-suffix</i></dt> 
<dd><i>mm</i> calls <b>HZ</b> after formatting the heading, just before <b>H</b> or <b>HU</b> returns. It could be used to change the page header to include a section heading.</dd>
</dl> <dl> 
<dt><b>HC </b><i>[hyphenation-character]</i></dt> 
<dd>Set hyphenation character, selecting the default, “\%”, if called without argument.</dd> 
<dt><b>HM </b><i>[arg1 [arg2 [... [arg14]]]]</i></dt> 
<dd>Set the heading mark style. Each argument assigns the specified register format (see above) to the corresponding heading level. The default is <b>1</b> for all levels. An explicitly empty argument also indicates the default.</dd> 
<dt><b>HU </b><i>title</i><b> </b>[<i>suffix</i>]</dt> 
<dd>Set an unnumbered section heading with <i>title</i> and, as a <i>groff mm</i> extension, an optional <i>suffix.</i> The heading is treated as a numbered heading of the level stored in register <b>Hu</b>, but no heading mark is output; see <b>H</b>.</dd> 
<dt><b>I</b> [<i>italic-text </i>[<i>previous-font-text</i>]] ...</dt> 
<dd>Join <i>italic-text</i> in italics with <i>previous-font-text</i> in the previous font, without space between the arguments. If no arguments, switch font to italic style.</dd> 
<dt><b>IA</b> [<i>recipient-name</i> [<i>title</i>]]</dt> 
<dd>Specify the inside address in a letter. The arguments give each recipient a name and title. <i>mm</i> collects input into the inside address until the document calls <b>IE</b>, then outputs it. You can specify multiple recipients with empty <b>IA</b>/<b>IE</b> pairs; <i>mm</i> uses only the last address. See <b>LT</b>.</dd> 
<dt><b>IB</b> [<i>italic-text </i>[<i>bold-text</i>]] ...</dt> 
<dd>Join <i>italic-text</i> in italics with <i>bold-text</i> in boldface, without space between the arguments.</dd> 
<dt><b>IE</b></dt> 
<dd>End the inside address begun with <b>IA</b>.</dd> 
<dt><b>IND </b><i>argument </i>...</dt> 
<dd>If the Boolean register <b>Ref</b> is true, write an index entry as a specially prepared <i>roff</i> comment to the standard error stream, with each <i>argument</i> separated from its predecessor by a tab character. The entry's location information is arranged as configured by the most recent <b>INITI</b> call.</dd> 
<dt><b>INDP</b></dt> 
<dd>Output the index set up by <b>INITI</b> and populated by <b>IND</b> calls. By default, <b>INDP</b> calls <b>SK</b> and writes a centered caption interpolating the string <b>Index</b>. It then disables filling and calls <b>2C</b>; afterward, it restores filling and calls <b>1C</b>.</dd>
<dd>Define macros to customize this behavior. <b>INDP</b> calls <b>TXIND</b> before the caption, <b>TYIND</b> <i>instead</i> of writing the caption, and <b>TZIND</b> after formatting the index.</dd></dl>
<dl> 
<dt><b>INITI </b><i>location-type file-name </i><b></b>[<i>macro</i>]</dt> 
<dd>Initialize <i>groff mm</i>'s indexing system. Argument <i>location-type</i> selects how the location of each index entry is reported. <i>file-name</i> populates an internal string used later by <b>INDP</b>.</dd>
<dd> <table> <tr> <td>location-type</td> <td><b>Entry format</b></td> </tr> <tr> <td>N</td> <td>page number</td> </tr> <tr> <td>H</td> <td>heading mark</td> </tr> <tr> <td>B</td> <td>page number, tab character, heading mark</td> </tr> </table> </dd> 
 
<dd>If <i>macro</i> is specified, <i>groff mm</i> calls it for each index entry with the arguments given to <b>IND</b>.</dd></dl>
<dl> 
<dt><b>INITR </b><i>file-name-prefix</i></dt> 
<dd>Initialize the internal reference macros. Internal references are written to the standard error stream, which should be redirected into a file named file-name-prefix<i>.qrf</i>. <i><a href="/docs/linux/man/1-mmroff/">mmroff</a></i>(1) handles this and the two formatting passes it requires. The first pass identifies internal references; the second includes them. See <b>SETR</b>, <b>GETHN</b>, <b>GETPN</b>, and <b>GETST</b>.</dd> 
<dt><b>IR</b> [<i>italic-text </i>[<i>roman-text</i>]] ...</dt> 
<dd>Join <i>italic-text</i> in italics with <i>roman-text</i> in roman style, without space between the arguments.</dd> 
<dt><b>LB </b><i>text-indent mark-indent pad type</i><b> </b>[<i>mark-or-format</i> [<i>pre-item-space</i> [<i>pre-list-space</i>]]]</dt> 
<dd>Begin list. The macros <b>AL</b>, <b>BL</b>, <b>BVL</b>, <b>DL</b>, <b>ML</b>, <b>RL</b>, and <b>VL</b> call <b>LB</b> in various ways; they are simpler to use and may be preferred if they suit the desired purpose.</dd>
<dd><i>mm</i> tracks the nesting level of lists; the outermost is 0. It indents each list item (text formatted after an <b>LI</b> call) by <i>text-indent.</i> The mark is left-aligned at <i>mark-indent</i>, and padded on the left with <i>pad</i> ens of space. <i>type</i> determines the mark's format.</dd> 
 
<dd> <table> <tr> <td>type</td> <td><b>Output for a mark “x”</b></td> </tr> <tr> <td>0</td> <td>x</td> </tr> <tr> <td>1</td> <td>x.</td> </tr> <tr> <td>2</td> <td>x)</td> </tr> <tr> <td>3</td> <td>(x)</td> </tr> <tr> <td>4</td> <td>[x]</td> </tr> <tr> <td>5</td> <td>&lt;x&gt;</td> </tr> <tr> <td>6</td> <td>{x}</td> </tr> </table> </dd> 
 
<dd>If <i>type</i> is <b>0</b>, <i>mark-or-format</i> specifies each item's mark (which can be overridden by an argument to <b>LI</b>). If <i>mark-or-format</i> is empty (or the dummy character “<b>\&amp;</b>”) <i>mm</i> sets items at <i>mark-indent</i> with a hanging indent at <i>text-indent.</i></dd> 
 
<dd>If <i>type</i> is greater than zero, <i>mm</i> supplies an automatically incrementing numeric mark, and interprets <i>mark-or-format</i> as a register format.</dd> 
 
<dd>A <i>type</i> of <b>-1</b> causes <i>groff mm</i> to break the line after the mark even if it fits within <i>text-indent;</i> this is a <i>groff mm</i> extension.</dd> 
 
<dd>The last two arguments manage vertical space. Unless a list's nesting level is greater than the value of register <b>Ls</b>, its items are preceded by <i>pre-item-space</i> multiplied by the register <b>Lsp</b>; the default is <b>1</b>. <b>LB</b> precedes the list by <i>pre-list-space</i> multiplied by the register <b>Lsp</b>; the default is <b>0</b>.</dd></dl>
<dl> 
<dt><b>LC</b> [<i>list-level</i>]</dt> 
<dd>Clear list state. Active lists are terminated as if with <b>LE</b>, either all (the default) or only those from the current level down to <i>list-level</i> if specified.</dd> 
<dt><b>LE</b> [<b>1</b>]</dt> 
<dd>End list. The current list is terminated. An argument of <b>1</b> causes vertical space in the amount of register <b>Lsp</b> to follow the list.</dd> 
<dt><b>LI</b> [<i>mark</i> [<i>pad-prefix</i>]]</dt> 
<dd>Begin a list item. <i>mm</i> collects input into a list item until the document terminates the current list or calls <b>LI</b> again. By default, the item's text is preceded by any mark configured by the current list. If <i>mark</i> is the only argument, it replaces the mark configured in the corresponding <b>LB</b> call. If the width of the mark plus any <i>pad</i> specified in the <b>LB</b> call exceeds the text indentation, <i>groff mm</i> warns and uses one en of padding between the mark and the text. The presence of a second argument prefixes <i>mark</i> to the <b>LB</b>-configured mark and, as a <i>groff mm</i> extension, conditionally puts an unbreakable space between the prefix and mark per the argument's Boolean value.</dd> 
<dt><b>LO </b><i>option </i>[<i>value</i>]</dt> 
<dd>Specify letter options; see <b>LT</b>. By default, <i>mm</i> recognizes the following <i>option</i> values. See <b>IA</b> regarding the inside address and string <b>DT</b> regarding the date.</dd>
<dd> <table> <tr> <td>option</td> <td><b>Meaning and Effect</b></td> </tr> <tr> <td>AT</td> <td>Attention; put contents of string LetAT and value left-aligned after the inside address.</td> </tr> <tr> <td>CN</td> <td>Confidential; put value, or contents of string LetCN , left-aligned after the date.</td> </tr> <tr> <td>RN</td> <td>Reference; put contents of string LetRN and value after the confidential notation (if any) and the date, aligned with the latter.</td> </tr> <tr> <td>SA</td> <td>Salutation; put value, or contents of string LetSA , left-aligned after the inside address and the confidential notation (if any).</td> </tr> <tr> <td>SJ</td> <td>Subject; put contents of string LetSJ and value left-aligned after the inside address and the attention and salutation notations (if any). . In letter type “SP”, LetSJ is ignored and value is set in full capitals.</td> </tr> </table></dd></dl>
<dl> 
<dt><b>LT</b> [<i>style</i>]</dt> 
<dd>Format a letter in the designated <i>style,</i> defaulting to <b>BL</b> (see below). A letter begins with the writer's address (<b>WA</b>/<b>WE</b>), followed by the date (<b>ND</b>), the inside address (<b>IA</b>/<b>IE</b>), the body of the letter (<b>P</b> and other general-purpose <i>mm</i> macros), the formal closing (<b>FC</b>), the signature (<b>SG</b>), and notations (<b>NS</b>/<b>NE</b>). Any of these except the body text may be omitted. Letter options specified with <b>LO</b> add further annotations, which are extensible; see subsection “Internals” below.</dd>
<dd> <table> <tr> <td>style</td> <td><b>Description</b></td> </tr> <tr> <td>BL</td> <td>Blocked: the writer's address, date, formal closing, and signature are indented to the center of the line. . Everything else is left-aligned.</td> </tr> <tr> <td>SB</td> <td>Semi-blocked: as BL , but the first line of each paragraph is indented by \n[Pi] ens.</td> </tr> <tr> <td>FB</td> <td>Fully blocked: everything is left-aligned.</td> </tr> <tr> <td>SP</td> <td>Simplified: as FB , but a formal closing is omitted, and the signature is set in full capitals.</td> </tr> </table> </dd></dl>
<dl> 
<dt><b>MC </b><i>column-width </i>[<i>gutter-width</i>]</dt> 
<dd>Begin multi-column layout. <i>groff mm</i> creates as many columns of <i>column-width</i> as the line length will permit. <i>gutter-width</i> is the interior spacing between columns. It defaults to <i>column-width</i>/15. <b>NCOL</b> moves to the next column, and <b>1C</b> returns to single-column layout. <b>MC</b> is a <i>groff mm</i> extension, generalizing <b>2C</b>. See <b>MULB</b> for an alternative.</dd> 
<dt><b>ML </b><i>mark</i> [<i>text-indent</i> [<b>1</b>]]</dt> 
<dd>Start a <i>marked list;</i> the <i>mark</i> argument precedes each item. <i>text-indent</i> overrides the default indentation of the list items, which is the width of <i>mark</i> plus one en. A third argument suppresses the vertical space that normally precedes each list item; see register <b>Lsp</b>. Vertical space in the amount of <b>Lsp</b> precedes the list itself, but does not accumulate with pre-item space when this list is nested in another. <b>ML</b> calls <b>LB</b>; use <b>LI</b> to declare list items, and <b>LE</b> to end the list.</dd> 
<dt><b>MT</b> [<i>type</i> [<i>addressee</i>]]</dt> 
<dd>Select memorandum type. These correspond to formats used by AT&amp;T Bell Laboratories, where the <i>mm</i> package was initially developed, affecting the document layout. Some of these included a cover page with a caption categorizing the document. <i>groff mm</i> uses <i>type</i> to construct the file name <i>/usr/share/groff/1.24.1/tmac/mm/</i>type<i>.MT</i> and load it with the <b>mso</b> request. Memorandum types 0 to 5 are supported; any other value of <i>type</i> is mapped to type 6. Omitting <i>type</i> implies <b>1</b>. <i>addressee</i> sets a string analogous to one used by AT&amp;T cover page macros not implemented in <i>groff mm</i>.</dd>
<dd> <table> <tr> <td>type</td> <td><b>Description</b></td> </tr> <tr> <td>0</td> <td>normal memorandum; no caption</td> </tr> <tr> <td>1</td> <td>captioned “TECHNICAL MEMORANDUM”</td> </tr> <tr> <td>2</td> <td>captioned “INTERNAL MEMORANDUM”</td> </tr> <tr> <td>3</td> <td>captioned “ADMINISTRATIVE MEMORANDUM”</td> </tr> <tr> <td>4</td> <td>released paper</td> </tr> <tr> <td>5</td> <td>external letter</td> </tr> <tr> <td><i>string</i></td> <td>captioned <i>string</i></td> </tr> </table> </dd> 
 
<dd>See <b>COVER</b> for a more flexible cover page mechanism.</dd></dl>
<dl> 
<dt><b>MOVE </b><i>y-pos [x-pos [line-length]]</i></dt> 
<dd>Move to a position, setting page offset to <i>x-pos</i>. If <i>line-length</i> is not given, the difference between current and new page offset is used. Use <b>PGFORM</b> without arguments to return to normal.</dd> 
<dt><b>MULB</b> <i>cw1 sp1 </i>[<i>cw2 sp2</i>] ... <i>cwn</i></dt> 
<dd>Begin alternative multi-column mode. All column widths <i>cw</i>i must be specified, as must the amount of space <i>sp</i>i between each column pair. <b>MULB</b> uses a diversion and operates in a separate environment.</dd> 
<dt><b>MULE</b></dt> 
<dd>End alternative multi-column mode and emit the columns.</dd> 
<dt><b>MULN</b></dt> 
<dd>Start next column in alternative column mode.</dd> 
<dt><b>NCOL</b></dt> 
<dd>Start next column (only when using <b>2C</b> or <b>MC</b>). Contrast with <b>MULN</b>.</dd> 
<dt><b>ND</b> [<i>arg</i>]</dt> 
<dd>Set the document's date. <i>mm</i> does not interpret <i>arg</i>; it can be a revision identifier (or empty). <i>mm</i> calls <b>ND</b> itself when initializing.</dd> 
<dt><b>NE</b></dt> 
<dd>End notation begun with <b>NS</b>; filling is enabled.</dd> 
<dt><b>nP </b>[<i>type</i>]</dt> 
<dd>As <b>P</b>, but set a paragraph number in the form <i>x</i>.<i>yy</i>, where <i>x</i> is the number of the second heading level, and <i>yy</i> increments with each <b>nP</b> call; its value is not reset when the second-level heading number changes. <i>mm</i> uses a register format of “00” for <i>yy.</i></dd> 
<dt><b>NS</b> [<i>code</i> [<b>1</b>]]</dt> 
<dd>Declare notations, typically for letters or memoranda, of the type specified by <i>code</i>. The text corresponding to <i>code</i> is output, and filling is disabled until the document calls <b>NE</b>. Typically, a list of names or attachments lies within <b>NS</b>/<b>NE</b>. If <i>code</i> is absent or does not match one of the values listed under the <b>Letns</b> string description below, each line of notations is formatted as “Copy (<i>line</i>) to”. If a second argument, conventionally <b>1</b>, is given, <i>code</i> becomes the entire notation and <b>NE</b> is not necessary. In <i>groff mm</i>, you can set up further notations to be recognized by <b>NS</b>; see the strings <b>Letns</b> and <b>Letnsdef</b> below.</dd> 
<dt><b>OF </b>[<b>&quot;'</b><i>left</i><b>'</b><i>center</i><b>'</b><i>right</i><b>'&quot;</b>]</dt> 
<dd>Define the odd-page footer, which is formatted just above the normal page footer on odd-numbered pages. See <b>PF</b>. <b>OF</b> defines the string <b>EOPof</b>.</dd> 
<dt><b>OH </b>[<b>&quot;'</b><i>left</i><b>'</b><i>center</i><b>'</b><i>right</i><b>'&quot;</b>]</dt> 
<dd>Define the odd-page header, which is formatted just below the normal page header on odd-numbered pages. See <b>PH</b>. <b>OH</b> defines the string <b>TPoh</b>.</dd> 
<dt><b>OP</b></dt> 
<dd>Ensure that subsequent text is formatted at the top of an odd-numbered page; no page break is performed if the drawing position is already there.</dd> 
<dt><b>P</b> [<i>type</i>]</dt> 
<dd>Begin new paragraph. If <i>type</i> is missing or <b>0</b>, <b>P</b> sets the paragraph fully left-aligned. A <i>type</i> of <b>1</b> indents the first line by <b>\[Pi]</b> ens. Set the register <b>Pt</b> to select a default paragraph indentation style. The register <b>Ps</b> determines the amount of vertical space between paragraphs.</dd>
<dd>To set a paragraph with a hanging indent, use <b>VL</b> with the desired indentation as the argument, <b>LI</b> (with no argument), and <b>LE</b>.</dd></dl>
<dl> 
<dt><b>PE</b></dt> 
<dd>End picture input preprocessed by <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1); see <b>PS</b>.</dd> 
<dt><b>PF </b>[<b>&quot;'</b><i>left</i><b>'</b><i>center</i><b>'</b><i>right</i><b>'&quot;</b>]</dt> 
<dd>Define the page footer. The footer is formatted at the bottom of each page; the argument is otherwise as described in <b>PH</b>. <b>PF</b> defines the string <b>EOPf</b>. See <b>EF</b>, <b>OF</b>, and <b>EOP</b>.</dd> 
<dt><b>PGFORM</b> [<i>line-length</i> [<i>page-length</i> [<i>page-offset</i> [<b>1</b>]]]]</dt> 
<dd>Set line length, page length, and/or page offset. This macro can be used for letterheads and similar. It is normally the first macro call in a file, though it is not necessary. <b>PGFORM</b> can be used without arguments to reset everything after a <b>MOVE</b> call. A line break is done unless the fourth argument is given. This can be used to avoid the page number on the first page while setting new width and length. (It seems as if this macro sometimes doesn't work too well. Use the command-line arguments to change line length, page length, and page offset instead.)</dd> 
<dt><b>PGNH</b></dt> 
<dd>Suppress header on the next page. To suppress a header on the first page, call this macro prior to formatting any text in the document. Also see register <b>N</b>.</dd> 
<dt><b>PH </b>[<b>&quot;'</b><i>left</i><b>'</b><i>center</i><b>'</b><i>right</i><b>'&quot;</b>]</dt> 

</dl>
<p>Define the page header, formatted at the top of each page, as the argument, where <i>left</i>, <i>center</i>, and <i>right</i> are aligned to the respective locations on the line. A “<b>%</b>” character in <i>arg</i> is replaced by the page number. If the argument is absent, no page header is set. The default page header is</p>
<pre>&quot;''- % -''&quot;
</pre>
<p>which centers the page number between hyphens and formats nothing at the upper left and right. Header macros call <b>PX</b> (if defined) after formatting the header. <b>PH</b> defines the string <b>TPh</b>. See <b>EH</b>, <b>OH</b>, and <b>TP</b>.</p>
<dl> 
<dt><b>PIC</b> [<b>-B</b>] [<b>-C</b>|<b>-I </b><i>n</i>|<b>-L</b>|<b>-R</b>] <i>file</i> [<i>width</i> [<i>height</i>]]</dt> 
<dd>Include PostScript document <i>file</i>. The optional <b>-B</b> argument draws a box around the picture. The optional <b>-L</b>, <b>-C</b>, <b>-R</b>, and <b>-I </b><i>n</i> arguments align the picture or indent it by <i>n</i>. By default, the picture is left-aligned. Optional <i>width</i> and <i>height</i> arguments resize the picture. Use of this macro requires two-pass processing; see <b>INITR</b> and <i><a href="/docs/linux/man/1-mmroff/">mmroff</a></i>(1).</dd> 
<dt><b>PS</b></dt> 
<dd>Start picture input preprocessed by <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1).</dd> 
<dt><b>PY</b></dt> 
<dd>As <b>PE</b>, but with “flyback”, returning the drawing position to where it was prior to the picture. This is a <i>groff mm</i> extension.</dd> 
<dt><b>R</b> [<i>roman-text </i>[<i>previous-font-text</i>]] ...</dt> 
<dd>Join <i>roman-text</i> in roman style with <i>previous-font-text</i> in the previous font, without space between the arguments. If no arguments, switch font to roman style.</dd> 
<dt><b>RB</b> [<i>roman-text </i>[<i>bold-text</i>]] ...</dt> 
<dd>Join <i>roman-text</i> in roman style with <i>bold-text</i> in boldface, without space between the arguments.</dd> 
<dt><b>RD</b> [<i>prompt </i>[<i>div </i>[<i>str</i>]]]</dt> 
<dd>Write <i>prompt</i> (if specified, a tab and colon “:” to the standard error stream and read response from standard input stream, optionally into a diversion <i>div</i> and/or string <i>str.</i> Interpolate the saved text by calling its name like a macro. If <i>string</i> is present, the input is also stored in a string of that name.</dd> 
<dt><b>RF</b></dt> 
<dd>End a bibliographic reference citiation started with <b>RS</b>. See <b>RP</b>.</dd> 
<dt><b>RI</b> [<i>roman-text </i>[<i>italic-text</i>]] ...</dt> 
<dd>Join <i>roman-text</i> in roman style with <i>italic-text</i> in italics, without space between the arguments.</dd> 
<dt><b>RL</b> [<i>text-indent</i> [<b>1</b>]]</dt> 
<dd>Begin an auto-incrementing numbered list, where item numbers start at one and set between square brackets. A <i>text-indent</i> argument overrides register <b>Li</b>. A second argument suppresses the vertical space that normally precedes each list item; see register <b>Lsp</b>. Vertical space in the amount of <b>Lsp</b> precedes the list itself, but does not accumulate with pre-item space when this list is nested in another. <b>RL</b> calls <b>LB</b>; use <b>LI</b> to declare list items, and <b>LE</b> to end the list. “RL” is a mnemonic for “reference list”, but this macro has no relationship with <i>mm</i>'s bibliographic reference list facilities.</dd> 
<dt><b>RP</b> [<i>suppress-counter-reset</i> [<i>page-ejection-policy</i>]]</dt> 
<dd>Format a reference list, listing items accumulated within <b>RS</b>/<b>RF</b> pairs. The reference counter is reset unless the first argument is <b>1</b>. Normally, page breaks occur before and after the references are output; the register <b>Rpej</b> configures this behavior, and a second argument overrides its value. <b>TC</b> calls <b>RP</b> automatically if references have accumulated.</dd>
<dd><i>groff mm</i> calls <b>LB</b> to format the reference list; the <b>Rpfmt</b> string configures the list's appearance. Setting register <b>Ls</b> to <b>0</b> suppresses spacing after the list. The string <b>Rp</b> contains the reference list caption.</dd></dl>
<dl> 
<dt><b>RPX</b></dt> 
<dd>This hook macro assumes responsibility for formatting the heading of the reference page that <b>RP</b> produces. If not defined (the default), <i>mm</i> sets the reference list caption in the string <b>Rp</b> after two vees of space, centered in italics, followed by another vee of space.</dd> 
<dt><b>RS</b> [<i>reference-string</i>]</dt> 
<dd>Begin citation of an automatically numbered bibliographic reference entry. <i>mm</i> collects input into a reference entry until the document calls <b>RF</b>. A subsequent <b>RP</b> call emits the accumulated entries. References are numbered starting at 1; the register <b>:R</b> stores the most recently assigned number. Interpolate the string <b>Rf</b> where the reference mark should be, then place the entry between <b>RS</b> and <b>RF</b> calls on text lines after the reference mark. The <b>Rfstyle</b> register determines whether the mark is bracketed, superscripted, or both. If <i>reference-string</i> is specified, <i>mm</i> also stores the reference mark in a string of that name.</dd> 
<dt><b>S</b> [<i>type-size</i> [<i>vertical-spacing</i>]]</dt> 
<dd>Set type size and vertical spacing. Each argument is a <i>groff</i> measurement, using an appropriate scaling unit and an optional <b>+</b> or <b>-</b> prefix to increment or decrement the current value. An argument of <b>P</b> restores the previous value, <b>C</b> retains the current value, and <b>D</b> requests the default. <i>mm</i> treats an empty or omitted argument as <b>P</b>.</dd> 
<dt><b>SA</b> [<i>mode</i>]</dt> 
<dd>Set or restore the default enablement of adjustment. Specify <b>0</b> or <b>1</b> as <i>mode</i> to set a document's default explicitly; <i>groff mm</i> assumes <b>1</b>. Invoke the <b>na</b> request as desired to temporarily suspend adjustment. <b>H</b> and <b>HU</b>, and <b>SA</b> when called without a <i>mode</i> argument, restore the default adjustment.</dd> 
<dt><b>SETR </b><i>ref-name </i>[<i>string</i>]</dt> 
<dd>Create reference <i>ref-name</i>, storing its heading and page numbers. If <i>string</i> is present, <i>groff mm</i> saves it as an auxiliary datum for retrieval by <b>GETST</b>. See <b>INITR</b>.</dd> 
<dt><b>SG </b>[<i>arg</i> [<b>1</b>]]</dt> 
<dd>Output author signature block(s) in <b>LT</b> letters and <b>MT</b> memoranda. The format of a signature block depends on the letter or memorandum type. See subsection “Internals” below.</dd>
<dd><b>LT</b> letters emit a signature for one author at most (see <b>WA</b>). The author's title, if any, is set on the next line, indented to align with the name, except in letter type “SP”, where it is set in full capitals (like the name) after a comma and space.</dd> 
 
<dd>Memorandum type 4 uses no signature block. In other memoranda, each of an author's titles is set on a subsequent line, indented to align with the name. They furthermore encode a secretarial annotation including the location, department, and initials specified in each author's <b>AU</b> call, followed by any <i>arg</i>, writing it at the left margin preceding the last author's name, or preceding the first if a second <b>SG</b> argument is present.</dd></dl>
<dl> 
<dt><b>SK</b> [<i>n</i>]</dt> 
<dd>Skip <i>n</i> pages. If <i>n</i> is <b>0</b> or omitted, <i>mm</i> breaks the page if necessary. Otherwise, <i>mm</i> prints <i>n</i> pages, blank except for any headers and footers.</dd> 
<dt><b>SM </b><i>text </i>[<i>post</i>]</dt> 
 
<dt><b>SM </b><i>pre text post</i></dt> 
<dd>Format <i>text</i> at a smaller type size, joined with any specified <i>pre</i> and <i>post</i> at normal size, without space between the arguments.</dd> 
<dt><b>SP</b> [<i>distance</i>]</dt> 
<dd>Space downward by <i>distance.</i> Multiple <b>SP</b> calls in sequence produce only the largest of the specified <i>distances.</i> <b>SP</b> accepts boundary-relative motions specified with a prefixed <b>|</b> operator, but not negative ones.</dd>
<dd><b>SP</b> has no effect when the drawing position is at the top of the page. Put the dummy character escape sequence <b>\&amp;</b> (followed by <b>\c</b> if desired to prevent a break) on a text line prior to an <b>SP</b> call to overcome this restriction.</dd></dl>
<dl> 
<dt><b>TAB</b></dt> 
<dd>Reset tab stops to every 5 ens. The <b>ta</b> request customizes them.</dd> 
<dt><b>TB</b> [<i>title</i> [<i>override</i> [<i>flag</i> [<i>ref-name</i>]]]]</dt> 
<dd>Caption a table. Arguments are handled analogously to <b>EC</b>. The register <b>Tb</b> is the table counter. The string <b>Captb</b> precedes the table number and any <i>title.</i> <i>mm</i> centers table captions irrespective of the alignment of any enclosing display.</dd>
<dd>The package lists captioned tables in a table of contents (see <b>TC</b>) if the Boolean register <b>Lt</b> is true. The string <b>Lt</b> captions this list.</dd></dl>
<dl> 
<dt><b>TC</b> [<i>slevel </i>[<i>spacing </i>[<i>tlevel </i>[<i>tab </i>[<i>h1 </i>[<i>h2 </i>[<i>h3 </i>[<i>h4 </i>[<i>h5</i>]]]]]]]]]</dt> 
<dd>Output table of contents. This macro is normally the last called in the document. It flushes any pending displays and, if any references are pending (see <b>RS</b>), calls <b>RP</b>. It then begins a new page with the contents caption, stored in the string <b>Captc</b>, centered at the top. The entries follow after three vees of space. Each entry is a saved section (number and) heading title (see the <b>Cl</b> register), along with its associated page number. By default, <i>mm</i> indents an entry by an amount corresponding to its heading level and the maximum heading length encountered at that heading level; if defined, the string <b>Ci</b> overrides these indentations. Entries at heading levels up to and including <i>slevel</i> are preceded by <i>spacing</i> vees of space. Entries at heading levels up to and including <i>tlevel</i> are followed by a leader and a right-aligned page number. If the Boolean-valued <i>tab</i> argument is true, the leader is replaced with horizontal motion in the same amount. For entries above heading level <i>tlevel</i>, the page number follows the heading text after a word space. Each argument <i>h1</i>...<i>h5</i> appears in order on its own line, centered, above the contents caption. Page numbering restarts at 1, in register format “i”. If the <b>Oc</b> register is true, numbering of these pages is suppressed.</dd>
<dd>If the document calls <b>TC</b> with at most four arguments, <i>mm</i> calls the hook macro <b>TX</b> prior to formatting the contents caption, and <b>TY</b> (if defined) <i>instead</i> of formatting the contents caption.</dd> 
 
<dd><i>mm</i> then presents lists of figures, tables, equations, and exhibits, in that order. A list appears only if at least one such captioned item is present, and if its corresponding register (<b>Le</b>, <b>Lf</b>, <b>Lt</b>, or <b>Lx</b>) is set. <b>TX</b><i>xx</i> and <b>TY</b><i>xx</i> macros, where <i>xx</i> is “FG”, “TB”, “EC”, or “EX”, and strings <b>Capfg</b>, <b>Captb</b>, <b>Capec</b>, and <b>Capex</b> analogously configure the output of each captioned list.</dd></dl>
<dl> 
<dt><b>TE</b></dt> 
<dd>End <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1) table. See <b>TS</b>.</dd> 
<dt><b>TH</b></dt> 
<dd>Mark the end of a <b>TS</b>/<b>TE</b> table heading. When a table spans multiple pages, the heading repeats at the top of each page. <i>groff mm</i> does not implement the <b>N</b> argument supported by DWB.</dd> 
<dt><b>TL</b> [<i>charging-case-number</i> [<i>filing-case-number</i>]]</dt> 
<dd>Begin document title. <i>mm</i> collects input into the title until a subsequent <b>AU</b> call and formats it as directed by the <b>MT</b> memorandum type or cover page macros. <i>mm</i> saves <i>charging-case-number</i> and <i>filing-case-number</i> for use in all memorandum types except 4.</dd> 
<dt><b>TM </b><i>number</i> ...</dt> 
<dd>Declare technical memorandum number(s) used with <b>MT</b> memoranda.</dd> 
<dt><b>TP</b></dt> 
<dd><i>mm</i> calls this hook macro in lieu of normal page header layout. The package uses a separate environment to format headers and footers. See <b>EOP</b>.</dd>
<dd> <table> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center;"><b>Strings available to TP</b></td> </tr> <tr> <td><b>TPh</b></td> <td>argument to <b>PH</b></td> </tr> <tr> <td><b>TPeh</b></td> <td>argument to <b>EH</b></td> </tr> <tr> <td><b>TPoh</b></td> <td>argument to <b>OH</b></td> </tr> </table> </dd></dl>
<dl> 
<dt><b>TS </b>[<b>H</b>]</dt> 
<dd>Start <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1) table. Argument “H” tells <i>mm</i> that the table's heading should repeat after page breaks. See <b>TE</b>, <b>TH</b>, and <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1).</dd> 
<dt><b>VERBON</b> [<i>format</i> [<i>type-size</i> [<i>font</i>]]]</dt> 
<dd>Begin display of verbatim content. <i>format</i> controls several parameters. Add up the values of desired features; the default is <b>0</b>. Further arguments configure the <i>type-size</i> in typographical points (on typesetting devices), and the face (<i>font</i>). On typesetting devices, the default face is <b>CR</b> (Courier roman), a monospaced font: all glyphs are equally wide.</dd>
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Effect</b></td> </tr> <tr> <td>1</td> <td>Disable the formatter's escape character (\).</td> </tr> <tr> <td>2</td> <td>Vertically space before the display.</td> </tr> <tr> <td>4</td> <td>Vertically space after the display.</td> </tr> <tr> <td>8</td> <td>Number output lines; call formatter's nm request with arguments in string Verbnm .</td> </tr> <tr> <td>16</td> <td>Indent by the amount stored in register Verbin .</td> </tr> </table> </dd></dl>
<dl> 
<dt><b>VERBOFF</b></dt> 
<dd>End verbatim display.</dd> 
<dt><b>VL</b> [<i>text-indent</i> [<i>mark-indent</i> [<b>1</b>]]]</dt> 
<dd>Begin variable-item (or “tagged”) list. Each item should supply its own mark, or tag. A <i>text-indent</i> argument overrides register <b>Pi</b>; <i>mark-indent</i> sets the distance from the indentation of the current list to the mark. A third argument suppresses the vertical space that normally precedes each list item; see register <b>Lsp</b>. Vertical space in the amount of <b>Lsp</b> precedes the list itself, but does not accumulate with pre-item space when this list is nested in another. <b>RL</b> calls <b>LB</b>; use <b>LI</b> to declare list items, and <b>LE</b> to end the list.</dd> 
<dt><b>VM [-T] [</b><i>top [bottom]]</i></dt> 
<dd>Configure vertical margins.</dd>
<dd>Without a <b>-T</b> argument, increment the top and bottom margins by <i>top</i> and <i>bottom</i>, respectively. If absent, set the corresponding margin to zero.</dd> 
 
<dd>With the <b>-T</b> argument, set the top and bottom margins to <i>top</i> and <i>bottom</i>, respectively. If absent, set the respective margin to the default (top: <b>7v</b>, bottom: <b>6v</b>).</dd> 
 
<dd>We recommend defining the hook macros <b>TP</b> and/or <b>EOP</b> if using <b>-T</b> and setting top and/or bottom margin to values less than the default. <i>groff mm</i> exposes this undocumented DWB macro to enable greater user control of page layout.</dd></dl>
<dl> 
<dt><b>WA</b> [<i>writer's-name</i> [<i>title</i>]]</dt> 
<dd>Specify the writer(s) of an <b>LT</b> letter. <i>mm</i> collects input into the writer's address until the document calls <b>WE</b>, then outputs it. You can specify multiple writers with empty <b>WA</b>/<b>WE</b> pairs; only the last address is used. The arguments give each writer a name and title.</dd> 
<dt><b>WC</b> [<i>format</i> ...]</dt> 
<dd>Control width of footnotes and displays.</dd>
</dl> <table> <tr> <td>format</td> <td><b>Effect</b></td> </tr> <tr> <td><b>N</b></td> <td>equivalent to “ &quot;-WF -FF -WD&quot; ” . (default)</td> </tr> <tr> <td><b>WF</b></td> <td>set footnotes at full line length, even in two-column mode .</td> </tr> <tr> <td><b>-WF</b></td> <td>set footnotes using column line length</td> </tr> <tr> <td><b>FF</b></td> <td>apply width of first footnote to encountered to subsequent ones</td> </tr> <tr> <td><b>-FF</b></td> <td>footnote width determined by WF and -WF</td> </tr> <tr> <td><b>WD</b></td> <td>set displays at full line length, even in two-column mode .</td> </tr> <tr> <td><b>-WD</b></td> <td>set displays using column line length</td> </tr>
</table> <dl> 
<dt><b>WE</b></dt> 
<dd>End the writer's address begun with <b>WA</b>.</dd>
</dl> <h2>Strings</h2>
<p>Many <i>mm</i> strings interpolate predefined, localizable text. We present their contents in quotation marks.</p>
<dl> 
<dt><b>Abstract</b></dt> 
<dd>“ABSTRACT”</dd> 
<dt><b>App</b></dt> 
<dd>“APPENDIX”</dd> 
<dt><b>Apptxt</b></dt> 
<dd>stores the <i>title</i> argument to the most recent <b>APP</b> call.</dd> 
<dt><b>Aumt</b></dt> 
<dd>lists space-separated indices of positional arguments to the <b>AU</b> macro that should be suppressed from appearance in the document heading on the first page of <b>MT</b> memorandum types 0–3 and 6. By default, it is undefined; all arguments are formatted except the second (author initials).</dd> 
<dt><b>BU</b></dt> 
<dd>interpolates a bullet mark, <b>\[bu]</b>.</dd> 
<dt><b>Capec</b></dt> 
<dd>“Equation”</dd> 
<dt><b>Capex</b></dt> 
<dd>“Exhibit”</dd> 
<dt><b>Capfg</b></dt> 
<dd>“Figure”</dd> 
<dt><b>Captb</b></dt> 
<dd>“Table”</dd> 
<dt><b>Captc</b></dt> 
<dd>“CONTENTS”</dd> 
<dt><b>Ci</b></dt> 
<dd>assigns indentation amounts used by each heading level listed in a table of contents, in one-to-one correspondence, overriding those computed by <b>TC</b>. Each word must be a horizontal measurement (like “<b>1i</b>”).</dd> 
<dt><b>DT</b></dt> 
<dd>stores the date or other identifier set by <b>ND</b>, if called, and otherwise one constructed using the formatter's date registers; see <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1). The <i>groff</i> locale determines its format, but register <b>Isodate</b> may override it.</dd> 
<dt><b>EM</b></dt> 
<dd>interpolates an em dash, <b>\[em]</b>.</dd> 
<dt><b>F</b></dt> 
<dd>interpolates an automatically numbered footnote mark; the number is used by the next <b>FS</b> call without an argument. In <i>troff</i> mode, the mark is superscripted; in <i>nroff</i> mode, it is surrounded by square brackets.</dd> 
<dt><b>H1txt</b></dt> 
<dd>stores the text of the current first-level heading; <b>H</b> and <b>HU</b> update it, as does <b>TC</b> when processing table of contents entries and captions of displayed figures, tables, equations, and exhibits.</dd> 
<dt><b>HF</b></dt> 
<dd>assigns font identifiers, separated by spaces, to heading levels in one-to-one correspondence. Each identifier may be a font mounting position, font name, or style name. Omitted values are assumed to be 1. The default is “<b>2 2 2 2 2 2 2 2 2 2 2 2 2 2</b>”, which places all headings in italics. DWB's default was “<b>3 3 2 2 2 2 2</b>”.</dd> 
<dt><b>HP</b></dt> 
<dd>assigns type sizes, separated by spaces, to heading levels in one-to-one correspondence. <i>groff mm</i> interprets each size in typographical points, translating zero values to <b>10</b>. Omitted values are assumed to be 0 (and are translated accordingly). The default is “<b>0 0 0 0 0 0 0 0 0 0 0 0 0 0</b>”.</dd> 
<dt><b>Index</b></dt> 
<dd>“INDEX”</dd> 
<dt><b>Le</b></dt> 
<dd>“LIST OF EQUATIONS”</dd> 
<dt><b>Letfc</b></dt> 
<dd>“Yours very truly,” (see <b>FC</b>)</dd> 
<dt><b>Letapp</b></dt> 
<dd>“APPROVED:” (see <b>AV</b>)</dd> 
<dt><b>LetAT</b></dt> 
<dd>“ATTENTION:” (see <b>LO</b>)</dd> 
<dt><b>LetCN</b></dt> 
<dd>“CONFIDENTIAL” (see <b>LO</b>)</dd> 
<dt><b>Letdate</b></dt> 
<dd>“Date” (see <b>AV</b>)</dd> 
<dt><b>Letns</b></dt> 
<dd>is a group of strings structuring the notations produced by <b>NS</b>. If the <i>code</i> argument to <b>NS</b> has no corresponding string, the notation is included between parentheses, prefixed with <b>Letns!copy</b>, and suffixed with <b>Letns!to</b>. Observe the spaces after “Copy” and before “to”.</dd>
</dl> 
<table> <tr> <td><b>NS code</b></td> <td><b>String</b></td> <td><b>Contents</b></td> </tr> <tr> <td>0</td> <td>Letns!0</td> <td>Copy to</td> </tr> <tr> <td>1</td> <td>Letns!1</td> <td>Copy (with att.) to</td> </tr> <tr> <td>2</td> <td>Letns!2</td> <td>Copy (without att.) to</td> </tr> <tr> <td>3</td> <td>Letns!3</td> <td>Att.</td> </tr> <tr> <td>4</td> <td>Letns!4</td> <td>Atts.</td> </tr> <tr> <td>5</td> <td>Letns!5</td> <td>Enc.</td> </tr> <tr> <td>6</td> <td>Letns!6</td> <td>Encs.</td> </tr> <tr> <td>7</td> <td>Letns!7</td> <td>Under separate cover</td> </tr> <tr> <td>8</td> <td>Letns!8</td> <td>Letter to</td> </tr> <tr> <td>9</td> <td>Letns!9</td> <td>Memorandum to</td> </tr> <tr> <td>10</td> <td>Letns!10</td> <td>Copy (with atts.) to</td> </tr> <tr> <td>11</td> <td>Letns!11</td> <td>Copy (without atts.) to</td> </tr> <tr> <td>12</td> <td>Letns!12</td> <td>Abstract Only to</td> </tr> <tr> <td>13</td> <td>Letns!13</td> <td>Complete Memorandum to</td> </tr> <tr> <td>14</td> <td>Letns!14</td> <td>CC</td> </tr> <tr> <td>—</td> <td>Letns!copy</td> <td>Copy <i>(with trailing space)</i></td> </tr> <tr> <td>—</td> <td>Letns!to</td> <td> to <i>(note leading space)</i></td> </tr>
</table> <dl> 
<dt><b>Letnsdef</b></dt> 
<dd>selects the notation format when <b>NS</b> is given no argument. The default is <b>0</b>.</dd> 
<dt><b>LetRN</b></dt> 
<dd>“In reference to:” (see <b>LO</b>)</dd> 
<dt><b>LetSA</b></dt> 
<dd>“To Whom It May Concern:” (see <b>LO</b>)</dd> 
<dt><b>LetSJ</b></dt> 
<dd>“SUBJECT:” (see <b>LO</b>)</dd> 
<dt><b>Lf</b></dt> 
<dd>“LIST OF FIGURES”</dd> 
<dt><b>Lt</b></dt> 
<dd>“LIST OF TABLES”</dd> 
<dt><b>Lx</b></dt> 
<dd>“LIST OF EXHIBITS”</dd> 
<dt><b>MO1</b></dt> 
 
<dt>...</dt> 
 
<dt><b>MO12</b></dt> 
<dd>“January” through “December”</dd> 
<dt><b>Qrf</b></dt> 
<dd>“See chapter \E*[Qrfh], page \En[Qrfp].” If your document uses multiple heading levels, you might redefine this string to use the word “section” instead of “chapter”.</dd> 
<dt><b>Qrfh</b></dt> 
<dd>stores the heading mark corresponding to the most recent <b>GETR</b> call.</dd> 
<dt><b>Qrfp</b></dt> 
<dd>stores the page number corresponding to the most recent <b>GETR</b> call.</dd> 
<dt><b>Rf</b></dt> 
<dd>interpolates an automatically numbered reference mark; the number is used by the next <b>RS</b> call.</dd> 
<dt><b>Rp</b></dt> 
<dd>“REFERENCES”</dd> 
<dt><b>Rpfmt</b></dt> 
<dd>specifies the <b>LB</b> arguments that <i>groff mm</i> uses to format the items in an <b>RP</b> reference list. The default is “<b>\\n[Li] 0 1 0 \&amp; 0</b>”.</dd> 
<dt><b>Rg</b></dt> 
<dd>interpolates the registered (trade) mark sign.</dd> 
<dt><b>Sm</b></dt> 
<dd>interpolates the service mark sign.</dd> 
<dt><b>Tcstatus</b></dt> 
<dd>interpolates an indicator of the <b>TC</b> macro's processing status. If <b>TC</b> is not operating, it is empty. User-defined <b>TP</b> or <b>EOP</b> macros might condition page headers or footers on its contents.</dd>
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>co</td> <td>Table of contents</td> </tr> <tr> <td>fg</td> <td>List of figures</td> </tr> <tr> <td>tb</td> <td>List of tables</td> </tr> <tr> <td>ec</td> <td>List of equations</td> </tr> <tr> <td>ex</td> <td>List of exhibits</td> </tr> <tr> <td>ap</td> <td>Appendix</td> </tr> </table> </dd></dl>
<dl> 
<dt><b>Tm</b></dt> 
<dd>interpolates ™, the trade mark sign.</dd> 
<dt><b>Verbnm</b></dt> 
<dd>supplies argument(s) to the <b>nm</b> request employed by the <b>VERBON</b> macro. The default is <b>1</b>.</dd>
</dl> <h2>Registers</h2>
<p>Default register values, where meaningful, are shown in parentheses.</p>
<dl> 
<dt><b>.mgm</b></dt> 
<dd>indicates that <i>groff mm</i> is in use (Boolean-valued; <b>1</b>).</dd> 
<dt><b>Aph</b></dt> 
<dd>formats an appendix heading (and title, if supplied); see <b>APP</b> (Boolean-valued; <b>1</b>).</dd> 
<dt><b>Au</b></dt> 
<dd>includes supplemental author information (the third and subsequent arguments to <b>AU</b>) in memorandum “from” information; see <b>COVER</b> and <b>MT</b>, and the <b>Aumt</b> string (Boolean-valued; <b>1</b>).</dd> 
<dt><b>Cl</b></dt> 
<dd>sets the threshold for inclusion of headings in a table of contents. Headings at levels above this value are excluded; see <b>H</b> and <b>TC</b>. The <b>Cl</b> register controls whether a heading is <i>saved</i> for output in the table of contents at the time <b>H</b> or <b>HU</b> is called; if you change <b>Cl</b>'s value immediately prior to calling <b>TC</b>, you are unlikely to get the result you want (<b>2</b>).</dd> 
<dt><b>Cp</b></dt> 
<dd>suppresses page breaks before lists of captioned equations, exhibits, figures, and tables, and before an index; see <b>EC</b>, <b>EX</b>, <b>FG</b>, <b>TB</b>, and <b>INDP</b> (Boolean-valued; <b>0</b>).</dd> 
<dt><b>D</b></dt> 
<dd>produces debugging information for the <i>mm</i> package on the standard error stream. A value of 0 outputs nothing; 1 reports formatting progress. Higher values communicate internal state information of increasing verbosity (<b>0</b>).</dd> 
<dt><b>De</b></dt> 
<dd>causes a page break after a floating display is output; see <b>DF</b> (Boolean-valued; <b>0</b>).</dd> 
<dt><b>Df</b></dt> 
<dd>configures the behavior of <b>DF</b>. The following values are recognized; 4 and 5 do not override the <b>De</b> register (<b>5</b>).</dd>
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Effect</b></td> </tr> <tr> <td>0</td> <td>Flush pending displays at the end of each section when section-page numbering is active, otherwise at the end of the document.</td> </tr> <tr> <td>1</td> <td>Flush a pending display on the current page or column if there is enough space, otherwise at the end of the document.</td> </tr> <tr> <td>2</td> <td>Flush one pending display at the top of each page or column.</td> </tr> <tr> <td>3</td> <td>Flush a pending display on the current page or column if there is enough space, otherwise at the top of the next.</td> </tr> <tr> <td>4</td> <td>Flush as many pending displays as possible in a new page or column.</td> </tr> <tr> <td>5</td> <td>Fill columns or pages with flushed displays until none remain.</td> </tr> </table> </dd></dl>
<dl> 
<dt><b>Ds</b></dt> 
<dd>puts vertical space in the amount of register <b>Dsp</b> (if defined) or <b>Lsp</b> before and after each static display; see <b>DS</b> (Boolean-valued; <b>1</b>).</dd> 
<dt><b>Dsp</b></dt> 
<dd>configures the amount of vertical space placed before and after static displays; see <b>DS</b> and register <b>Ds</b> (<i>undefined</i>).</dd> 
<dt><b>Ec</b></dt> 
<dd>is an auto-incrementing equation counter; see <b>EC</b>.</dd> 
<dt><b>E</b></dt> 
<dd>determines the font style used by <b>MT</b> memoranda, <b>LT</b> letters, and the <i>ms.cov</i> cover page style to set the date and certain other document data; <b>0</b> selects roman, and <b>1</b> bold (Boolean-valued; <b>1</b>).</dd> 
<dt><b>Ej</b></dt> 
<dd>sets the threshold for page breaks (ejection) prior to the format of headings. Headings at levels above this value are set on the same page and column as any preceding text if possible; see <b>H</b> (<b>0</b>).</dd> 
<dt><b>Eq</b></dt> 
<dd>aligns an equation label to the left of a display instead of the right (Boolean-valued; <b>0</b>).</dd> 
<dt><b>Ex</b></dt> 
<dd>is an auto-incrementing exhibit counter; see <b>EX</b>.</dd> 
<dt><b>Fg</b></dt> 
<dd>is an auto-incrementing figure counter; see <b>FG</b>.</dd> 
<dt><b>Fs</b></dt> 
<dd>is multiplied by register <b>Lsp</b> to vertically separate footnotes; see <b>FS</b> (<b>1</b>).</dd> 
<dt><b>Ftnum</b></dt> 
<dd>is an auto-incrementing footnote counter; see <b>FS</b>. <i>groff mm</i> recognizes <b>:p</b> as an alias of <b>Ftnum</b> for DWB compatibility.</dd> 
<dt><b>H1</b></dt> 
 
<dt>...</dt> 
 
<dt><b>H14</b></dt> 
<dd>are auto-incrementing counters corresponding to each heading level; see <b>H</b>.</dd> 
<dt><b>H1dot</b></dt> 
<dd>appends a period to the number of a level one heading; see <b>H</b> (Boolean-valued; <b>1</b>).</dd> 
<dt><b>H1h</b></dt> 
<dd>is a copy of register <b>H1</b>, but it is incremented just before a page break. This can be useful in hook macros; see <b>H</b> and <b>HX</b>.</dd> 
<dt><b>Hb</b></dt> 
<dd>sets the threshold for breaking the line after formatting a heading. Text after headings at levels above this value is set on the same output line if possible. Paragraphs numbered via <b>nP</b> or the <b>Np</b> register cause a break regardless; see <b>H</b> (<b>2</b>).</dd> 
<dt><b>Hc</b></dt> 
<dd>sets the threshold for centering a heading. Headings at levels above this value use the prevailing alignment (that is, they are not centered); see <b>H</b> (<b>0</b>).</dd> 
<dt><b>Hi</b></dt> 
<dd>selects an indentation policy for text formatted after headings. It does not affect “run-in” headings. The following values are recognized; see <b>H</b> and <b>P</b> (<b>1</b>).</dd>
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Effect</b></td> </tr> <tr> <td>0</td> <td>no indentation</td> </tr> <tr> <td>1</td> <td>indent per the paragraph type</td> </tr> <tr> <td>2</td> <td>indent to align with heading title</td> </tr> </table> </dd></dl>
<dl> 
<dt><b>Hps</b></dt> 
<dd>sets the heading level threshold for application of preceding vertical space; see <b>H</b>. Headings at levels above the value in register <b>Hps</b> use the amount of space in register <b>Hps1</b>; otherwise that in <b>Hps2</b>. The value of <b>Hps</b> should be strictly greater than that of <b>Ej</b> (<b>1</b>).</dd> 
<dt><b>Hps1</b></dt> 
<dd>configures the amount of vertical space preceding a heading above the <b>Hps</b> threshold; see <b>H</b> (<i>troff</i> devices: <b>0.5v</b>; <i>nroff</i> devices: <b>1v</b>).</dd> 
<dt><b>Hps2</b></dt> 
<dd>configures the amount of vertical space preceding a heading within the <b>Hps</b> threshold; see <b>H</b> (<i>troff</i> devices: <b>1v</b>; <i>nroff</i> devices: <b>2v</b>).</dd> 
<dt><b>Hs</b></dt> 
<dd>sets the heading level threshold for application of succeeding vertical space. If the heading level is greater than <b>Hs</b>, the heading is followed by vertical space in the amount of register <b>Hss</b>; see <b>H</b> (<b>2</b>).</dd> 
<dt><b>Hss</b></dt> 
<dd>is multiplied by register <b>Lsp</b> to produce vertical space after headings above the threshold in register <b>Hs</b>; see <b>H</b> (<b>1</b>).</dd> 
<dt><b>Ht</b></dt> 
<dd>suppresses output of heading level counters above the deepest when a heading mark is formatted; see <b>H</b> (Boolean-valued; <b>0</b>).</dd> 
<dt><b>Hu</b></dt> 
<dd>sets the heading level used by unnumbered headings; see <b>HU</b> (<b>2</b>).</dd> 
<dt><b>Hy</b></dt> 
<dd>enables automatic hyphenation of words (Boolean-valued; <b>0</b>).</dd> 
<dt><b>Isodate</b></dt> 
<dd>configures the use of ISO 8601 date format; that is, <i>YYYY</i>-<i>MM</i>-<i>DD</i> instead of the format specified by the localization file. Call <b>ND</b> without arguments after updating its value (Boolean-valued; <b>0</b>).</dd> 
<dt><b>L</b></dt> 
<dd>defines the page length for the document, and must be set from the command line. A scaling unit should be appended. The default is that of the selected <i>groff</i> output device.</dd> 
<dt><b>Le</b></dt> 
 
<dt><b>Lf</b></dt> 
 
<dt><b>Lt</b></dt> 
 
<dt><b>Lx</b></dt> 
<dd>configure the report of lists of equation, figure, table, and exhibit captions, respectively, after a table of contents; see <b>TC</b> (all: Boolean-valued; <b>1</b>).</dd> 
<dt><b>Letwam</b></dt> 
<dd>sets the maximum number of input lines permitted in a writer's address; see <b>WA</b> and <b>WE</b> (<b>14</b>).</dd> 
<dt><b>Li</b></dt> 
<dd>configures the text indentation (in ens) applied to enumerated list types; that is, to items in <b>AL</b> and <b>RL</b> lists, and in <b>LB</b> lists whose <i>type</i> argument is greater than zero (<b>5</b>).</dd> 
<dt><b>Ls</b></dt> 
<dd>sets a threshold for placement of vertical space before list items. If the list nesting level is greater than this value, no such spacing occurs; see <b>LI</b> (<b>\n[.R]</b>).</dd> 
<dt><b>Lsp</b></dt> 
<dd>configures the base amount of vertical space used for separation in the document. <i>mm</i> applies this spacing to many contexts, sometimes with multipliers; see <b>DS</b>, <b>FS</b>, <b>H</b>, <b>LI</b>, and <b>P</b> (<i>troff</i> devices: <b>0.5v</b>; <i>nroff</i> devices: <b>1v</b>).</dd> 
<dt><b>N</b></dt> 
<dd>configures the header and footer placements used by <b>PH</b>. The default footer is empty. If “section-page” numbering is selected, the default header becomes empty and the default footer becomes “<i>x</i>-<i>y</i>”, where <i>x</i> is is the section number (the number of the current first-level heading) and <i>y</i> the page number within the section. The following values are recognized; for finer control, see <b>PH</b>, <b>PF</b>, <b>EH</b>, <b>EF</b>, <b>OH</b>, and <b>OF</b>, and registers <b>Sectf</b> and <b>Sectp</b>. Value 5 is a <i>groff mm</i> extension (<b>0</b>).</dd>
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Effect</b></td> </tr> <tr> <td>0</td> <td>Set header on all pages.</td> </tr> <tr> <td>1</td> <td>Move header to footer on page 1.</td> </tr> <tr> <td>2</td> <td>Omit header on page 1.</td> </tr> <tr> <td>3</td> <td>Use “section-page” numbering style on all pages.</td> </tr> <tr> <td>4</td> <td>Omit header on all pages.</td> </tr> <tr> <td>5</td> <td>Use “section-page” and “section-figure” numbering style on all pages.</td> </tr> </table> </dd></dl>
<dl> 
<dt><b>Np</b></dt> 
<dd>numbers paragraphs with a leading mark in the format <i>s</i>.<i>p</i>, where <i>s</i> is is first-level heading number and <i>p</i> is the paragraph number, starting at 1; see <b>H</b> and <b>P</b> (Boolean-valued; <b>0</b>).</dd> 
<dt><b>O</b></dt> 
<dd>defines the page offset of the document, and must be set from the command line. A scaling unit should be appended. The default is <b>.75i</b> on terminal devices. On typesetters, it is <b>.963i</b> or set to <b>1i</b> by the <i>papersize.tmac</i> package; see <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5).</dd> 
<dt><b>Oc</b></dt> 
<dd>suppresses the appearance of page numbers in the table of contents; see <b>TC</b> (Boolean-valued; <b>0</b>).</dd> 
<dt><b>Of</b></dt> 
<dd>selects a separator format within equation, exhibit, figure, and table captions; see <b>EC</b>, <b>EX</b>, <b>FG</b>, and <b>TB</b>. The punctuation in the separator is either a dot or the <b>EM</b> string. The following values are recognized; the spaces shown are unpaddable (<b>0</b>).</dd>
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Effect</b></td> </tr> <tr> <td>0</td> <td>&quot;. &quot;</td> </tr> <tr> <td>1</td> <td>&quot; — &quot;</td> </tr> </table> </dd></dl>
<dl> 
<dt><b>P</b></dt> 
<dd>interpolates the current page number; it is the same as register <b>%</b> except when “section-page” numbering is enabled.</dd> 
<dt><b>Pi</b></dt> 
<dd>configures the indentation (in ens) applied to the first line of an unnumbered paragraph that has such (see <b>P</b>); and the text indentation of non-enumerated list items; that is, to items in <b>BL</b>, <b>BVL</b>, <b>DL</b>, and <b>VL</b> lists (but not <b>ML</b>), and in <b>LB</b> lists whose <i>type</i> argument is zero or less (<b>5</b>).</dd> 
<dt><b>Pgps</b></dt> 
<dd>causes the type size and vertical spacing set by <b>S</b> to apply to headers and footers, overriding the <b>HP</b> string. If not set, <b>S</b> calls affect headers and footers only when followed by <b>PH</b>, <b>PF</b>, <b>OH</b>, <b>EH</b>, <b>OF</b>, or <b>EF</b> calls (Boolean-valued; <b>1</b>).</dd> 
<dt><b>Ps</b></dt> 
<dd>is multiplied by register <b>Lsp</b> to vertically separate paragraphs; see <b>P</b> (<b>1</b>).</dd> 
<dt><b>Pt</b></dt> 
<dd>determines when a first-line indentation is applied to a paragraph; see <b>P</b> (<b>0</b>).</dd>
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Effect</b></td> </tr> <tr> <td>0</td> <td>never</td> </tr> <tr> <td>1</td> <td>always</td> </tr> <tr> <td>2</td> <td>always, except immediately after H , HU , DE , or LE</td> </tr> </table> </dd></dl>
<dl> 
<dt><b>Ref</b></dt> 
<dd>is used internally to control <i><a href="/docs/linux/man/1-mmroff/">mmroff</a></i>(1)'s two-pass approach to index and reference management; see <b>IND</b>, <b>INDP</b>, <b>INITI</b>, <b>INITR</b>, and <b>PIC</b> (Boolean-valued; <b>0</b>).</dd> 
<dt><b>Rfnum</b></dt> 
<dd>is an auto-incrementing reference counter; see <b>RS</b>. <i>groff mm</i> recognizes <b>:R</b> as an alias of <b>Rfnum</b> for DWB compatibility.</dd> 
<dt><b>Rfstyle</b></dt> 
<dd>determines the format of the reference number in the <b>Rf</b> string. <i>groff mm</i> maps <b>0</b> to <b>1</b> in <i>nroff</i> mode and <b>2</b> in <i>troff</i> mode (<b>0</b>).</dd>
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>0</td> <td>automatic</td> </tr> <tr> <td>1</td> <td>bracketed</td> </tr> <tr> <td>2</td> <td>superscripted</td> </tr> <tr> <td>3</td> <td>bracketed and superscripted</td> </tr> </table> </dd> 
 
<dd>Changes to <b>Rfstyle</b>'s value may not take effect until the next heading or paragraphing macro call.</dd></dl>
<dl> 
<dt><b>Rpej</b></dt> 
<dd>configures the default page ejection policy for reference pages; see <b>RP</b> (<b>0</b>).</dd>
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Effect</b></td> </tr> <tr> <td>0</td> <td>Break the page before and after the reference list.</td> </tr> <tr> <td>1</td> <td>Suppress page break after the list.</td> </tr> <tr> <td>2</td> <td>Suppress page break before the list.</td> </tr> <tr> <td>3</td> <td>Suppress page breaks before and after the list.</td> </tr> </table> </dd></dl>
<dl> 
<dt><b>S</b></dt> 
<dd>defines the type size for the document, and must be set from the command line. A scaling unit should be appended; <b>p</b> is typical (<b>10p</b>).</dd> 
<dt><b>Sectf</b></dt> 
<dd>selects the “section-figure” numbering style. Its default is <b>0</b> unless register <b>N</b> is set to <b>5</b> at the command line (Boolean-valued).</dd> 
<dt><b>Sectp</b></dt> 
<dd>selects the “section-page” numbering style. Its default is <b>0</b> unless register <b>N</b> is set to <b>3</b> or <b>5</b> at the command line (Boolean-valued).</dd> 
<dt><b>Si</b></dt> 
<dd>configures the amount of display indentation in ens; see <b>DS</b> (<b>5</b>).</dd> 
<dt><b>Tb</b></dt> 
<dd>is an auto-incrementing table counter; see <b>TB</b>.</dd> 
<dt><b>V</b></dt> 
<dd>defines the vertical spacing for the document, and must be set from the command line. A scaling unit should be appended; <b>p</b> is typical. The default vertical spacing is 120% of the type size. This register is a <i>groff mm</i> extension.</dd> 
<dt><b>Verbin</b></dt> 
<dd>configures the amount of indentation for verbatim displays when indentation is selected; see <b>VERBON</b> (<b>5n</b>).</dd> 
<dt><b>W</b></dt> 
<dd>defines the “width” of the document (that is, the length of an output line with no indentation); it must be set from the command line. A scaling unit should be appended. The default is <b>6i</b> or assigned by the <i>papersize.tmac</i> package; see <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5).</dd>
</dl> <h3>Internals</h3>
<p>The argument (if any) to a <b>COVER</b> or <b>MT</b> call determines the file that <i>groff mm</i> loads to configure the document's layout; see section “Files” below.</p>
<p><b>LT</b>'s behavior depends on the <i>style</i> argument given to it; it calls macros with names suffixed accordingly. It is therefore possible to define additional letter types, either in the territory-specific macro file, or as local additions. <b>LT</b> sets the registers <b>Pt</b> and <b>Pi</b> to 0 and 5, respectively. (DWB used a value of 3 for <b>Pi</b>.) It then calls an initialization macro corresponding to the type. Define the following macros to support a new letter type.</p>
<dl> 
<dt><b>let@init_</b><i>type</i></dt> 
<dd>initializes any registers and other data needed by the letter type.</dd> 
<dt><b>let@head_</b><i>type</i></dt> 
<dd>formats the letterhead; it is called instead of the usual page header macro. Its definition should remove the alias <b>let@header</b> unless the letterhead is desired on subsequent pages.</dd> 
<dt><b>let@sg_</b><i>type </i><i>name title n is-final </i>[<i>SG-arg </i>...]</dt> 
<dd>is called by <b>SG</b> only for <b>LT</b> letters; <b>MT</b> memoranda implement their own signature processing. <i>name</i> and <i>title</i> are specified through <b>WA</b>/<b>WE</b>. <i>n</i> is the index of the <i>n</i>th writer, and <i>is-final</i> is true for the last writer to be listed. Further <b>SG</b> arguments are appended to the signature line.</dd> 
<dt><b>let@fc_</b><i>type closing</i></dt> 
<dd>is called by <b>FC</b>, and takes the formal closing as its argument.</dd>
</dl>
<p><b>LO</b> implements letter options. It requires that a string named <b>Let</b><i>type</i> be defined, where <i>type</i> is the letter type. <b>LO</b> then assigns its second argument (<i>value</i>) to the string <b>let*lo-</b><i>type</i>.</p> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/tmac/m.tmac</i></dt> 
<dd>is the <i>groff</i> implementation of the memorandum macros.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/mm.tmac</i></dt> 
<dd>is a wrapper enabling the package to be loaded with the option “<b>-m mm</b>”.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/refer-mm.tmac</i></dt> 
<dd>implements <i><a href="/docs/linux/man/1-refer/">refer</a></i>(1) support for <i>mm</i>.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/mm/ms.cov</i></dt> 
<dd>implements an <i>ms</i>-like cover page.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/mm/0.MT</i></dt> 
<dd>implements memorandum types 0–3 and 6.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/mm/4.MT</i></dt> 
<dd>implements memorandum type 4.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/mm/5.MT</i></dt> 
<dd>implements memorandum type 5.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/mm/locale</i></dt> 
<dd>performs any (further) desired localization if present.</dd> 
<dt><i>/usr/share/doc/groff-base/examples/letter.mm</i></dt> 
<dd>illustrates features of the <b>LT</b> letter formats.</dd> 
<dt><i>/usr/share/doc/groff-base/examples/memorandum.mm</i></dt> 
<dd>illustrates features of the <b>MT</b> memorandum formats.</dd> 
<dt><i>/usr/share/doc/groff-base/examples/story.mm</i></dt> 
<dd>illustrates use of <i>mm</i> for literary purposes.</dd>
</dl> <h2>Authors</h2>
<p><a href="mailto:jh@axis.se">Jörgen Hägg</a> of Lund, Sweden, wrote the version of the <i>mm</i> macro package distributed with <i>groff</i> based on an early version of <i>groff ms</i> by <a href="mailto:jjc@jclark.com">James Clark</a>. <a href="mailto:wl@gnu.org">Werner Lemberg</a> and <a href="mailto:g.branden.robinson@gmail.com">G. Branden Robinson</a> revised and updated it.</p> <h2>See also</h2>
<p><a href="https://tkurtbond.github.io/troff/mm-all.pdf"><i>MM - A Macro Package for Generating Documents</i></a>, the DWB 3.3 <i>mm</i> manual, introduces the package but does not document <i>groff mm</i> extensions.</p>
<p><i>Groff: The GNU Implementation of troff</i>, by Trent A. Fisher and Werner Lemberg, is the primary <i>groff</i> manual. You can browse it interactively with “info groff”.</p>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1), <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1), <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1), <i><a href="/docs/linux/man/1-refer/">refer</a></i>(1), <i><a href="/docs/linux/man/7-groff_mmse/">groff_mmse</a></i>(7) (only in Swedish locales)</p>
