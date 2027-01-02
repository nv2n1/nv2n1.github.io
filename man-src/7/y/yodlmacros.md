---
title: "yodlmacros(7)"
name: "yodlmacros"
section: "7"
letter: "y"
url: "/docs/linux/man/7-yodlmacros/"
description: "yodlmacros – Macros for the Yodl converters"
---

<p>yodlmacros – Macros for the Yodl converters</p> <h2>SYNOPSIS</h2>
<pre><code>This manual page lists the standard macros of the Yodl package.</code></pre><h2>DESCRIPTION</h2>
<p>The following list shows the macros defined by the Yodl converters define and which can be used in Yodl documents. Refer to the Yodl user guide, distributed with the Yodl package, for a full description.</p>
<p>The following list shows all macros of the package in alphabetical order.</p>
<dl> 
<dt>`abstract(text)’</dt> 
<dd>Defines an abstract for an article or report type of document. Abstracts are not implemented for books or manpages. Must appear <b>before</b> starting the document using the `article’ or `report’ macro.</dd> 
<dt>`addntosymbol(symbol)(n)(text)’</dt> 
<dd>Adds `text’ `n’ times to `symbol’. The value `n’ may also be the name of a defined counter (which is not modified).</dd> 
<dt>`affiliation(site)’</dt> 
<dd>Defines an affiliation, to appear in the document titlepage below the author field. Must appear <b>before</b> starting the document with `article’, `report’ or `book’. The affiliation is only printed when the author field is not empty. When converting to html the way the affiliation is displayed can be tuned using CSS id selector specifications. The affiliation has `id=&quot;affiliation&quot;’.</dd> 
<dt>`AfourEnlarged()’</dt> 
<dd>Enlarges the usable height of A4 paper by 2 cm.: the top margin is reduced by 2 cm. This macro should be called in the preamble. The macro is available only for LaTeX conversions. <br/> This macros is somewhat obsolete. Instead, using `PageEnlarged’ is advised</dd> 
<dt>`appendix()’</dt> 
<dd>Starts appendices</dd> 
<dt>`article(title)(author)(date)’</dt> 
<dd>Starts an article. The top-level sectioning command is `(n)sect’. In HTML conversions only one output file is written, while the way the headings are displayed can be tuned using CSS id selector specifications: the title has `id=&quot;title&quot;’, the author `id=&quot;author&quot;’, and the date `id=&quot;date&quot;’.)</dd> 
<dt>`attrib(text)’</dt> 
<dd>In html, pushes `text’ as an attribute for the next html tag supporting `attrib’. E.g, to set a blue color and 30 pixel left-hand side margin for a section use <pre>    attrib(style=&quot;color:blue;margin-left:30px;&quot;)\ 
    sect(Section name)
    </pre> This results in the html markup <br/> <pre>    &lt;h1 style=&quot;color:blue;margin-left:30px;&quot;&gt;Section name&lt;/h1&gt;
    </pre> This macro is only effective with html conversions. It is applied in a stack-wise fashion: when multiple `attrib’ calls are used, then the topmost attrib-string is added to the first macro calling the `attribinsert’ macro, with subsequent macros using subsequent elements on the attrib-stack.</dd> 
 
<dd>Commonly used attributes are `id=&quot;idname&quot;’, expecting a `#idname’ CSS label in either internal or external CSS specifications, or `style=&quot;spec&quot;’ (as shown in the example).</dd> 
 
<dd>Example: when using <pre>    attrib(width = &quot;100&quot; height = &quot;100&quot;)
    attrib(id = &quot;#fig&quot;)
    figure(imgfile)(Caption)(IMG)
    </pre> then the `#id’ attribute is applied to `&lt;figure&gt;’, and the `width’ and `height’ attributes are applied to `&lt;img&gt;’, which html markup is inserted by the `figure’ macro.</dd> 
 
<dd>The `attrib’ macro is supported by the following predefined macros (between parentheses the number of attribute strings that are inserted by these macros; if only 1 attribute string is inserted no number is shown):</dd> 
 
<dd>`bf cell cells center chapter code dashes dit em figure(3) file htmltag itdesc lchapter link lref lsect lsubsect lsubsubsect nchapter npart nsect nsubsect nsubsubsect paragraph part quote row sc sect strong subs subsect subsubsect subsubsubsect sups tableatt tbl tac tc tnac tnc tr tt ttbegin url verb verborg verbinclude’.</dd> 
<dt>`attribclear()’</dt> 
<dd>Removes any existing contents from the attrib-stack. This macro is only active when converting to html</dd> 
<dt>`attribinsert()’</dt> 
<dd>In html, if the attrib-stack is not empty, inserts the value on top of the attrib-stack and then pops the topmost value. If the attrib-stack is empty, nothing happens.</dd> 
<dt>`bf(text)’</dt> 
<dd>Sets `text’ in boldface.</dd> 
<dt>`bind(text)’</dt> 
<dd>Generate a binding character (non-breaking space) after text.</dd> 
<dt>`book(title)(author)(date)’</dt> 
<dd>Starts a book document. The top-level sectioning command is `(n)chapter’, `(n)part’ being optional. In HTML output files are created for each chapter, while the way the headings are displayed can be tuned using CSS id selector specifications: the title has `id=&quot;title&quot;’, the author `id=&quot;author&quot;’, and the date `id=&quot;date&quot;’.)</dd> 
<dt>`cell(contents)’</dt> 
<dd>Sets a table cell, i.e., one element in a row. With the man/ms converters multiple blanks between `cell()’ macro calls are merged into a single blank character.</dd> 
 
<dd>Instead of using `cell’ in `table’, consider using `tc’ in `tbl’.</dd> 
<dt>`cells(nColumns)(contents)’</dt> 
<dd>Set a table cell over `nColumns’ columns. With LaTeX and xml the information in the combined cells is centered.</dd> 
 
<dd>With man/ms conversions the `cells()’ macro simply calls the `cell()’ macro, but here the `setmanalign()’ macro can be used to determine the alignment of multiple cells.</dd> 
 
<dd>With html the macro `attrib’ can be used, but when it contains a `style’ specification the macro’s default `style=&quot;text-align: center&quot;’ is ignored (but it can optionally be specified using the `attrib’ macro).</dd> 
 
<dd>Instead of using `cells’ in `table’, consider using `tnc’ in `tbl’.</dd> 
<dt>`cellsline(from)(count)’</dt> 
<dd>Sets a horizontal line starting at column number `from’ over `count’ columns in a row. If `from’ is less then the number of columns already added to a row then it is ignored. This macro must be embedded in a `row’ macro defining a table row. To put a line across the table’s full width use `rowline’. To set horizontal lines across columns 1 until 2 and columns 4 until 5 table of a table use: <pre>    row(cellsline(1)(2)cellsline(4)(2))
        </pre> Combining `cellsline’ and `cell’ or `cells’ calls in one row produces undefined results.</dd> 
 
<dd>Instead of using `cellsline’ in `table’, consider using `tline’ in `tbl’.</dd> 
<dt>`center(text)’</dt> 
<dd>Centers `text’. Use `nl()’ in the text to break lines. In html the `attrib’ macro is not supported, but a division (`div’) with style definition `text-align: center’ is used. To center a table in html use the `tableatt’ macro. If a `table’ or `tableatt’ macro is used inside a `center’ macro then the contents of columns are column-wise centered.</dd> 
 
<dd>Inside a `center(...)’ context the counter `XXcenter’ is unequal 0.</dd> 
<dt>`chapter(title)’</dt> 
<dd>Starts a new chapter in books or reports.</dd> 
<dt>`cindex()’</dt> 
<dd>Generate an index entry for LaTex() or texinfo c-indices. Its argument is the index entry. See also the `[fptv]index’ macro.</dd> 
<dt>`cite(text)’</dt> 
<dd>Sets `text’ as a citation or quotation</dd> 
<dt>`clearpage()’</dt> 
<dd>Starts a new page, when the output format permits. Under HTML a horizontal line is drawn.</dd> 
<dt>`code(text)’</dt> 
<dd>Sets `text’ in code font, and prevents it from being expanded. For unbalanced parameter lists, use `CHAR(40)’ to get `(’ and `CHAR(41)’ to get `)’.</dd> 
<dt>`columnline(from)(through)’</dt> 
<dd>Sets a horizontal line over some columns in a row. Note that `columnline’ defines a row by itself, consisting of just a horizontal line spanning some of its columns, rather than the table’s full width, like `rowline’. The two arguments represent column numbers. It is the responsibility of the author to make sure that the `from’ and `through’ values are sensible. I.e., <pre>    1 &lt;= from &lt;= through &lt;= ncolumns
        </pre> To set a horizontal line in just one column select `through’ equal to `from’.</dd> 
 
<dd><b>Note</b>: this macro cannot be used if multiple lines must be set in one row. In those cases the macros `tline, tskip’, and `tendline’ should be used.</dd> 
 
