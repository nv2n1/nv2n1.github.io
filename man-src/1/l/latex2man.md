---

title: "latex2man(1)"
name: "latex2man"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latex2man/"
description: "Latex2man is a tool to translate UNIX manual pages written with LaTeXinto a format understood by the UNIX man(1)-command. Alternatively HTML, TexInfo, or LaTeX code can be produced too. Output of parts of the text..."
---

<p>Latex2man is a tool to translate UNIX manual pages written with LaTeXinto a format understood by the UNIX <i><a href="/docs/linux/man/1-man/">man</a></i>(1)-command. Alternatively HTML, TexInfo, or LaTeX code can be produced too. Output of parts of the text may be suppressed using the conditional text feature (for this, LaTeX generation may be used).</p> <h2>SYNOPSIS</h2>
<pre><code>latex2man [-ttransfile] [-cCSSfile] [-HMTL] [-h] [-V] [-Cname] [-achar] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>Latex2man reads the file <i>infile</i> and writes <i>outfile</i>. The input must be a LaTeX document using the latex2man LaTeXpackage. Latex2man translates that document into the <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) format using the <b>-man</b> macro package.</p>
<p>Using the <b>-H</b> option, HTML code can be produced, instead of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1). With this option you can, optionally, specify a <i>CSSfile</i> as an argument. CSS (Cascading Style Sheets) allows you to control the appearance of the resulting HTML page. See below for the names of CSS classes that are included in the HTML tags as attributes.</p>
<p>Using the <b>-T</b> option, TexInfo code can be produced, instead of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).</p>
<p>Using the <b>-M</b> option, <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) input is produced.</p>
<p>Using the <b>-L</b> option, LaTeX ouput can be produced, instead of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b><i>transfile</i></dt> 
<dd>Translation for user defined LaTeX macros.</dd> 
<dt><b>-c</b><i>CSSfile</i></dt> 
<dd>If you use the <b>-H</b> you can also specify a file that contains CSS style sheets. The link to the CSS file is inserted into the generatedHTML output using the specified <i>CSSfile</i> filename.</dd> 
<dt><b>-M</b></dt> 
<dd>Produce output suitable for the <i><a href="/docs/linux/man/1-man/">man</a></i>(1) command (default).</dd> 
<dt><b>-H</b></dt> 
<dd>Instead of producing output suitable for the <i><a href="/docs/linux/man/1-man/">man</a></i>(1) command, HTML code is produced (despite the name of the command).</dd> 
<dt><b>-T</b></dt> 
<dd>Instead of producing output suitable for the <i><a href="/docs/linux/man/1-man/">man</a></i>(1) command, TexInfo code is produced (despite the name of the command). The generated .texi-file may be processed with <i><a href="/docs/linux/man/1-makeinfo/">makeinfo</a></i>(1) (to produce an .info-file) which in turn may be installed using <i><a href="/docs/linux/man/1-install-info/">install-info</a></i>(1). The Info tags @dircategory and @direntry are provided.</dd> 
<dt><b>-L</b></dt> 
<dd>The LaTeX source is written to the <i>outfile</i>. This is useful in conjunction with the <b>-C</b><i>name</i> option.</dd> 
<dt><b>-C</b><i>name</i></dt> 
<dd>Output the conditional text for <i>name</i>. If more than one name should be given use quotes: <b>-C</b><i>'name1 name2 ...'</i> <br/> The following names are defined automatically:</dd>
</dl> <dl> 
<dt><b>*</b></dt> 
<dd><b>-H</b> defines HTML</dd> 
<dt><b>*</b></dt> 
<dd><b>-T</b> defines TEXI</dd> 
<dt><b>*</b></dt> 
<dd><b>-M</b> defines MAN</dd> 
<dt><b>*</b></dt> 
<dd><b>-L</b> defines LATEX</dd>
</dl> 
<dl> 
<dt><b>-a</b><i>char</i></dt> 
<dd>Is used only in conjunction with -T. <br/> Background: <br/> TexInfo ignores all blanks before the first word on a new line. In order to produce some additional space before that word (using \SP) some character has to be printed before the additional space. By default this is a . (dot). The <i>char</i> specifies an alternative for that first character. Giving a blank to <b>-a</b> supresses the indentation of a line. <br/> Note: only for the first \SP of a series that <i>char</i> is printed.</dd> 
<dt><b>-h</b></dt> 
<dd>Show a help text.</dd> 
<dt><b>-V</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>latex2man.tex</dt> 
<dd>The LaTeX file containing this Man-page.</dd> 
<dt>latex2man.inc</dt> 
<dd>A file read with \input{..} .</dd> 
<dt>latex2man.sty</dt> 
<dd>The LaTeX package defining the environments and commands.</dd> 
<dt>latex2man.cfg</dt> 
<dd>The configuration file for Latex2man LaTeX-package.</dd> 
<dt>latex2man.css</dt> 
<dd>File containing example CSS definitions.</dd> 
<dt>latex2man.trans</dt> 
<dd>File containing example translations of user defined LaTeX macros.</dd> 
<dt>fancyheadings.sty</dt> 
<dd>A LaTeX package used to typeset head- and foot lines.</dd> 
<dt>fancyhdr.sty</dt> 
<dd>A LaTeX package used to typeset head- and foot lines.</dd> 
<dt>rcsinfo.sty</dt> 
<dd>A LaTeX package used to extract and use RCS version control information in LaTeX documents.</dd> 
<dt><b>latex2man.pdf</b></dt> 
<dd>The PDF version of this document.</dd>
</dl> <h2>SEE ALSO</h2>
<p>LaTeX,TexInfo, <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-makeinfo/">makeinfo</a></i>(1).</p> <h2>LaTeX COMMANDS</h2>
<p>The LaTeX package latex2man is used to write the Man-pages with LaTeX.Since we translate into other text formats, not all LaTeX stuff can be translated.</p> <h3>PACKAGE OPTIONS</h3>
<p>The latex2man package accepts the following options:</p>
<dl> 
<dt>fancy</dt> 
<dd>use the LaTeX package fancyheadings.</dd> 
<dt>fancyhdr</dt> 
<dd>use the LaTeX package fancyhdr.</dd> 
<dt>nofancy</dt> 
<dd>neither the LaTeX package fancyheadings nor fancyhdr are used.</dd>
</dl>
<p>The default option may be specified in the file latex2man.cfg.</p> <h3>PACKAGE SPECIFIC ENVIRONMENTS</h3>
<p>The following environments are provided by the package:</p>
<dl> 
<dt>\begin{Name}{chapter}{name}{author}{info}{title}</dt> 
<dd>The Name environment takes five arguments: 1. the Man-page chapter, 2. the name of the Man-page, 3. the author, 4. some short information about the tool printed in the footline of the Man-page, and 5. a text which is used as title, for HTML and LaTeX (it's ignored for output of the Man-page or TeXinfo. The Name environment must be the first environment in the document. Processing starts with this environment. Any text before this is ignored (exception: the setVersion and setDate commands). (Note: all arguments of \begin{Name} must be written on one line).</dd> 
<dt>\begin{Table}[width]{columns}</dt> 
<dd>The Table environment takes two arguments: the first optional one specifies a width of the last column, the second one gives the number of columns. For example:</dd>
</dl>
<p>\begin{Table}[2cm]{3} <br/> Here &amp; am &amp; I \\\hline <br/> A 1 &amp; A 2 &amp; A 3 1 2 3 4 5 A 3 1 2 3 4 5 \\ <br/> B 1 &amp; B 2 &amp; B 3 \\ <br/> \end{Table}</p>
<p>will be typeset as:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Here </td> <td>am </td> <td>I </td> </tr> <tr> <td>A 1 </td> <td>A 2 </td> <td>A 3 1 2 3 4 5 A 3 1 2 3 4 5</td> </tr> <tr> <td>B 1 </td> <td>B 2 </td> <td>B 3 </td> </tr>
</table>
<p>If no optional <i>width</i> argument is given, all entries are typeset left justified. The <i>width</i> is a length measured absolutly in <i>cm</i>. Processing with LaTeX a p{width} column is typeset as last column. The translation to <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) commands results in a lw(width) column specification. Translating to HTML and TexInfo ignores the <i>width</i> parameter.</p>
<p>\hline may be used.</p>
<p>If the Man-page is formatted with <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) and tables are used, the <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1) preprocessor should be called, usually by giving a <b>-t</b> to the call of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1). When viewing the generated manula page using <i><a href="/docs/linux/man/1-man/">man</a></i>(1), <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1) is called automatically.</p>
<dl> 
<dt>\begin{Description}</dt> 
<dd>is the same as \begin{description}</dd> 
<dt>\begin{Description}[label]</dt> 
<dd>is similar to \begin{description}, but the item labels have at minimum the size of the (optional) word <i>label</i>. The difference is visible only in the DVI and PDF-output, not in the troff, TexInfo or HTML output.</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>|a \begin{description}</dd> 
<dt>ab</dt> 
<dd>|ab</dd> 
<dt>abc</dt> 
<dd>|abc</dd>
</dl> 