<dd>Instead of using `columnline’ in `table’, consider using `tline’ in `tbl’.</dd> 
<dt>`dashes()’</dt> 
<dd>Inserts two dashes in teletype font, and prevents them from being expanded.</dd> 
 
<dd>In html the `attrib’ macro is recognized by the `&lt;code&gt;’ tag that is used to embed the two dashes.</dd> 
<dt>`def(macroname)(nrofargs)(redefinition)’</dt> 
<dd>Defines `macroname’ as a macro, having `nrofargs’ arguments, and expanding to `redefinition’. This macro is a shorthand for `DEFINEMACRO’. An error occurs when the macro is already defined. Use `redef()’ to unconditionally define or redefine a macro.</dd> 
<dt>`description(list)’</dt> 
<dd>Sets `list’ as a description list. Use `dit(item)’ to indicate items in the list.</dd> 
<dt>`dit(itemname)’</dt> 
<dd>Starts an item named `itemname’ in a description list. The list should be used in `description’ macros. With `html’ conversions the contents of a description item is separated from the item itself. The `dit’ macro only defines the item, and not the description itself. This macro sets the item in bold-face (`strong’ font). The macro `itdesc’, available since Yodl 3.05, can be used to defines an item <i>and</i> its description, using its suggested format (i.e., indenting the description relative to the item).</dd> 
<dt>`eit()’</dt> 
<dd>Indicates an item in an enumerated list. The `eit’ macro should be used as an argument in `enumeration’ macros.</dd> 
<dt>`ellipsis()’</dt> 
<dd>Sets ellipsis (...).</dd> 
<dt>`em(text)’</dt> 
<dd>Sets `text’ as emphasized, usually italics.</dd> 
<dt>`email(address)’</dt> 
<dd>In HTML, this macro sets the `address’ in a `&lt;a href=&quot;mailto=..&quot;&gt;’ locator. In other output formats, the `address’ is sent to the output. The `email’ macro is a special case of `url’.</dd> 
<dt>`enumeration(list)’</dt> 
<dd>`enumeration()’ starts an enumerated list. Use `eit()’ in the list to indicate items in the list.</dd> 
<dt>`euro()’</dt> 
<dd>Sets the euro currency symbol in latex, html, (and possibly sgml and xml). In all other conversions EUR which is the official textual abbreviation (cf. http://ec.europa.eu/euro/entry.html) is written. Note that LaTeX may require latexpackage()(eurosym).</dd> 
<dt>`evalsymbol(symbol)(expression)’</dt> 
<dd>Symbol <i>symbol</i> receives the value resulting from evaluating <i>expression</i>. E.g., if `sym’ is a defined symbol, then <pre>    evalsymbol(sym)(SUBSTR(hello world)(3)(2))
        </pre> assigns the value `lo’ to `sym’.</dd> 
<dt>`fig(label)’</dt> 
<dd>This macro is a shorthand for `figure ref(label)’ and just makes the typing shorter, as in `see fig(schematic) for ..’ See `getfigurestring()’ and `setfigurestring()’ for the `figure’ text.</dd> 
<dt>`figure(file)(caption)(label)’</dt> 
<dd>Sets the picture in `file’ as a figure in the current document, using the descriptive text `caption’. The `label’ is defined as a placeholder for the figure number and can be used in a corresponding `ref’ statement. Note that the `file’ must be the filename without extension: By default, Yodl will supply `.gif’ when in HTML mode, or `.ps’ when in LaTeX mode. Figures in other modes may not (yet) haven been implemented.</dd> 
 
<dd>When converting to html, this macro uses three attribute-strings (if available). The string pushed first using an attrib-call defines the attributes for its `&lt;figcaption&gt;’ html-markup; the string pushed next defines the attributes for its `&lt;img&gt;’ html-markup; the string pushed last defines the attributes for its `&lt;figure&gt;’ html-markup. The `figure’ macro’s html output is organized like this: <pre>    &lt;figure -attrib-string pushed last (if any)&gt;
        &lt;img ... -attrib-string pushed last but one&gt;
        &lt;figcaption -attrib-string pushed 2nd to last&gt;
            ...
        &lt;/figcaption&gt;
    &lt;/figure&gt;
    </pre> Starting with Yodl 3.07.00 no `alt=&quot;Figure # is shown here...&quot;’ attribute is defined anymore for the `img’ markup: an `alt’-attribute can easily be defined at the last attrib-call, using `getfigurestring()’ to obtain `Figure’ or its language-specific translation, and `COUNTERVALUE(XXfigurecounter)’ to obtain the order-number of the figure shown in the next `figure’-macro call.</dd> 