<dl> 
<dt>a</dt> 
<dd>|a \begin{Description}</dd> 
<dt>ab</dt> 
<dd>|ab</dd> 
<dt>abc</dt> 
<dd>|abc</dd>
</dl> 

<dl> 
<dt>a</dt> 
<dd>|a \begin{Description}[aa]</dd> 
<dt>ab</dt> 
<dd>|ab</dd> 
<dt>abc</dt> 
<dd>|abc</dd>
</dl>  <h3>ACCEPTED LaTeX ENVIRONMENTS</h3>
<p>The following environments are accepted:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>description</dd> 
<dt><b>*</b></dt> 
<dd>enumerate</dd> 
<dt><b>*</b></dt> 
<dd>itemize</dd> 
<dt><b>*</b></dt> 
<dd>verbatim</dd> 
<dt><b>*</b></dt> 
<dd>center</dd>
</dl>
<p>They may be nested:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Itemize and nested center: <br/> A centered line. <br/> <br/> Another centered line. <br/></dd> 
<dt><b>*</b></dt> 
<dd>Another item an nested enumerate</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>a</dd> 
<dt>2.</dt> 
<dd>b</dd>
</dl>  <h3>PACKAGE SPECIFIC MACROS</h3>
<p>The following commands are provided:</p>
<dl> 
<dt>\Opt{option}</dt> 
<dd>Option: \Opt{-o} will be typeset as <b>-o</b>.</dd> 
<dt>\Arg{argument}</dt> 
<dd>Argument: \Arg{filename} will be typeset as <i>filename</i>.</dd> 
<dt>\OptArg{option}{argument}</dt> 
<dd>Option with Argument: <br/> \OptArg{-o}{filename} will be typeset as <b>-o</b><i>filename</i>.</dd> 
<dt>\OptoArg{option}{argument}</dt> 
<dd>Option with optional Argument: <br/> \OptoArg{-o}{filename} will be typeset as <b>-o</b>[<i>filename</i>].</dd> 
<dt>\oOpt{option}</dt> 
<dd>Optional option, e.g. \oOpt{-o} will be typeset as [<b>-o</b>].</dd> 
<dt>\oArg{argument}</dt> 
<dd>Optional argument, e.g. \oArg{filename} will be typeset as [<i>filename</i>].</dd> 
<dt>\oOptArg{option}{argument}</dt> 
<dd>Optional option with argument, e.g. <br/> \oOptArg{-o}{filename} will be typeset as [<b>-o</b><i>filename</i>].</dd> 
<dt>\oOptoArg{option}{argument}</dt> 
<dd>Optional option with optional argument, e.g. <br/> \oOptoArg{-o}{filename} will be typeset as [<b>-o</b>[<i>filename</i>]].</dd> 
<dt>\File{filename}</dt> 
<dd>used to typeset filenames, e.g. \File{filename} will be typeset as filename.</dd> 
<dt>\Prog{prog}</dt> 
<dd>used to typeset program names, e.g. \Prog{latex2man} will be typeset as latex2man.</dd> 
<dt>\Cmd{command}{chapter}</dt> 
<dd>used to typeset references to other commands, e.g. <br/> \Cmd{latex2man}{1} will be typeset as <i><a href="/docs/linux/man/1-latex2man/">latex2man</a></i>(1).</dd> 
<dt>\Bar</dt> 
<dd>is typeset as |.</dd> 
<dt>\Bs</dt> 
<dd>(BackSlash) is typeset as \.</dd> 
<dt>\Tilde</dt> 
<dd>is typeset as a ~.</dd> 
<dt>\Dots</dt> 
<dd>is typeset as ...  </dd> 
<dt>\Bullet</dt> 
<dd>us typeset as *.</dd> 
<dt>\setVersion{..}</dt> 
<dd>set .. as version information.</dd> 
<dt>\setVersionWord{..}</dt> 
<dd>set .. for the word <i>Version:</i> in the footline. <br/> The default is \setVersionWord{Version:}.</dd> 
<dt>\Version</dt> 
<dd>returns the version information.</dd> 
<dt>\setDate{..}</dt> 
<dd>sets .. as date information.</dd> 
<dt>\Date</dt> 
<dd>returns the date information.</dd> 
<dt>\Email{..}</dt> 
<dd>use to mark an Email address: <br/> \Email{Juergen.Vollmer@informatik-vollmer.de} is typeset as: <br/> <b>Juergen.Vollmer@informatik-vollmer.de</b>.</dd> 
<dt>\URL{..}</dt> 
<dd>use to mark an URL: \URL{http://www.foo.de/\Tilde vollmer} is typeset as <br/> <b>http://www.foo.de/~vollmer</b>.</dd> 
<dt>\LatexManEnd</dt> 
<dd>the input file is read and processed until reading end-of-file or <br/> \LatexManEnd (at the beginning of a line). LaTeXignores this command.</dd> 
<dt>\Lbr, \Rbr</dt> 
<dd>is typeset as [ and ] (these variants are needed only somtimes like in <br/> \item[FooBar\LBr xx \Lbr]. Usually [ ] will work.</dd> 
<dt>\LBr, \RBr</dt> 
<dd>is typeset as { and } (these variants are needed when using { or } as arguments to macros.</dd> 
<dt>\Circum</dt> 
<dd>is typeset as ^.</dd> 
<dt>\Percent</dt> 
<dd>is typeset as %.</dd> 
<dt>\TEXbr</dt> 
<dd>If processed with LaTeX causes a linebreak (i.e. is equivalent to \\).In the output of latex2man this macro is ignored.</dd> 
<dt>\TEXIbr</dt> 
<dd>If TexInfo output is generated, causes a linebreak (i.e. is equivalent to \\),otherwise ignored.</dd> 
<dt>\MANbr</dt> 
<dd>If Man-Page output is generated, causes a linebreak (i.e. is equivalent to \\),otherwise ignored.</dd> 
<dt>\HTMLbr</dt> 
<dd>If HTML output is generated, causes a linebreak (i.e. is equivalent to \\),otherwise ignored.</dd> 
<dt>\medskip</dt> 
<dd>An empty line.</dd> 
<dt>\SP</dt> 
<dd>Produces some extra space, works also at the beginning of lines. The code of the second line looks like: \SP abc \SP\SP xx\\: <br/> abc <b> </b><b> </b><b> </b>xx <br/> <b> </b>abc <b> </b><b> </b>xx <br/> <b> </b><b> </b>abc <b> </b>xx</dd>
</dl>
<p>Note: Due to some ``problems'' with TexInfo, the lines starting with \SP have a leading . (dot) in the TexInfo output, see <b>-a</b><i>char</i>.</p> <h3>ACCEPTED MACROS FROM THE RCSINFO PACKAGE</h3>
<dl> 
<dt>\rcsInfo $Id ...$</dt> 
<dd>if the LaTeX package rcsinfo is used, this command is used to extract the date of the Man-page.</dd> 
<dt>\rcsInfoLongDate</dt> 
<dd>if the LaTeX package rcsinfo is used, this command is used to typeset the date coded in the $Id ..$ string.</dd>
</dl> <h3>ACCEPTED LaTeX MACROS</h3>
<p>The following standard LaTeX commands are accepted:</p>
<dl> 
<dt>\section{..}</dt> 
<dd>The section macro takes one argument: the name of the Man-page section. Each Man-page consists of several sections. Usually there are the following sections in a Man-page: <i>Name</i> (special handling as environment, c.f. above), <i>Synopsis</i>, <i>Description</i>, <i>Options</i>, <i>Files</i>, <i>See Also</i>, <i>Diagnostics</i>, <i>Return Values</i>, <i>Bugs</i>, <i>Author</i>, <i>version</i>, etc.</dd>
</dl>
<p><i>Synopsis</i> must be the first section after the Name environment.</p>
<p>Note: Do not use LaTeX-macrosin section names.</p>
<dl> 
<dt>\subsection{..}</dt> 
<dd>works as well as</dd> 
<dt>\subsubsection{..}</dt> 
<dd>those.</dd> 
<dt>\emph{..}</dt> 
<dd>\emph{example} is typeset as <i>example</i>.</dd> 
<dt>\textbf{..}</dt> 
<dd>\textbf{example} is typeset as <b>example</b>.</dd> 
<dt>\texttt{..}</dt> 
<dd>\texttt{example} is typeset as example.</dd> 
<dt>\underline{..}</dt> 
<dd>\underline{example} is typeset as example of underline .</dd> 
<dt>\date{..}</dt> 
<dd>uses .. as date.</dd> 
<dt>\verb+..+</dt> 
<dd>but only + is allowed as delimiter.</dd> 
<dt>$&lt;$ is typeset as &lt;.</dt> 
 
<dt>$&gt;$ is typeset as &gt;.</dt> 
 
<dt>$&lt;=$ is typeset as &lt;=.</dt> 
 
<dt>$&gt;=$ is typeset as &gt;=.</dt> 
 
<dt>$=$ is typeset as =.</dt> 
 
<dt>$&lt;&gt;$ is typeset as &lt;&gt;.</dt> 
 
<dt>$\ge$</dt> 
<dd>is typeset as $&gt;=$.</dd> 
<dt>$\le$</dt> 
<dd>is typeset as $&lt;=$.</dd> 
<dt>$\leftarrow$</dt> 
<dd>is typeset as $&lt;--$.</dd> 
<dt>$\Leftarrow$</dt> 
<dd>is typeset as $&lt;==$.</dd> 
<dt>$\rightarrow$</dt> 
<dd>is typeset as $--&gt;$.</dd> 
<dt>$\Rightarrow$</dt> 
<dd>is typeset as $==&gt;$.</dd> 
<dt>\{ is typeset as {.</dt> 
 
<dt>\} is typeset as }.</dt> 
 
<dt>\$ is typeset as $.</dt> 
 
<dt>\$ is typeset as $,should be used inside macro</dt> 
<dd>arguments.</dd> 
<dt>\_ is typeset as _.</dt> 
 
<dt>\&amp; is typeset as &amp;.</dt> 
 
<dt>\# is typeset as #.</dt> 
 
<dt>\% is typeset as %.</dt> 
 
<dt>\,</dt> 
<dd>is typeset as smaller blank - - (between the two -)</dd> 
<dt>\-</dt> 
<dd>is used to mark hyphenation in a word.</dd> 
<dt>\\ is typeset as a linebreak or marks the end of a column in the</dt> 
<dd>Table environment.</dd> 
<dt>\ (a \ followed by a blank) is typeset as a blank,</dt> 
<dd>although it cannot be used at the beginning of a line to make indentation (see the \SP command).</dd> 
<dt>~ is typeset as a blank.</dt> 
 
<dt>\copyright</dt> 
<dd>is typeset as (C).</dd> 
<dt>\noindent</dt> 
 
<dt>\hline</dt> 
<dd>inside a Table environment.</dd> 
<dt>\item</dt> 
<dd>inside a itemize, enumerate, or description environment.</dd> 
<dt>\today</dt> 
<dd>16 January 2026(see also the rcsinfo LaTeXpackage).</dd> 
<dt>\ss,\&quot;a, ...</dt> 
<dd>\ss = ß, \&quot;a= ä, \&quot;o= ö, \&quot;u= ü, \&quot;A= Ä, \&quot;O= Ö, \&quot;U= Ü. It is allowed to surround these macros in { and } in all places, even inside other macros, e.g. <pre>     \textbf{\&quot;a\&quot;o\&quot;u\&quot;A\&quot;O\&quot;U\ss}
     \textbf{\&quot;a}{\&quot;o}{\&quot;u}{\&quot;A}{\&quot;O}{\&quot;U}{\ss}}
     \textbf{äöüÄÖÜß}
    </pre> </dd>
</dl>
<p><b>äöüÄÖÜß äöüÄÖÜß äöüÄÖÜß</b></p>
<p>If these letters are used in their LATIN-1 8-bit coding, they are translated into the equivalent letter of the desired output format. E.g. Ä becomes &amp;Auml; in HTML and @&quot;A in texinfo.</p>
<dl> 
<dt>\input{..}</dt> 
<dd>Read and process the given filename.</dd>
</dl>
<p>Please note: the name of the LaTeX-macrosand its arguments must be contained in one line.</p> <h3>CONDITIONAL TEXT</h3>
<p>latex2man preprocesses the LaTeX input to allow text to be used conditionally. A special sort of LaTeX comment is used for that purpose.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>%@% IF <i>condition</i> %@%</dd> 
<dt><b>*</b></dt> 
<dd>%@% ELSE %@%</dd> 
<dt><b>*</b></dt> 
<dd>%@% END-IF %@%</dd>
</dl>
<p>A line must contain only such a comment and nothing else. <i>condition</i> is a boolean expression containing ``names'' and operators. The names given with the <b>-C</b><i>name</i> option have the value ``true'', while all other names occuring in the expression are assumed to be ``false''. If the evaluation of the boolean expression results in the value ``true'', the text in the ``then''-part is used and the text in the optional ``else''-part is skipped (and vice versa). The IF/ELSE/END-IF may be nested. As boolean operators the following are allowed:</p>

<table> <tr> <td>||T}&amp;T{ boolean or </td> </tr> <tr> <td>&amp;&amp;T}&amp;T{ boolean and </td> </tr> <tr> <td>! </td> <td>negation </td> </tr>
</table>
<p>( and ) for grouping are allowed.</p>
<p>For example: <br/> %@% IF abc %@% <br/> abc set <br/> %@% IF xyz %@% <br/> xyz set <br/> %@% ELSE %@% <br/> xyz NOT set <br/> %@% END-IF %@% <br/> %@% ELSE %@% <br/> abc NOT set <br/> %@% IF xyz || !XYZ %@% <br/> xyz OR !XYZ set <br/> %@% ELSE %@% <br/> xyz OR !XYZ NOT set <br/> %@% END-IF %@% <br/> %@% END-IF %@%</p>
<p>Run this manual page through latex2man with e.g. <b>-C</b><i>'abc XYZ'</i> and have a look to the generated output. (If simply running the LaTeX-document through LaTeX,all lines are shown in the .dvi file). <br/> abc NOT set <br/> xyz OR !XYZ set <br/>
</p>
<p>To check the conditional text feature, when latex2man is called with</p>
<dl> 
<dt><b>-C</b><i>HTML</i></dt> 
<dd>the lines 1a, 2b, 3b, and 4b;</dd> 
<dt><b>-C</b><i>TEXI</i></dt> 
<dd>the lines 1b, 2a, 3b, and 4b;</dd> 
<dt><b>-C</b><i>MAN</i></dt> 
<dd>the lines 1b, 2b, 3a, and 4b;</dd> 
<dt><b>-C</b><i>LATEX</i></dt> 
<dd>the lines 1b, 2b, 3b, and 4a;</dd> 
<dt>calling LaTeX without preprocessing</dt> 
<dd>all lines</dd>
</dl>
<p>should be shown:</p>
<p>1b. The HTML conditional was not set.</p>
<p>2b. The TEXI conditional was not set.</p>
<p>3a. This text occurs only when viewing the MAN output</p>
<p>4b. The LATEX conditional was not set.</p> <h3>TRANSLATION OF USER DEFINED MACROS</h3>
<p>The user macro translation file (given by the [<b>-t</b><i>transfile</i>]) contains Perl commands specifying the translation of LaTeX macros defined by the user. These macros may have none, one or two arguments. The following code is expected:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Comments start with a # up to the end of the line.</dd> 
<dt><b>*</b></dt> 
<dd>For a macro \foo with no arguments, the following code must be specified:</dd>
</dl> <dl> 
<dt>Translation to Man-Pages</dt> 
<dd>$manMacro{'foo'} = '...';</dd> 
<dt>Translation to HTML</dt> 
<dd>$htmlMacro{'foo'} = '...';</dd> 
<dt>Translation to TexInfo</dt> 
<dd>$texiMacro{'foo'} = '...';</dd>
</dl> <p>where ... is the translation.</p> <dl> 
<dt><b>*</b></dt> 
<dd>For a macro \foo{..} with one argument, the following code must be specified:</dd>
</dl> <dl> 
<dt>Translation to Man-Pages</dt> 
<dd>$manMacro1a{'foo'} = '...'; <br/> $manMacro1b{'foo'} = '...';</dd> 
<dt>Translation to HTML</dt> 
<dd>$htmlMacro1a{'foo'} = '...'; <br/> $htmlMacro1b{'foo'} = '...';</dd>
</dl>

<dl> 
<dt>Translation to TexInfo</dt> 
<dd>$texiMacro1a{'foo'} = '...'; <br/> $texiMacro1b{'foo'} = '...';</dd>
</dl> <p>where ... is the translation. The 1a code is used before the argument, while 1b is typeset after the argument is set.</p> <dl> 
<dt><b>*</b></dt> 
<dd>For a macro \foo{..}{..} with two arguments, the following code must be specified:</dd>
</dl> <dl> 
<dt>Translation to Man-Pages</dt> 
<dd>$manMacro2a{'foo'} = '...'; <br/> $manMacro2b{'foo'} = '...'; <br/> $manMacro2c{'foo'} = '...';</dd> 
<dt>Translation to HTML</dt> 
<dd>$htmlMacro2a{'foo'} = '...'; <br/> $htmlMacro2b{'foo'} = '...'; <br/> $htmlMacro2c{'foo'} = '...';</dd> 
<dt>Translation to TexInfo</dt> 
<dd>$texiMacro2a{'foo'} = '...'; <br/> $texiMacro2b{'foo'} = '...'; <br/> $texiMacro2c{'foo'} = '...';</dd>
</dl> <p>where ... is the translation. The 2a code is used before the first argument, 2b between the two arguments and 2c is typeset after the second argument is set.</p> <dl> 
<dt><b>*</b></dt> 
<dd>The file latex2man.trans contains some example code.</dd>
</dl> <h3>VERBATIM ENVIRONMENT</h3>
<pre>This
    {is}
        \texttt{a}
                  $test$
                         _of_
verbatim
&lt;this is no HTML tag&gt; and no @* TexInfo command
</pre> <h3>SUBSECTION WORKS</h3>
<p>This is a \subsection.</p> <h3>Subsubsection works</h3>
<p>This is a \subsubsection.</p> <h3>Subsubsection still works</h3>
<p>This is another \subsubsection.</p> <h3>GENERAL REMARKS</h3>
<dl> 
<dt>1.</dt> 
<dd>Empty lines are typeset as paragraph separators.</dd> 
<dt>2.</dt> 
<dd>The arguments of the LaTeX commands must not be split over several lines.</dd> 
<dt>3.</dt> 
<dd>Do not nest calls to macros.</dd> 
<dt>4.</dt> 
<dd>Except the mentioned environment and macros, the usage of other LaTeX environments or macros are not translated. Their usage will cause garbage in the output.</dd> 
<dt>5.</dt> 
<dd>latex2man requires Perl version &gt;= 5.0004_03.</dd> 
<dt>6.</dt> 
<dd>If you want to install the system with the distributed Makefile, you need GNU-make. If you don't have it, you should execute the steps shown in the Makefile manually.</dd>
</dl> <h2>CSS CLASSNAMES</h2>
<p>The table below shows the names of CSS classes that will be included in the HTML tags as attributes. You can specify the CSS style properties in the <i>CSSfile</i> for these classes:</p>

<table> <tr> <td><b>HTML tag</b></td> <td><b>Class</b></td> <td><b>Style applies to</b></td> </tr> <tr> <td>body </td> <td></td> <td>the body of the HTML page </td> </tr> <tr> <td>h1 </td> <td>titlehead </td> <td>the title at the top of the HTML page specified as an argument to the <i>Name</i> environment </td> </tr> <tr> <td>h4 </td> <td>authorhead </td> <td>the author at the top of the HTML page specified as an argument to the <i>Name</i> environment </td> </tr> <tr> <td>h4 </td> <td>datehead </td> <td>the date at the top of the HTML page </td> </tr> <tr> <td>h4 </td> <td>versionhead </td> <td>the man page version at the top of the HTML page specified as an argument to the <i>setVersion</i> macro </td> </tr> <tr> <td>h2 </td> <td>sectionname </td> <td>a section title specified as an argument to the <i>section</i> macro </td> </tr> <tr> <td>h4 </td> <td>subsectionname </td> <td>a subsection title specified as an argument to the <i>subsection</i> macro </td> </tr> <tr> <td>h5 </td> <td>subsubsectionname </td> <td>a subsubsection title specified as an argument to the <i>subsubsection</i> macro </td> </tr> <tr> <td>font </td> <td>progname </td> <td>a program name specified as an argument to the <i>Prog</i> macro </td> </tr> <tr> <td>font </td> <td>filename </td> <td>a file name specified as an argument to the <i>File</i> macro </td> </tr> <tr> <td>font </td> <td>commandname </td> <td>a command name specified as an argument to the <i>Cmd</i> macro </td> </tr> <tr> <td>font </td> <td>textstyle </td> <td>all text that is not an argument to some LaTeX or latex2man macro </td> </tr> <tr> <td>font </td> <td>optstyle </td> <td>a name of an option specified as an argument to the <i>Opt</i>, <i>oOpt</i>, <i>OptArg</i>, <i>oOptArg</i> or <i>oOptoArg</i> macros </td> </tr> <tr> <td>font </td> <td>argstyle </td> <td>a name of an argument specified as an argument to the <i>Arg</i>, <i>oArg</i>, <i>OptArg</i>, <i>oOptArg</i> or <i>oOptoArg</i> macros </td> </tr> <tr> <td>a, font </td> <td>urlstyle </td> <td>a URL specified as an argument to the <i>URL</i> macro </td> </tr> <tr> <td>a, font </td> <td>urlstyle.link </td> <td>subclass of urlstyle class </td> </tr> <tr> <td>a, font </td> <td>urlstyle.visited </td> <td>subclass of urlstyle class </td> </tr> <tr> <td>a, font </td> <td>urlstyle.hover </td> <td>subclass of urlstyle class </td> </tr> <tr> <td>a, font </td> <td>emailstyle </td> <td>an email specified as an argument to the <i>Email</i> macro </td> </tr> <tr> <td>a, font </td> <td>emailstyle.link </td> <td>subclass of emailstyle class </td> </tr> <tr> <td>a, font </td> <td>emailstyle.visited </td> <td>subclass of emailstyle class </td> </tr> <tr> <td>a, font </td> <td>emailstyle.hover </td> <td>subclass of emailstyle class </td> </tr> <tr> <td>table </td> <td>tablestyle </td> <td>a table specified as a <i>Table</i> environment </td> </tr> <tr> <td>tr </td> <td>rowstyle </td> <td>a row of a table specified as a <i>Table</i> environment </td> </tr> <tr> <td>td </td> <td>cellstyle </td> <td>a cell of a table specified as a <i>Table</i> environment </td> </tr>
</table> <h2>SOME BUG FIX TESTS</h2>
<dl> 
<dt>Leading . and '</dt> 
<dd>Now leading . and ' in generation troff output should work propperly, since a \&amp; is added. Therfore the \Dot macro has been deleted. <br/> Thanks to <b>Frank.Schilder@Mathematik.Tu-Ilmenau.De</b>. <br/> Testcase 1:</dd>
</dl> <dl> 
<dt>'\n'</dt> 
<dd>...</dd>
</dl> <p>Testcase 2: <br/> .foobar Testcase 3: <br/> ...</p>
<p>abc ... abc . efg ' 123</p> <dl> 
<dt>%in verbatim</dt> 
<dd>A % in a \verb and verbatim-environment was not emitted correctly. Thanks to Aleksey Nogin <b>nogin@cs.caltech.edu</b> for the bug report and bug fix.</dd>
</dl>
<p>% abc</p>

<pre>   % abc %
</pre>
<p>but ignore comments following this:</p> <h2>REQUIREMENTS</h2>
<dl> 
<dt>Perl</dt> 
<dd>latex2man requires Perl version &gt;= 5.0004_03.</dd> 
<dt>Make</dt> 
<dd>If you want to install the system with the distributed Makefile, you need GNU-make. If you don't have it, you should execute the steps shown in the Makefile manually.</dd> 
<dt>LaTeX LaTeX2e is required.</dt> 

</dl> <h2>CHANGES</h2>
<p>Please check the file <b>latex2man-CHANGES</b> for the list of changes and acknowledgment to people contributing bugfixes or enhancements.</p> <h2>VERSION</h2>
<p>Version: 1.30 of 2026/01/16.</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright</dt> 
<dd>(C)1998, Dr. Jürgen Vollmer, Am Rennbuckel 21, D-76185 Karlsruhe, Germany, <br/> <b>Juergen.Vollmer@informatik-vollmer.de</b></dd>
</dl>
<p>The most recent version of Latex2man may be found on my homepage <br/> <b>http://www.informatik-vollmer.de/software/latex2man.html</b>.</p>
<dl> 
<dt>License</dt> 
<dd>This program can be redistributed and/or modified under the terms of the LaTeX Project Public License Distributed from CTAN archives in directory macros/latex/base/lppl.txt; either version 1 of the License, or any later version.</dd> 
<dt>Misc</dt> 
<dd>If you find this software useful, please send me a postcard from the place where you are living.</dd>
</dl> <h2>AUTHOR</h2>
<p>Dr. Jürgen Vollmer <br/> Am Rennbuckel 21 <br/> D-76185 Karlsruhe <br/> Email: <b>Juergen.Vollmer@informatik-vollmer.de</b> <br/> WWW: <b>http://www.informatik-vollmer.de</b>.</p>