<dt>`file(text)’</dt> 
<dd>Sets `text’ as filename, usually boldface. In html `attrib’ macro applies to the `&lt;strong&gt;’ tag.</dd> 
<dt>`findex()’</dt> 
<dd>Generate an index entry for LaTex() or texinfo f-indices. Its argument is the index entry. See also the `[cptv]index’ macro.</dd> 
<dt>`footnote(text)’</dt> 
<dd>Sets `text’ as a footnote, or between parentheses when the output format does not allow footnotes.</dd> 
<dt>`gagmacrowarning(name name ...)’</dt> 
<dd>Prevents the `yodl’ program from printing <i>cannot expand possible user</i> <i>macro</i>. E.g., if you have in your document `the file(s) are ..’ then you might want to put before that: `gagmacrowarning(file)’. Calls `NOUSERMACRO’.</dd> 
<dt>`getaffilstring()’</dt> 
<dd>Expands to the string that defines the name of <i>Affiliation Information</i>, by default <i>AFFILIATION INFORMATION</i>. Can be redefined for national language support by `setaffilstring()’. Currently, it is relevant only for txt.</dd> 
<dt>`getauthorstring()’</dt> 
<dd>Expands to the string that defines the name of <i>Author Information</i>, by default <i>AUTHOR INFORMATION</i>. Can be redefined for national language support by `setauthorstring()’. Currently, it is relevant only for txt.</dd> 
<dt>`getchapterstring()’</dt> 
<dd>Expands to the string that defines a `chapter’ entry, by default <i>Chapter</i>. Can be redefined for national language support by `setchapterstring()’.</dd> 
<dt>`getdatestring()’</dt> 
<dd>Expands to the string that defines the name of <i>Date Information</i>, by default <i>DATE INFORMATION</i>. Can be redefined for national language support by `setdatestring()’. Currently, it is relevant only for txt.</dd> 
<dt>`getfigurestring()’</dt> 
<dd>Returns the string that defines a `figure’ text, in captions or in the `fig()’ macro. The string can be redefined using the `setfiguretext()’ macro.</dd> 
<dt>`getpartstring()’</dt> 
<dd>Expands to the string that defines a `part’ entry, by default <i>Part</i>. Can be redefined for national language support by `setpartstring()’.</dd> 
<dt>`gettitlestring()’</dt> 
<dd>Expands to the string that defines the name of <i>Title Information</i>, by default <i>TITLE INFORMATION</i>. Can be redefined for national language support by `settitlestring()’. Currently, it is relevant only for txt.</dd> 
<dt>`gettocstring()’</dt> 
<dd>Expands to the string that defines the name of the table of contents, by default <i>Table of Contents</i>. Can be redefined for national language support by `settocstring()’.</dd> 
<dt>`htmlcommand(cmd)’</dt> 
<dd>Writes `cmd’ to the output when converting to html. The `cmd’ is not further expanded by Yodl.</dd> 
<dt>`htmlheadfile(file)’</dt> 
<dd>Adds the contents of `file’ to the `head’ section of an HTML document. The contents of file are not interpreted and should contain plain html text. This option can be useful when large bodies of text, like the contents of `&lt;script&gt;’ sections, must be included into the head section of html documents. This macro is only active in the preamble, should only specified once, and is only interpreted for html conversions.</dd> 
<dt>`htmlheadopt(option)’</dt> 
<dd>Adds the literal text `option’ to the current information in the `head’ section of an HTML document. `Option’ may (or: should) contain plain html text. A commonly occurring head option is `link’, defining, e.g., a style sheet. Since that option is frequently used, it has received a dedicated macro: `htmlstylesheet’. When large bodies of html-text must be added to html documents the macro `htmlheadfile’ should be used. This macro is only active in the preamble and is only interpreted for html conversions.</dd> 
<dt>`htmlnewfile()’</dt> 
<dd>In HTML output, starts a new file. All other formats are not affected. Note that you must take your own provisions to access the new file; say via links. Also, it’s safe to start a new file just befoore opening a new section, since sections are accessible from the clickable table of contents. The HTML converter normally only starts new files prior to a `chapter’ definition.</dd> 
<dt>`htmlstyle(tag)(definition)’</dt> 
<dd>Adds a `&lt;style type=&quot;text/css&quot;&gt; ... &lt;/style&gt;’ element to the head section of an HTML document. <br/> Use `htmlstyle’ to specify one or more CSS definitions which are eventually inserted at the ellipsis (`...’) in the generic `style’ definition shown above. E.g., (using `#rrggbb’ to specify a color, where `rr’ are two hexadecimal digits specifying the color’s red component, `gg’ two hexadecimal digits specifying the color’s green component, and `bb’ two hexadecimal digits specifying the color’s blue component) specifying <pre>    htmlstyle(body)(color: #rrggbb; background-color: #rrggbb)
    htmlstyle(h1)(color: blue; text-align: center)
    htmlstyle(h2)(color: green)
    </pre> results in the element <pre>    &lt;style type=&quot;text/css&quot;&gt;
        body {color: #rrggbb; background-color: #rrggbb;}
        h1 {color: blue; text-align: center;} 
        h2 {color: green;}
    &lt;/style&gt;
    </pre> The macros `htmlheadopt’ and `htmlstylesheet’ could also be used to put information into the head-section of an HTML document, but `htmlheadopt’ is of a much more general nature, while `htmlstylesheet’ refers to CSS elements stored in an external file. The macro `attrib’ can be used to define <i>inline styles</i>.</dd> 
 
<dd>The `htmlstyle’ macro is only active in the preamble and is only interpreted for html conversions. <br/> Refer to available CSS specifications (cf., http://www.w3schools.com/cssref/ for an overview of how CSS specifications are used, and which CSS specifications are available).</dd> 
 
<dd>By default the internal style specification <br/> `figure {text-align: center;} img {vertical-align: center;}’ <br/> is used. If this is not appropriate, specify `nohtmlimgstyle()’ in the preamble.</dd> 
<dt>`htmlstylesheet(url)’</dt> 
<dd>Adds a `&lt;link rel=&quot;stylesheet&quot; type=&quot;text/css&quot; ...&gt;’ element to the head section of an HTML document, using `url’ in its `href’ field. The argument `url’ is not expanded, and should be plain HTML text, without surrounding quotes. The macro `htmlheadopt’ can also be used to put information in the head-section of an HTML document, but `htmlheadopt’ is of a much more general nature. This macro is only active in the preamble and is only interpreted for html conversions.</dd> 
<dt>`htmltag(tagname)(start)’</dt> 
<dd>Sets `tagname’ as a HTML tag, enclosed by `&lt;’ and `&gt;’. When `start’ is zero, the `tagname’ is prefixed with `/’. As not all html tags are available through predefined Yodl-macros (there are too many of them, some are used very infrequently, and you can easily define macros for the tags for which Yodl doesn’t offer predefined ones), the `htmltag’ macro can be used to handle your own set of macros. In html the `attrib’ macro is supported. E.g., <pre>attrib(title=&quot;World Health Organization&quot;)    htmltag(abbr)()WHO+htmltag(abbr)(0)
    </pre>  </dd> 
<dt>`ifnewparagraph(truelist)(falselist)’</dt> 
<dd>The macro `ifnewparagraph’ should be called from the `PARAGRAPH’ macro, if defined. It will insert `truelist’ if a new paragraph is inserted, otherwise `falselist’ is inserted (e.g., following two consecutive calls of PARAGRAPH). This macro can be used to prevent outputting multiple blank lines.</dd> 
<dt>`includefile(file)’</dt> 
<dd>Includes `file’. The default extension `.yo’ is supplied if necessary.</dd> 
 
<dd>Since Yodl version 3.00.0 Yodl’s default file inclusion behavior has changed. The current working directory no longer remains fixed at the directory in which Yodl is called, but is volatile, changing to the directory in which a yodl-file is located. This has the advantage that Yodl’s file inclusion behavior now matches the way <b>C</b>’s `#include’ directive operates. The originally implemented file inclusion behavior is used when Yodl’s `-L’ (`--legacy-include’) option is used.</dd> 
<dt>`includeverbatim(file)’</dt> 
<dd>Include `file’ into the output. No processing is done, `file’ should be in preformatted form, e.g.: <pre>whenhtml(includeverbatim(foo.html))</pre>  </dd> 
<dt>`it()’</dt> 
<dd>Indicates an item in an itemized list. Items in `it’ macros are arguments of `itemization’ macros.</dd> 
<dt>`itdesc(itemname)(contents)’</dt> 
<dd>Starts an item and its description in a description list. Its name is `itemname’, the contents of the item is defined by `contents’. The `itemname’ is defined by using the `dit’ macro.</dd> 
 
<dd>With `html’ conversions the contents are surrounded by `&lt;dd&gt;’ and `&lt;/dd&gt;’ tags, resulting in contents which are indented relative to the itemname. When the `attrib’ macro is used it is applied to the itemname (`dt’-tags).</dd> 
 
<dd>With other conversions the `contents’ are quoted (as if using `quote(contents)’).</dd> 
<dt>`itemization(list)’</dt> 
<dd>Sets `list’ as an itemizationd list. Use `it()’ to indicate items in the list.</dd> 
<dt>`kindex()’</dt> 
<dd>Generate an index entry for LaTex() or texinfo k-indices. Its argument is the index entry. See also the `[cfptv]vindex’ macro.</dd> 
<dt>`label(labelname)’</dt> 
<dd>Defines `labelname’ as an anchor for a `link’ command, or to stand for the last numbering of a section or figure in a `ref’ command.</dd> 
<dt>`langle()’</dt> 
<dd>Character &lt;</dd> 
<dt>`languagedutch()’</dt> 
<dd>Defines the Dutch-language specific headers. Active this macro via setlanguage(dutch).</dd> 
<dt>`languageenglish()’</dt> 
<dd>Defines the English-language specific headers. Active this macro via setlanguage(english).</dd> 
<dt>`languageportugese()’</dt> 
<dd>Defines the Portugese-language specific headers. Active this macro via setlanguage(portugese).</dd> 
<dt>`LaTeX()’</dt> 
<dd>The LaTeX symbol.</dd> 
<dt>`latexaddlayout(arg)’</dt> 
<dd>This macro is provided to add Yodl-interpreted text to your own LaTeX layout commands. The command is terminated with an end-of-line. See also the macro `latexlayoutcmds()’</dd> 
<dt>`latexcommand(cmd)’</dt> 
<dd>Writes `cmd’ plus a white space to the output when converting to LaTeX. The `cmd’ is not further expanded by Yodl.</dd> 
<dt>`latexdocumentclass(class)’</dt> 
<dd>Forces the LaTeX `\documentclass{...}’ setting to `class’. Normally the class is defined by the macros `article’, `report’ or `book’. This macro is an escape route in case you need to specify your own document class for LaTeX. This option is a <i>modifier</i> and must appear <i>before</i> the `article’, `report’ or `book’ macros.</dd> 
<dt>`latexlayoutcmds(NOTRANSs)’</dt> 
<dd>This macro is provided in case you want to put your own LaTeX layout commands into LaTeX output. The `NOTRANSs’ are pasted right after the `\documentclass’ stanza. The default is, of course, no local LaTeX commands. Note that this macro <b>does not</b> overrule my favorite LaTeX layout. Use `nosloppyhfuzz()’ and `standardlayout()’ to disable my favorite LaTeX layout.</dd> 
<dt>`latexoptions(options)’</dt> 
<dd>Set latex options: `documentclass[options]’. This command <b>must</b> appear before the document type is stated by `article’, `report’, etc..</dd> 
<dt>`latexpackage(options)(name)’</dt> 
<dd>Include latex package(s), a useful package is, e.g., `epsf’. This command <b>must</b> appear before the document type is stated by `article’, `report’, etc..</dd> 
<dt>`lchapter(label)(title)’</dt> 
<dd>Starts a new chapter in books or reports, setting a label at the beginning of the chapter.</dd> 
<dt>`letter(language)(date)(subject)(opening)(salutation)(author)’</dt> 
<dd>Starts a letter written in the indicated language. The date of the letter is set to `date’, the subject of the letter will be `subject’. The letter starts with `opening’. It is based on the `letter.cls’ document class definition. The macro is available for LaTeX only. Preamble command suggestions:</dd> 
<dt>o</dt> 
<dd>`latexoptions(11pt)’</dd> 
<dt>o</dt> 
<dd>`PageEnlarged(2cm)(4cm)(2cm)(4cm)’</dd> 
<dt>o</dt> 
<dd>`letterreplyto(name)(address)(postalcode/city)’</dd> 
<dt>o</dt> 
<dd>`letterfootitem(phone)(number)’, maybe e-mail too.</dd> 
<dt>o</dt> 
<dd>`letteradmin(yourdate)(yourref)’</dd> 
<dt>o</dt> 
<dd>`letterto(addressitem)’. Use a separate `letterto()’ macro call for each new line of the address.  </dd> 
<dt>`letteraddenda(type)(value)’</dt> 
<dd>Adds an addendum at the end of a letter. `type’ should be `bijlagen’, `cc’ or `ps’.</dd> 
<dt>`letteradmin(yourdate)(yourref)’</dt> 
<dd>Puts `yourletterfrom’ and `yourreference’ elements in the letter. If left empty, two dashes are inserted.</dd> 
<dt>`letterfootitem(name)(value)’</dt> 
<dd>Puts a footer at the bottom of letter-pages. Up to three will usually fit. LaTeX only.</dd> 
<dt>`letterreplyto(name)(address)(zip city)’</dt> 
<dd>Defines the `reply to’ address in LaTeX or txt-letters.</dd> 
<dt>`letterto(element)’</dt> 
<dd>Adds `element’ as an additional line to the address in LaTeX letters.</dd> 
<dt>`link(description)(labelname)’</dt> 
<dd>In HTML output a clickable link with the text `description’ is created that points to the place where `labelname’ is defined using the `label’ macro, and `attrib’ macro applies to the `&lt;a&gt;’ tag. Using `link’ is similar to `url’, except that a hyperlink is set pointing to a location in the same document. For output formats other than HTML, only the `description’ appears.</dd> 
<dt>`lref(description)(labelname)’</dt> 
<dd>This macro is a combination of the `ref’ and `link’ macros. In HTML output a clickable link with the text `description’ and the label value is created that points to the place where `labelname’ is defined using the `label’ macro, and `attrib’ macro applies to the `&lt;a&gt;’ tag. For output formats other than HTML, only the `description’ and the label value appears.</dd> 
<dt>`lsect(label)(title)’</dt> 
<dd>Starts a new section, setting a label at the beginning of the section. In html `attrib’ macro applies to the `&lt;h2&gt;’ tag.</dd> 
<dt>`lsubsect(label)(title)’</dt> 
<dd>Starts a new subsection. Other sectioning commands are `subsubsect’ and `subsubsubsect’. A label is added just before the subsection. In html `attrib’ macro applies to the `&lt;h3&gt;’ tag.</dd> 
<dt>`lsubsubsect(label)(title)’</dt> 
<dd>Starts a sub-subsection, a label is added just before the section In html `attrib’ macro applies to the `&lt;h4&gt;’ tag.</dd> 
<dt>`lsubsubsubsect(label)(title)’</dt> 
<dd>Starts a sub-sub-sub section. This level of sectioning is not numbered, in contrast to `higher’ sectionings. A label is added just before the subsubsubection.</dd> 
<dt>`lurl(locator)’</dt> 
<dd>An url described by its Locator. For small urls with readable addresses.</dd> 
<dt>`mailto(address)’</dt> 
<dd>Defines the default `mailto’ address for HTML output. Must appear <b>before</b> the document type is stated by `article’, `report’, etc..</dd> 
<dt>`makeindex()’</dt> 
<dd>Make index for latex.</dd> 
<dt>`mancommand(cmd)’</dt> 
<dd>Writes `cmd’ to the output when converting to man. The `cmd’ is not further expanded by Yodl.</dd> 
<dt>`manpage(title)(section)(date)(source)(manual)’</dt> 
<dd>Starts a manual page document. The `section’ argument must be a number, stating to which section the manpage belongs to. Most often used are commands (1), file formats (5) and macro packages (7). The sectioning commands in a manpage are <b>not</b> `(n)sect’ etc., but `manpage...()’. The first section <b>must</b> be the `manpagename’, the last section <b>must</b> be the `manpageauthor’. The standard manpage for section 1 contains the following sections (in the given order): `manpagename’, `manpagesynopsis’, `manpagedescription’, `manpageoptions’, `manpagefiles’, `manpageseealso’, `manpagediagnostics’, `manpagebugs’, `manpageauthor’. Optional extra sections can be added with `manpagesection’. Standard manpageframes for several manpagesections are provided in `/usr/local/share/yodl/manframes’. YODL manual pages can be converted to `groff, html’, or plain ascii text formats.</dd> 
<dt>`manpageauthor()’</dt> 
<dd>Starts the AUTHOR entry in a `manpage’ document. Must be the last section of a `manpage’.</dd> 
<dt>`manpagebugs()’</dt> 
<dd>Starts the BUGS entry in a `manpage’ document.</dd> 
<dt>`manpagedescription()’</dt> 
<dd>Starts the DESCRIPTION entry in a `manpage’ document.</dd> 
<dt>`manpagediagnostics()’</dt> 
<dd>Starts the DIAGNOSTICS entry in a `manpage’ document.</dd> 
<dt>`manpagefiles()’</dt> 
<dd>Starts the FILES entry in a `manpage’ document.</dd> 
<dt>`manpagename(name)(short description)’</dt> 
<dd>Starts the NAME entry in a `manpage’ document. The short description is used by, e.g., the `whatis’ database.</dd> 
<dt>`manpageoptions()’</dt> 
<dd>Starts the OPTIONS entry in a `manpage’ document.</dd> 
<dt>`manpagesection(SECTIONNAME)’</dt> 
<dd>Inserts a non-required section named `SECTIONNAME’ in a `manpage’ document. This macro can be used to augment `standard’ manual pages with extra sections, e.g., EXAMPLES. <b>Note that</b> the name of the extra section should appear in upper case, which is consistent with the normal typesetting of manual pages.</dd> 
<dt>`manpageseealso()’</dt> 
<dd>Starts the SEE ALSO entry in a `manpage’ document.</dd> 
<dt>`manpagesynopsis()’</dt> 
<dd>Starts the SYNOPSIS entry in a `manpage’ document.</dd> 
<dt>`manttquoted(onOff)’</dt> 
<dd>With man-conversions arguments of tt macros are displayed as normal text. To enhance their visibility arguments of tt macros may be quoted, in which case they are surrounded by backtics and normal quotes. By default arguments of tt macros are not quoted. Quotation is used after calling `manttquoted(1)’, and is suppressed after calling `manttquoted(0)’. The macro is only active when converting to man.</dd> 
<dt>`mbox()’</dt> 
<dd>Unbreakable box in LaTeX. Other formats may have different opitions on our unbreakable boxex.</dd> 
<dt>`metaC(text)’</dt> 
<dd>Put a line comment in the output.</dd> 
<dt>`metaCOMMENT(text)’</dt> 
<dd>Write format-specific comment to the output.</dd> 
<dt>`mscommand(cmd)’</dt> 
<dd>Writes `cmd’ to the output when converting to ms. The `cmd’ is not further expanded by Yodl.</dd> 
<dt>`nbsp(count)’</dt> 
<dd>Inserts `count’ `non-breaking space’ characters into the generated output; i.e., the space character is not optimized away. If the argument list is empty one non-breaking space is inserted.</dd> 
<dt>`nchapter(title)’</dt> 
<dd>Starts a chapter (in a `book’ or `report’) without generating a number before the title and without placing an entry for the chapter in the table of contents. In html `attrib’ macro applies to the `&lt;h1&gt;’ tag.</dd> 
<dt>`nemail(name)(address)’</dt> 
<dd>Named email. A more consistent naming for url, lurl, email and nemail would be nice.</dd> 
<dt>`nl()’</dt> 
<dd>Forces a newline; i.e., breaks the current line in two.</dd> 
<dt>`nodeprefix(text)’</dt> 
<dd>Prepend text to node names, e.g. <pre>nodeprefix(LilyPond) sect(Overview)</pre> Currently used in texinfo descriptions only.</dd> 
<dt>`nodeprefix(text)’</dt> 
<dd>Prepend text to node names, e.g. <pre>nodeprefix(LilyPond) sect(Overview)</pre> Currently used in texinfo descriptions only.</dd> 
<dt>`nodetext(text)’</dt> 
<dd>Use text as description for the next node, e.g. <pre>nodetext(The GNU Music Typesetter)chapter(LilyPond)</pre> Currently used in texinfo descriptions only.</dd> 
<dt>`nohtmlfive()’</dt> 
<dd>Starting yodl 3.05 html-conversions by default use html5. This can be suppressed (in favor of using html4) by calling this macro. This macro merely suppresses writing the initial `&lt;!DOCTYPE html&gt;’ to generated html files; it is only active in the preamble and is only interpreted for html conversions.</dd> 
<dt>`nohtmlimgstyle()’</dt> 
<dd>By default html-pages specify <br/> `(&lt;style type=&quot;text/css&quot; img {vertical-align: bottom;}&gt;&lt;/style&gt;)’ <br/> This macro suppresses this `img’ CSS style specification. This macro is only active in the preamble and is only interpreted for html conversions.</dd> 
<dt>`nop(text)’</dt> 
<dd>Expand to text, to avoid spaces before macros e.g.: a. Although a+sups(2) should have the same effect.</dd> 
<dt>`nosloppyhfuzz()’</dt> 
<dd>By default, LaTeX output contains commands that cause it to shut up about hboxes that are less than 4pt overfull. When `nosloppyhfuzz()’ appears before stating the document type, LaTeX complaints are `vanilla’.</dd> 
<dt>`notableofcontents()’</dt> 
<dd>Prevents the generation of a table of contents. This is default in, e.g., `manpage’ and `plainhtml’ documents. When present, this option <b>must</b> appear before stating the document type with `article’, `report’ etc..</dd> 
<dt>`notitleclearpage()’</dt> 
<dd>Prevents the generation of a `clearpage()’ instruction after the typesetting of title information. This instruction is default in all non `article’ documents. When present, must appear <b>before</b> stating the document type with `article’, `book’ or `report’.</dd> 
<dt>`notocclearpage()’</dt> 
<dd>With the LaTeX converter, no `clearpage()’ instruction is inserted immediately beyond the document’s table of contents. The `clearpage()’ instruction is default in all but the `article’ document type. When present, must appear <b>before</b> stating the document type with `article’, `book’ or `report’. With other converters than the LaTeX converter, it is ignored.</dd> 
<dt>`notransinclude(filename)’</dt> 
<dd>Reads filename and inserts it literally in the text not subject to macro expansion or character translation. No information is written either before or after the file’s contents, not even a newline.</dd> 
<dt>`noxlatin()’</dt> 
<dd>When used in the preamble, the LaTeX converter disables the inclusion of the file `xlatin1.tex’. Normally this file gets included in the LateX output files to ensure the conversion of high ASCII characters (like e) to LaTeX-understandable codes. (The file `xlatin1.tex’ comes with the YODL distribution.)</dd> 
<dt>`nparagraph(title)’</dt> 
<dd>Starts a non-numbered paragraph (duh, corresponds to subparagraph in latex).</dd> 
<dt>`npart(title)’</dt> 
<dd>Starts a part in a `book’ document, but without numbering it and without entering the title of the part in the table of contents. In html `attrib’ macro applies to the `&lt;h1&gt;’ tag.</dd> 
<dt>`nsect(title)’</dt> 
<dd>Starts a section, but does not generate a number before the `title’ nor an entry in the table of contents. Further sectioning commands are `nsubsect’, `nsubsubsect’ and `nsubsubsubsect’. In html `attrib’ macro applies to the `&lt;h2&gt;’ tag.</dd> 
<dt>`nsubsect(title)’</dt> 
<dd>Starts a non-numbered subsection. In html the `attrib’ macro applies to the `&lt;h3&gt;’ tag.</dd> 
<dt>`nsubsubsect(title)’</dt> 
<dd>Starts a non-numbered sub-sub section. In html `attrib’ macro applies to the `&lt;p&gt;’ tag.</dd> 
<dt>`nsubsubsect(title)’</dt> 
<dd>Starts a non-numbered sub-subsection.</dd> 
<dt>`PageEnlarged(up)(height)(left)(width)’</dt> 
<dd>Enlarges the usable width and height of printed pages: the first line printed on paper is moved up by `up’ units, the usable paper height is enlarged by `height’ units, the left margin is moved to the left by `left’ units, and the usable paper width is enlarged by `width’ units. E.g., A4 pages are by default using relatively small text blocks. Instead the pages can be used more efficiently by specifying `PageEnlarged(2cm)(4cm)(2cm)(4cm)’. <br/> This macro should be called in the preamble. The macro is available only for LaTeX conversions.</dd> 
<dt>`paragraph(title)’</dt> 
<dd>Starts a paragraph. This level of sectioning is not numbered, in contrast to `higher’ sectionings (duh, corresponds to subparagraph in latex). In html `attrib’ macro applies to the `&lt;p&gt;’ tag.</dd> 
<dt>`part(title)’</dt> 
<dd>Starts a new part in a `book’ document. In html `attrib’ macro applies to the `&lt;h1&gt;’ tag.</dd> 
<dt>`pindex()’</dt> 
<dd>Generate an index entry for LaTex() or texinfo p-indices. Its argument is the index entry. See also the `[cftv]index’ macro.</dd> 
<dt>`plainhtml(title)’</dt> 
<dd>Starts a document for only a plain HTML conversion. Not available in other output formats. Similar to `article’, except that an author- and date field are not needed.</dd> 
<dt>`printindex()’</dt> 
<dd>Make index for texinfo (?).</dd> 
<dt>`quote(text)’</dt> 
<dd>Sets the text as a quotation. Usually, the text is indented, depending on the output format. In html the `attrib’ macro is recognized by the `&lt;blockquote&gt;’ tag.</dd> 
<dt>`rangle()’</dt> 
<dd>Inserts the right angle character (&gt;).</dd> 
<dt>`redef(macro)(nrofargs)(redefinition)’</dt> 
<dd>Defines macro `macro’ to expand to `redefinition’. Similar to `def’, but any pre-existing definition is overruled. Use `ARG’<i>x</i> in the redefinition part to indicate where the arguments should be pasted. E.g., `ARG1’ places the first argument, `ARG2’ the second argument, etc...</dd> 
<dt>`redefinemacro(macro)(nrofargs)(redefinition)’</dt> 
<dd>Defines macro `macro’ to expand to `redefinition’. Similar to `def’, but any pre-existing definition is overruled. Use `ARG’<i>x</i> in the redefinition part to indicate where the arguments should be pasted. E.g., `ARG1’ places the first argument, `ARG2’ the second argument, etc... This commands is actually calling redef().</dd> 
<dt>`ref(labelname)’</dt> 
<dd>Sets the reference for `labelname’. Use `label’ to define a label.</dd> 
<dt>`report(title)(author)(date)’</dt> 
<dd>Starts a report type document. The top-level sectioning command in a report is `chapter’. In html the way the headings are displayed can be tuned using CSS id selector specifications: the title has `id=&quot;title&quot;’, the author `id=&quot;author&quot;’, and the date `id=&quot;date&quot;’.</dd> 
<dt>`roffcmd(dotcmd)(sameline)(secondline)(thirdline)’</dt> 
<dd>Sets a t/nroff command that starts with a dot, on its own line. The arguments are: `dotcmd’ - the command itself, e.g., `.IP’; `sameline’ - when not empty, `sameline’ is set on the same line, following the `dotcmd’; `secondline’ - when not empty, is set on the next line; `thirdline’ - when not empty, is set on the third line. Note: `dotcmd’ and `thirdline’ are not further expanded by YODL, the other arguments are.</dd> 
<dt>`row(contents)’</dt> 
<dd>The argument `contents’ may contain a man-page alignment specification (only one specification can be entered per row), using `setmanalign()’. If omitted, the standard alignment is used. Furthermore it contains the contents of the elements of the row, using `cell()’ or `cells()’ macros. If `cells()’ is used, `setmanalign()’ should have been used too. In this macro call only the `cell()’, `cells()’ and `setmanalign()’ macros should be called. Any other macro call may produce unexpected results.</dd> 
 
<dd>The `row’ macro defines a counter `XXcol’ that can be inspected and is incremented by predefined macros adding columns to a row. The counter is initially 0. Predefined macros adding columns to a row add the number of columns they add to the row inserting the contents of those columns. These macros rely on the correct value of this counter and any user-defined macros adding columns to table rows should correctly update `XXcol’. In html `attrib’ macro applies to the `&lt;tr&gt;’ tag.</dd> 
 
<dd>Instead of using `row’ in `table’, consider using `tr’ in `tbl’.</dd> 
<dt>`rowline()’</dt> 
<dd>Sets a horizontal line over the full width of the table. See also the `columnline’ macro. Use `rowline’ instead of a `row’ macro call to provide a table with a horizontal line-separator.</dd> 
 
<dd>Instead of using `rowline’ consider using `tline’ in a `tbl’ argument.</dd> 
<dt>`sc(text)’</dt> 
<dd>Set `text’ in the tt (code) font, using small caps. In html the `attrib’ macro is not supported, while the code section is embedded in a `&lt;div style=&quot;font-size: 90%&quot;&gt;’ section.</dd> 
<dt>`sect(title)’</dt> 
<dd>Starts a new section. In html the `attrib’ macro is recognized by the `&lt;h2&gt;’ tag.</dd> 
<dt>`setaffilstring(name)’</dt> 
<dd>Defines `name’ as the `affiliation information’ string, by default <i>AFFILIATION INFORMATION</i>. E.g., after `setaffilstring(AFILIACION)’, YODL outputs this Spanish string to describe the affiliation information. Currently, it is relevant only for txt.</dd> 
<dt>`setauthorstring(name)’</dt> 
<dd>Defines `name’ as the `Author information’ string, by default <i>AUTHOR INFORMATION</i>. E.g., after `setauthorstring(AUTOR)’, YODL outputs this portuguese string to describe the author information. Currently, it is relevant only for txt.</dd> 
<dt>`setchapterstring(name)’</dt> 
<dd>Defines `name’ as the `chapter’ string, by default <i>Chapter</i>. E.g., after `setchapterstring(Hoofdstuk)’, YODL gains some measure of national language support for Dutch. Note that LaTeX support has its own NLS, this macro doesn’t affect the way LaTeX output looks.</dd> 
<dt>`setdatestring(name)’</dt> 
<dd>Defines `name’ as the `date information’ string, by default <i>DATE INFORMATION</i>. E.g., after `setdatestring(DATA)’, YODL outputs this portuguese string to describe the date information. Currently, it is relevant only for txt.</dd> 
<dt>`setfigureext(name)’</dt> 
<dd>Defines the `name’ as the `figure’ extension. The extension should include the period, if used. E.g., use setfigureext(.ps) if the extensions of the figure-images should end in `.ps’</dd> 
<dt>`setfigurestring(name)’</dt> 
<dd>Defines the `name’ as the `figure’ text, used e.g. in figure captions. E.g., after `setfigurestring(Figuur)’, Yodl uses Dutch names for figures.</dd> 
<dt>`sethtmlfigureext(ext)’</dt> 
<dd>Defines the filename extension for HTML figures, defaults to `.jpg’. Note that a leading dot must be included in `ext’. The new extension takes effect starting with the following usage of the `figure’ macro. It is only active in html, but otherwise acts identically as setfigureext().</dd> 
 
<dd>See also the `setlatexfigureext’ macro.</dd> 
<dt>`htmlmetacharset(meta-charset)’</dt> 
<dd>Adds `&lt;meta charset=&quot;meta-charset&quot;&gt;’ to the head of html documents. By default `&lt;meta charset=&quot;UTF-8&quot;&gt;’ is used. This macro is only active in the preamble and is only interpreted for html conversions.</dd> 
<dt>`setincludepath(name)’</dt> 
<dd>Sets a new value of the include-path specification used when opening .yo files. A warning is issued when the path specification does not include a .: element. Note that the local directory may still be an element of the new include path, as the local directory may be the only or the last element of the specification. For these eventualities the new path specification is not checked.</dd> 
<dt>`setlanguage(name)’</dt> 
<dd>Installs the headers specific to a language. The argument must be the name of a language, whose headers have been set by a corresponding languageXXX() call. For example: languagedutch(). The language macros should set the names of the headers of the following elements: table of contents, affiliation, author, chapter, date, figure, part and title</dd> 
<dt>`setlatexalign(alignment)’</dt> 
<dd>This macro defines the table alignment used when setting tables in LaTeX. Use as many `l’ (for left-alignment), `r’ (for right alignment), and `c’ (for centered-alignment) characters as there are columns in the table. See also `table()’.</dd> 
 
<dd>Instead of using the `table’ macro consider using the `tbl’ macro.</dd> 
<dt>`setlatexfigureext(ext)’</dt> 
<dd>Defines the filename extension for encapsulated PostScript figures in LaTeX, defaults to `.ps’. The dot must be included in t new extension `ext’. The new extension takes effect starting with a following usage of the `figure’ macro. It is only active in LaTeX, but otherwise acts identically as setfigureext().</dd> 
 
<dd>See also the `sethtmlfigureext’ macro.</dd> 
<dt>`setlatexverbchar(char)’</dt> 
<dd>Set the char used to quote LaTeX \verb sequences</dd> 
<dt>`setmanalign(alignment)’</dt> 
<dd>This macro defines the table alignment in the context of the `table’ macro, and is used when setting tables in man-pages (see <b><a href="/docs/linux/man/1-tbl/">tbl</a></b>(1)).</dd> 
 
<dd>Use as many `l’ (for left-alignment), `r’ (for right alignment), and `c’ (for centered-alignment) characters as there are columns in the table.</dd> 
 
<dd>Use `s’ to indicate that the column to its left is combined (spans into) the current column. Use this specification when cells spanning multiple columns must be defined.</dd> 
 
<dd>Each row in a table which must be convertible to a manpage may be preceded by its own `setmanalign’ call.</dd> 
 
<dd>Note that neither `rowline’ nor `columnline’ requires `setmanalign’ specifications, as these macros define rows by themselves. It is the responsibility of the author to ensure that the number of alignment characters is equal to the number of columns of the table.</dd> 
 
<dd>Instead of using the `table’ macro consider using the `tbl’ macro.</dd> 
<dt>`setpartstring(name)’</dt> 
<dd>Defines `name’ as the `part’ string, by default <i>Part</i>. E.g., after `setpartstring(Teil)’, Yodl identifies parts in the German way. Note that LaTeX output does its own national language support; this macro doesn’t affect the way LaTeX output looks.</dd> 
<dt>`setrofftab(x)’</dt> 
<dd>Sets the character separating items in a line of input data of a `roff’ (manpage) table. By default it is set to `~’. This separator is used internally, and needs only be changed (into some unique character) if the table elements themselves contain `~’ characters.</dd> 
 
<dd>This macro can be used in the context of the `table’ and `tbl’ macros.</dd> 
<dt>`setrofftableoptions(optionlist)’</dt> 
<dd>Set options used for man-conversion, as used by the `tbl’ and `table’ macros. By default no options are used. Multiple options should be separated by blanks. From the <b><a href="/docs/linux/man/1-tbl/">tbl</a></b>(1) manpage, the following options are available:</dd> 
<dt>o</dt> 
<dd>`center’ Centers the table; default is left-justified. In the context of the `tbl’ macro this is implied when the `tbl’ macro is specified as argument of the `center’ macro.</dd> 
<dt>o</dt> 
<dd>`expand’ Makes the table as wide as the current line length</dd> 
<dt>o</dt> 
<dd>`box’ Encloses the table in a box</dd> 
<dt>o</dt> 
<dd>`allbox’ Encloses each item of the table in a box  </dd> 
 
<dd>See also `setrofftab’ which is used to set the character separating items in a line of input data.</dd> 
<dt>`settitlestring(name)’</dt> 
<dd>Defines `name’ as the `title information’ string, by default <i>TITLE INFORMATION</i>. E.g., after `settitlestring(TITEL)’, YODL outputs this Dutch string to describe the title information. Currently, it is relevant only for txt.</dd> 
<dt>`settocstring(name)’</dt> 
<dd>Defines `name’ as the `table of contents’ string, by default <i>Table of</i> <i>Contents</i>. E.g., after `settocstring(Inhalt)’, YODL identifies the table of contents in the German way. Note that LaTeX output does its own national language support; this macro doesn’t affect the way LaTeX output looks.</dd> 
<dt>`sgmlcommand(cmd)’</dt> 
<dd>Writes `cmd’ to the output when converting to sgml. The `cmd’ is not further expanded by Yodl.</dd> 
<dt>`sgmltag(tag)(onoff)’</dt> 
<dd>Similar to `htmltag’, but used in the SGML converter.</dd> 
<dt>`sloppyhfuzz(points)’</dt> 
<dd>By default, LaTeX output contains commands that cause it to shut up about hboxes that are less than 4pt overfull. When `sloppyhfuzz()’ appears before stating the document type, LaTeX complaints occur only if hboxes are overfull by more than `points’.</dd> 
<dt>`standardlayout()’</dt> 
<dd>Enables the default LaTeX layout. When this macro is absent, then the first lines of paragraphs are not indented and the space between paragraphs is somewhat larger. The `standardlayout()’ directive must appear <b>before</b> stating the document type as `article’, `report’, etc..</dd> 
<dt>`strong(contents)’</dt> 
<dd>In html and xml the `contents’ are set between `&lt;strong&gt;’ and `&lt;/strong&gt;’ tags. In html `attrib’ macro applies to the `&lt;strong&gt;’ tag.</dd> 
<dt>`subs(text)’</dt> 
<dd>Sets text in subscript in supporting formats. In html the `attrib’ macro is recognized by the `&lt;sub&gt;’ tag.</dd> 
 
<dd>For <i>super</i>scripting, the `sups’ macro can be used.</dd> 
<dt>`subsect(title)’</dt> 
<dd>Starts a new subsection. Other sectioning commands are `subsubsect’ and `subsubsubsect’. In html `attrib’ macro applies to the `&lt;h3&gt;’ tag.</dd> 
<dt>`subsubsect(title)’</dt> 
<dd>Starts a sub-subsection. In html `attrib’ macro applies to the `&lt;h4&gt;’ tag.</dd> 
<dt>`subsubsubsect(title)’</dt> 
<dd>Starts a sub-sub-sub-subsection. This level of sectioning is not numbered, in contrast to `higher’ sectionings.</dd> 
<dt>`sups(text)’</dt> 
<dd>Sets text in superscript in supporting formats In html the `attrib’ macro is recognized by the `&lt;sup&gt;’ tag.</dd> 
 
<dd>For <i>sub</i>scripting, the `subs’ macro can be used.</dd> 
<dt>`table(nColumns)(alignment)(Contents)’</dt> 
<dd>Instead of using the `table’ macro, consider using the `tbl’ macro.</dd> 
 
<dd>The `table()’-macro defines a table. Its first argument specifies the number of columns in the table.</dd> 
 
<dd>Its second argument specifies the (standard) alignment of the information within the cells as used by LaTeX or man/ms. Use `l’ for left-alignment, `c’ for centered-alignment and `r’ for right alignment.</dd> 
 
<dd>Its third argument defines the contents of the table which are the rows, each containing column-specifications and optionally man/ms alignment definitions for this row.</dd> 
 
<dd>See also the `tableatt’ macro and the specialized `setmanalign()’ macro.</dd> 
<dt>`tableatt(nColumns)(alignment)(Contents)’</dt> 
<dd>Instead of using the `tableatt’ macro, consider using the `tbl’ macro.</dd> 
 
<dd>The `tableatt()’-macro defines a table. The last `attrib’ call that was specified before using the `tableatt()’-macro is used to specify html attributes for the table. E.g., to center a table in html use <pre>    attrib(style=&quot;margin-left:auto;margin-right:auto;&quot;)
    tableatt(...)
        </pre> The macro’s first argument specifies the number of columns in the table. Its second argument specifies the (standard) alignment of the information within the cells as used by LaTeX or man/ms. Use `l’ for left-alignment, `c’ for centered-alignment and `r’ for right alignment. Its third argument defines the contents of the table which are the rows, each containing column-specifications and optionally man/ms alignment definitions for this row.</dd> 
 
<dd>See also the `table’ macro and the specialized `setmanalign()’ macro.</dd> 
<dt>`tac(alignment)(contents)’</dt> 
<dd>This macro is one of the four macros that can be used to define column contents of rows of tables defined by the `tbl’ macro. Alternatively, `tc, tnc’, and `tnac’ can be used.</dd> 
 
<dd>The `tac’ macro is used as argument of the `tr’ macro. The cell’s alignment is defined by the `alignment’ specification, containing at most two alignment specifications: a horizontal alignment (one of c, l, r (centered, left-aligned, right-aligned)) and a vertical alignment (one of t, b (vertical top- and bottom-alignment)) (not all conversion types may support all alignment types, e.g., man-conversion does not support vertical bottom alignment). Specifications other than c, l, r, b, and t and specifications beyond the second one are ignored. The result of specifying conflicting alignment types (e.g., `lr’ or `tb’) is not defined.</dd> 
 
<dd>When converting to `man’, if the table’s contents should span multiple rows, then a <b>groff/troff</b>(1) <i>text block</i> must be used. Since most tables do not use this, a text block is not generated by default. To actually wrap the contents of column elements in a text block while converting to `man’ prefix the first text block requiring a text-block wrapping by `twrap(1)’, and end the last text block requiring a text-block wrapping by `wrap(0)’.</dd> 
 
<dd>The `tao’ macro can be used to overrule the specified alignment for a specific conversion type.</dd> 
 
<dd>The macro `tac’ recognizes `attrib’.</dd> 
<dt>`tao(type)(specification)’</dt> 
<dd>This macro is used inside the `tbl’ macro to override the alignment specification that would otherwise be used for the next table element. It is only active for the next `tc, tnc, tac,’ or `tnac’ call. Its first argument defines the conversion type for which the override should be used, its second argument defines the alignment specification to use.</dd> 
 
<dd>Here are some examples: <pre>tbl(lr)(
    tr(
        tc(left aligned)
        tc(right aligned)
    )
    tr(
        tao(html)(c)
          tc(left aligned, centered with html)
        tao(latex)(l)
        tao(man)(l)
          tac(c)(centered, latex and man: left aligned)
    )
)
        </pre>  </dd> 
 
<dd>Further details about the `tao’ macro are provided in the <b>yodltables</b>(7) man-page.</dd> 
<dt>`tbl(align)(contents)’</dt> 
<dd>The `tbl’ macro refines the more basic `table’ macro. It was named after the <b><a href="/docs/linux/man/1-tbl/">tbl</a></b>(1) table formatting program used with <b><a href="/docs/linux/man/1-troff/">troff</a></b>(1) documents.</dd> 
 
<dd>The `tbl’ macro currently is available for `html, man/ms, latex’ and `txt’ conversions.</dd> 
 
<dd>Its first argument defines the alignment of the information in the table’s columns, and is used by all conversions except `txt’. Use `l’ for left-alignment, `c’ for centered-alignment and `r’ for right-alignment. Individual cells of the table may override these default settings using the macros `tac’ and `tnac’.</dd> 
 
<dd>Its second argument defines the contents of the table consisting of rows (using `tr’), and horizontal lines (using `tline’), which may extend over the full table width or may cover one or more individual columns. With `txt’ conversion rough approximations of horizontal lines are used.</dd> 
 
<dd>Tables defined by the `tbl’ macro are centered (pseudo centering (8 space characters) is used for `txt’ conversion) when used as argument of the `center’ macro.</dd> 
 
<dd>See also the `tao’ macro for information about how to realize specific alignments for specific conversion types.</dd> 
 
<dd>When defining `tbl’ tables it is advised to clearly layout the table specification. To avoid inadvertently introducing new lines lines should end in a backslash (or The macro `tbl’ recognizes `attrib’.</dd> 
<dt>`tc(contents)’</dt> 
<dd>This macro is one of the four macros that can be used to define column contents of rows of tables defined by the `tbl’ macro. Alternatively, `tnc, tac’, and `tnac’ can be used.</dd> 
 
<dd>The `tc’ macro is used as argument of the `tr’ macro. Its order within a row defines its type attribute, using the alignment specification defined by the first argument of the `tbl’ call. E.g., if `tbl(clr)(...)’ was used, then the contents of the first `tc’ call in a `tr’ is centered in the table’s first column; the contents of the second `tc’ call is left-aligned in the table’s second column; and the contents of the third `tc’ call is right-aligned in the table’s third column.</dd> 
 
<dd>When converting to `man’, if the table’s contents should span multiple rows, then a <b>groff/troff</b>(1) <i>text block</i> must be used. Since most tables do not use this, a text block is not generated by default. To actually wrap the contents of column elements in a text block while converting to `man’ prefix the first text block requiring a text-block wrapping by `twrap(1)’, and end the last text block requiring a text-block wrapping by `wrap(0)’.</dd> 
 
<dd>The `tao’ macro can be used to overrule the default alignment specification for a specific conversion type.</dd> 
 
<dd>The macro `tc’ recognizes `attrib’.</dd> 
<dt>`tcell(text)’</dt> 
<dd>Roff helper to set a table text-cell, i.e., a paragraph. For LaTeX special table formatting p{} should be used.</dd> 
 
<dd>When using the `tbl’ macro for defining tables the `twrap’ macro can be used to set table elements in text-blocks (i.e., enclosing text, possibly containing newlines in `T{’ and `T}’ sequences).</dd> 
<dt>`telycommand(cmd)’</dt> 
<dd>Writes `cmd’ to the output when converting to tely. The `cmd’ is not further expanded by Yodl.</dd> 
<dt>`TeX()’</dt> 
<dd>The TeX symbol.</dd> 
<dt>`texinfocommand(cmd)’</dt> 
<dd>Writes `cmd’ to the output when converting to texinfo. The `cmd’ is not further expanded by Yodl.</dd> 
<dt>`tindex()’</dt> 
<dd>Generate an index entry for LaTex() or texinfo t-indices. Its argument is the index entry. See also the `[cfpv]index’ macro.</dd> 
<dt>`titleclearpage()’</dt> 
<dd>Forces a new page (using `clearpage’) following the title of a document. This is already the default in books and reports, but can be overruled using `notitleclearpage’. When present, it must appear in the <i>preamble</i>, i.e., before the document type is stated as article, book or report.</dd> 
<dt>`tline(beginNr)(endNr)’</dt> 
<dd>This macro is used to insert a horizontal line spanning one or more columns of a table defined by the `tbl’ macro.</dd> 
 
<dd>If `endNr’ is not specified, and the `tline’ call does not follow a previous `line’ call in which `endNr’ <i>was</i> specified, then a horizontal line spanning the full width of the table is defined (except when converting to plain text in which case a line of `beginNr’ - (minus) characters is written; if `beginNr’ is not specified then a line of 60 - characters is written).</dd> 
 
<dd>If `endNr’ is not specified, but the `tline’ call follows previous `tline’ calls that did specify `endNr’ then the current row is ended.</dd> 
 
<dd>If `endNr’ is specified, then a horizontal line is set, starting at column number `beginNr’ continuing through column number `endNr’. Note that these are <i>numbers</i>, not <i>offsets</i>: `beginNr’ should be at least 1, `endNr’ must at least be equal to `beginNr’ and should be at most equal to the number of columns in the table. The `beginNr’ values of subsequent `tline’ calls refer to the same row as the first `tline’ call, and must exceed `endNr’ of the previous `tline’ call.</dd> 
 
<dd>Examples: <pre>    tline()()       sets a line spanning the full table width
    tline(1)(1)     sets a line in column 1
    tline(3)(4)     sets another line in column 3 and 4
    tline()()       ends the previous line
    tline()()       sets a line spanning the full table width
        </pre>  </dd> 
<dt>`tnac(nCells)(alignment)(contents)’</dt> 
<dd>This macro is one of the four macros that can be used to define column contents of rows of tables defined by the `tbl’ macro. Alternatively, `tc, tac’, and `tnc’ can be used.</dd> 
 
<dd>The `tnac’ macro is used as argument of the `tr’ macro. Its first argument defines the number of columns spanned by the contents (2nd argument) of the `tnc’ macro.</dd> 
 
<dd>The cell’s alignment is defined by the macro’s second (`alignment’) specification, containing at most two alignment specifications: a horizontal alignment (one of c, l, r (centered, left-aligned, right-aligned)) and a vertical alignment (one of t, b (vertical top- and bottom-alignment)) (not all conversion types may support all alignment types). Specifications other than c, l, r, b, and t and specifications beyond the second one are ignored. The result of specifying conflicting alignment types (e.g., `lr’ or `tb’) is not defined.</dd> 
 
<dd>When converting to `man’, if the table’s contents should span multiple rows, then a <b>groff/troff</b>(1) <i>text block</i> must be used. Since most tables do not use this, a text block is not generated by default. To actually wrap the contents of column elements in a text block while converting to `man’ prefix the first text block requiring a text-block wrapping by `twrap(1)’, and end the last text block requiring a text-block wrapping by `wrap(0)’. Multiple rows in a text block are top-aligned with left and righ neighboring cells.</dd> 
 
<dd>The `tao’ macro can be used to overrule the default alignment specification for a specific conversion type.</dd> 
 
<dd>The macro `tnac’ recognizes `attrib’.</dd> 
<dt>`tnc(nCells)(contents)’</dt> 
<dd>This macro is one of the four macros that can be used to define the column contents of rows of tables that are defined by the `tbl’ macro. Alternatively, `tc, tac’, and `tnac’ can be used.</dd> 
 
<dd>The `tnc’ macro is used as argument to the `tr’ macro. Its first argument defines the number of columns spanned by the contents (2nd argument) of the `tnc’ macro. The contents are centered in the `nCells’ columns.</dd> 
 
<dd>When converting to `man’, if the table’s contents should span multiple rows, then a <b>groff/troff</b>(1) <i>text block</i> must be used. Since most tables do not use this, a text block is not generated by default. To actually wrap the contents of column elements in a text block while converting to `man’ prefix the first text block requiring a text-block wrapping by `twrap(1)’, and end the last text block requiring a text-block wrapping by `wrap(0)’. Multiple rows in a text block are top-aligned with left and righ neighboring cells.</dd> 
 
<dd>The `tao’ macro can be used to overrule the default alignment specification for a specific conversion type.</dd> 
 
<dd>The macro `tc’ recognizes `attrib’.</dd> 
<dt>`tocclearpage()’</dt> 
<dd>With the LaTeX converter, a `clearpage()’ directive if inserted, immediately following the document’s table of contents. This is already the default in all but the `article’ document type, but it can be overruled by `notocclearpage()’. When present, it must appear in the <i>preamble</i>; i.e., before the document type is stated with `article’, `book’ or `report’. With other converters than the LaTeX converter, it is ignored.</dd> 
<dt>`tr(contents)’</dt> 
<dd>This macro defines the rows of a table that is defined by the `tbl’ macro.</dd> 
 
<dd>The macro `tr’ expects one argument: the contents of the row, defining the row’s column elements. It is not used for defining a (partial) horizontal line: to set horizontal lines in a table defined by the `tbl’ macro use the macro `tline’.</dd> 
 
<dd>Normally the contents of the columns in a (`tr’) row is defined by of one or more calls to the macros `tc, tac, tnc,’ and/or `tnac’.</dd> 
 
<dd>The macro `tr’ recognizes `attrib’.</dd> 
<dt>`tt(text)’</dt> 
<dd>Sets `text’ in teletype font, and prevents it from being expanded. When converting to man, `text’ is surrounded by a backtick and a single quote character.</dd> 
 
<dd>For unbalanced parameter lists, use `CHAR(40)’ to get `(’ and `CHAR(41)’ to get `)’.</dd> 
 
<dd>The `tt’ macro does interpret character tables as well as any `SUBST’ definitions. This is usually what is intended. In situations where this is unwelcome the `ttbegin’ and `ttend’ pair of macros can be used, between which the builtin commands `PUSHSUBST, POPSUBST, NOEXPAND’ and/or `NOTRANS’ can be used. E.g., to clearly show two hyphens in LaTeX teletype font use <pre>    ttbegin()--ttend()
    </pre> rather than <pre>    tt(--)
    </pre> Likewise, use `ttbegin’ and `ttend’ if the teletype text contains accented letters like e. To set this in teletype font use `ttbegin()\&quot;’`e+ttend()’.</dd> 
 
<dd>With html conversions the `attrib’ macro applies to the `&lt;code&gt;’ tag.</dd> 
 
<dd>With man conversions the arguments of tt macros can be quoted. See the `manttquoted’ macro for details.</dd> 
<dt>`ttbegin()’</dt> 
<dd>Initiates text set in teletype font. Following the text to set in teletype font a `ttend()’ macro should be called.</dd> 
 
<dd>Usually the `tt’ macro can be used instead of the `ttbegin’ -- `ttend’ combination. However, `tt’ interprets character tables as well as `SUBST’ definitions. In situations where this is unwelcome the `ttbegin’ and `ttend’ pair of macros can be used, between which builtin commands like `PUSHSUBST, POPSUBST, NOEXPAND’ and/or `NOTRANS’ can be used.</dd> 
 
<dd>In html the `attrib’ macro applies to the `&lt;code&gt;’ tag.</dd> 
<dt>`ttend()’</dt> 
<dd>Ends text set in teletype font following `ttbegin’. Refer to the `ttbegin’ macro’s description for details.</dd> 
<dt>`twrap(value)’</dt> 
<dd>Used for man/ms conversions only: when called with a non-zero argument before using the `tc, tnc, tac’, and `tnac’ macros then their contents are wrapped in text blocks (`T{ ... T}’ blocks). To end the wrapping `twrap(0)’ must be called. E.g., in the following row-definition the contents of columns three and four are set in T-blocks when converting to man/ms: <pre>    tr(tc(one)tc(two)twrap(1)tc(one)tc(two)twrap(0))</pre>  </dd> 
<dt>`txtcommand(cmd)’</dt> 
<dd>Writes `cmd’ to the output when converting to txt. The `cmd’ is not further expanded by Yodl.</dd> 
<dt>`url(description)(locator)’</dt> 
<dd>In LaTeX documents the `description’ is sent to the output. For HTML, a link is created with the descriptive text `description’ and pointing to `locator’. The `locator’ should be the full URL, including service; e.g, `http://www.icce.rug.nl’, but excluding the double quotes that are necessary in plain HTML. Use the macro `link’ to create links within the same document. For other formats, something like <i>description [locator]</i> will appear. In html `attrib’ macro applies to the `&lt;a&gt;’ tag.</dd> 
<dt>`verb(text)’</dt> 
<dd>Sets `text’ in verbatim mode: not subject to macro expansion or character table expansion, and starting with Yodl version 4.00.00: not using `SUBST’ definitions. See also `verborg’, which does not provide the protection against `SUBST’ definitions.</dd> 
 
<dd>While converting Yodl-documents to target document types Yodl frequently uses the (not further documented) builtin function `XXSUBST’. In the unlikely event that the text `XXSUBST(...)’ must be written in a document, the sequence <pre>    XXSUBST+CHAR(40)...CHAR(41)
    </pre> can be used.</dd> 
 
<dd>The text that is passed as argument to the `verb’-macro appears literally on the output, usually in a teletype font (that depends on the output format). This macro is for larger chunks, e.g., listings.</dd> 
 
<dd>When starting the `verb(’ macro on a line by itself and writing the closing parenthesis on a line by itself then those newlines also appear in the resulting verbatim text. To omit those lines immediately start the first line of text after `verb’ and append the closing parenthesis to the last line of verbatim text. E.g., <pre>verb(    First line of indented literal text
    Last line of indented literal text)</pre>  </dd> 
 
<dd>When unbalanced parameter lists are required, use `CHAR(40)’ to get `(’ and `CHAR(41)’ to get `)’.</dd> 
<dt>`verbinclude(filename)’</dt> 
<dd>Reads filename and inserts it literally in the text, set in verbatim mode. not subject to macro expansion. The text appears literally on the output, usually in a teletype font (that depends on the output format). This macro is an alternative to `verb(...)’, when the text to set in verbatim mode is better kept in a separate file.</dd> 
<dt>`verbinsert(args)’</dt> 
<dd>Passes `args’ to <b>yodlverbinsert</b>(1), inserting its output into the converted file. This macro can be used to insert, e.g., a line-numbered indented file, or a labeled subsection of a file, into the file that’s currently being written by `yodl’. E.g, <pre>verbinsert(-ans4 file)       -- inserts file, showing line
                                numbers, using a 4 blank-space
                                character wide indentation.
verbinsert(-ns4 //SECT file) -- inserts the section of file, 
                                labeled //SECT file, showing 
                                line numbers, using a 4 
                                blank-space character wide 
                                indentation.
    </pre>  </dd> 
<dt>`verborg(text)’</dt> 
<dd>Sets `text’ in verbatim mode: not subject to macro expansion or character table expansion, and starting with Yodl version 4.00.00: this macro replaces the previously defined `verb’ macro. The current `verb’ macro surrounds this macro by `PUSHSUBST’ and `POPSUBST’.</dd> 
 
<dd>The text that is passed as argument to the `verborg’-macro appears literally on the output, albeit that `SUBST’ definitions are processed, usually in a teletype font (that depends on the output format). This macro is for larger chunks, e.g., listings.</dd> 
 
<dd>When unbalanced parameter lists are required, use `CHAR(40)’ to get `(’ and `CHAR(41)’ to get `)’.</dd> 
<dt>`verbpipe(command)(text)’</dt> 
<dd>Pipe text through command, but don’t expand the output.</dd> 
<dt>`vindex()’</dt> 
<dd>Generate an index entry for LaTex() or texinfo v-indices. Its argument is the index entry. See also the `[cfkpt]index’ macro.</dd> 
<dt>`whenhtml(text)’</dt> 
<dd>Sends `text’ to the output when in HTML conversion mode. The text is further expanded if necessary.</dd> 
<dt>`whenlatex(text)’</dt> 
<dd>Sends `text’ to the output when in LATEX conversion mode. The text is further expanded if necessary.</dd> 
<dt>`whenman(text)’</dt> 
<dd>Sends `text’ to the output when in MAN conversion mode. The text is further expanded if necessary.</dd> 
<dt>`whenms(text)’</dt> 
<dd>Sends `text’ to the output when in MS conversion mode. The text is further expanded if necessary.</dd> 
<dt>`whensgml(text)’</dt> 
<dd>Sends `text’ to the output when in SGML conversion mode. The text is further expanded if necessary.</dd> 
<dt>`whentely(text)’</dt> 
<dd>Sends `text’ to the output when in TELY conversion mode. The text is further expanded if necessary.</dd> 
<dt>`whentexinfo(text)’</dt> 
<dd>Sends `text’ to the output when in TEXINFO conversion mode. The text is further expanded if necessary.</dd> 
<dt>`whentxt(text)’</dt> 
<dd>Sends `text’ to the output when in TXT conversion mode. The text is further expanded if necessary.</dd> 
<dt>`whenxml(text)’</dt> 
<dd>Sends `text’ to the output when in XML conversion mode. The text is further expanded if necessary.</dd> 
<dt>`xit(itemname)’</dt> 
<dd>Starts an xml menu item where the file to which the menu refers to is the argument of the xit() macro. It should be used as argument to xmlmenu(), which has a 3rd argument: the default path prefixed to the xit() elements.</dd> 
 
<dd>This macro is only available within the xml-conversion mode. The argument must be a full filename, including .xml extension, if applicable.</dd> 
 
<dd>No .xml extension indicates a subdirectory, containing another sub-menu.</dd> 
<dt>`xmlcommand(cmd)’</dt> 
<dd>Writes `cmd’ to the output when converting to xml. The `cmd’ is not further expanded by Yodl.</dd> 
<dt>`xmlmenu(order)(title)(menulist)’</dt> 
<dd>Starts an xmlmenu. Use itemization() to define the items. Only available in xml conversion. The menutitle appears in the menu as the heading of the menu. The menulist is a series of xit() elements, containing the name of the file to which the menu refers as their argument (including a final /). Prefixed to evert every xit()-element is the value of XXdocumentbase.</dd> 
 
<dd>Order is the the `order’ of the menu. If omitted, no order is defined.</dd> 
<dt>`xmlnewfile()’</dt> 
<dd>In XML output, starts a new file. All other formats are not affected. Note that you must take your own provisions to access the new file; say via links. Also, it’s safe to start a new file just befoore opening a new section, since sections are accessible from the clickable table of contents. The XML converter normally only starts new files prior to a `chapter’ definition.</dd> 
<dt>`xmlsetdocumentbase(name)’</dt> 
<dd>Defines `name’ as the XML document base. No default. Only interpreted with xml conversions. It is used with the figure and xmlmenu macros.</dd> 
<dt>`xmltag(tag)(onoff)’</dt> 
<dd>Similar to `htmltag’, but used in the XML converter.</dd>
</dl> <h2>OPTIONS</h2>
<p>No options are relevant in respect to the macros.</p> <h2>FILES</h2>
<p>The files in <b>tmp/wip/macros</b> define the converter’s macro packages. The scripts <b>yodl2tex</b>, <b>yodl2html</b>, <b>yodl2man</b> etc. perform the conversions.</p> <h2>SEE ALSO</h2>
<p><b>yodl</b>(1), <b>yodlbuiltins</b>(7), <b>yodlconverters</b>(1), <b>yodlletter</b>(7), <b>yodlmanpage</b>(7), <b>yodlpost</b>(1), <b>yodlstriproff</b>(1), <b>yodltables</b>(7), <b>yodlverbinsert</b>(1).</p> <h2>BUGS</h2>
<p>-</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (f.b.brokken@rug.nl),</p>
