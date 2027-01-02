---
title: "nountangle(1)"
name: "nountangle"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nountangle/"
description: "notangle, noweave, nountangle – noweb, a literate-programming tool"
---

<p>notangle, noweave, nountangle – noweb, a literate-programming tool</p> <h2>SYNOPSIS</h2>
<pre><code>notangle [-Rrootname ...] [-filter command] [-L[format]] [file] ...
nountangle [-ml|-m3|-c|-c++|-awk|-tex|-f77|-f90|-lisp|-matlab] [-Rrootname ...] [-filter command] [-wwidth] [file] ...
noweave [options] [file] ...</code></pre><h2>DESCRIPTION</h2>
<p><i>Noweb</i> is a literate-programming tool like Knuth's <i>WEB,</i> only simpler. A <i>noweb</i> file contains program source code interleaved with documentation. When <i>notangle</i> is given a <i>noweb</i> file, it writes the program on standard output. When <i>noweave</i> is given a <i>noweb</i> file, it reads the <i>noweb</i> source and produces, on standard output, <i>LaTeX</i>, <i>TeX</i>, <i>troff</i>, or <i>HTML</i> source for typeset documentation. <i>nountangle</i> converts a literate program into an ordinary program by turning interleaved documentation into comments. The file name `-' refers to standard input.</p> <h2>FORMAT OF NOWEB FILES</h2>
<p>A <i>noweb</i> file is a sequence of <i>chunks</i>, which may appear in any order. A chunk may contain code or documentation. Documentation chunks begin with a line that starts with an at sign (@) followed by a space or newline. They have no names. Code chunks begin with <br/> &lt;&lt;<i>chunk name</i>&gt;&gt;= <br/> on a line by itself. The double left angle bracket (&lt;&lt;) must be in the first column. Chunks are terminated by the beginning of another chunk, or by end of file. If the first line in the file does not mark the beginning of a chunk, it is assumed to be the first line of a documentation chunk.</p>
<p>Documentation chunks contain text that is ignored by <i>notangle</i> and copied verbatim to standard output by <i>noweave</i> (except for quoted code). <i>noweave</i> can work with <i>LaTeX</i>, plain <i>TeX</i>, <i>troff</i> or <i>HTML</i>. With plain <i>TeX</i>, it inserts a reference to a <i>TeX</i> macro package, <i>nwmac</i>, which defines commands like <b>\chapter</b> and <b>\section.</b></p>
<p>Code chunks contain program source code and references to other code chunks. Several code chunks may have the same name; <i>notangle</i> concatenates their definitions to produce a single chunk, just as does <i><a href="/docs/linux/man/1-tangle/">tangle</a></i>(1). Code chunk definitions are like macro definitions; <i>notangle</i> extracts a program by expanding one chunk (by default, the chunk named <b>&lt;&lt;</b>*<b>&gt;&gt;</b>). The definition of that chunk contains references to other chunks, which are themselves expanded, and so on. <i>notangle</i>'s output is readable; it preserves the indentation of expanded chunks with respect to the chunks in which they appear.</p>
<p>Code may be quoted within documentation chunks by placing double square brackets (<b>[[</b><i>...</i><b>]]</b>) around it. These double square brackets are ignored by <i>notangle,</i> but they may be used by <i>noweave</i> to give the code special typographic treatment, e.g., hypertext links. If quoted code ends with three or more square brackets, <i>noweave</i> chooses the rightmost pair, so that, for example, <b>[[a[i]]]</b> is parsed correctly. The names of code chunks may appear within quoted code unless that quoted code is itself part of the name of a code chunk.</p>
<p>In code, noweb treats unpaired double left or right angle brackets as literal <b>&lt;&lt;</b> and <b>&gt;&gt;</b>. To force any such brackets, even paired brackets or brackets in documentation, to be treated as literal, use a preceding at sign (e.g. <b>@&lt;&lt;</b>).</p>
<p>Some programming or formatting languages may require a single <b>@</b> sign in the first column. Noweb users may achieve this effect by putting a doubled <b>@@</b> in the first column; in this position only, it stands for a single <b>@</b> sign.</p> <h2>TANGLING</h2>
<p><i>notangle</i> and <i>nountangle</i> accept the same set of options, although some options have effects only on one or the other. The options are:</p>
<dl> 
<dt><b>-R<i>name</i></b></dt> 
<dd>Expand the <b>&lt;&lt;</b><i>name</i><b>&gt;&gt;</b> code chunk. The <b>-R</b> option can be repeated, in which case each chunk is written to the output. If no <b>-R</b> option is given, expand the chunk named <b>&lt;&lt;</b>*<b>&gt;&gt;</b>.</dd> 
<dt><b>-L<i>format</i></b></dt> 
<dd>Emit line number indications at chunk boundaries. A line number indication identifies the source of the line that follows it. In <i>format</i>, <b>%F</b> indicates the name of the source file, <b>%L</b> indicates the line number of the source file, <b>%N</b> indicates a newline, and <b>%%</b> indicates a percent sign. A sign and digit may be inserted between the percent sign and the `<b>L</b>', in which case the line number will be adjusted by that amount. If <i>format</i> is omitted, the default format is that accepted by the C preprocessor: `<b>#line %L &quot;%F&quot;%N</b>'. When using the <b>-L</b><i>format</i> option, <i>notangle</i> ensures that all text appears in the same column in input and output. <i>nountangle</i> ignores this option.</dd>
<dd>Common format strings include: <pre>   C	<b>-L'#line %L &quot;%F&quot;%N'</b>
   Sun FORTRAN	<b>-L'\# %L &quot;%F&quot;%N'</b>
   Icon	<b>-L'#line %-1L &quot;%F&quot;%N'</b>
   Modula-3	<b>-L'&lt;*LINE %L &quot;%F&quot; *&gt;%N'</b>
   SML/NJ	<b>-L'(*#line %L &quot;%F&quot;*)'</b></pre> </dd> 
 
<dd>To solve the converse problem, that is, to get noweb to do something sensible with <b>#line</b> in its input, see the <b>sharpline</b> filter in the examples directory.</dd></dl>
<dl> 
<dt><b>-t<i>k</i></b></dt> 
<dd>Copy tabs untouched from input to output, and use tabs for indentation, assuming stops every <i>k</i> columns. By default, tabs are expanded to spaces with stops every 8 columns.</dd> 
<dt><b>-filter <i>cmd</i></b></dt> 
<dd>Filter the <i>noweb</i> source through <i>cmd</i> after converting it to tool form and before tangling. <i>notangle</i> looks for <i>cmd</i> first on the user's <b>PATH</b>, then in <b>/usr/lib/noweb</b>. Such filters can be used to add features to <i>notangle</i>; for an example see <b>/usr/lib/noweb/emptydefn</b>. For experts only.</dd> 
<dt><b>-markup <i>parser</i></b></dt> 
<dd>Use <i>parser</i> to parse the input file. Enables use of noweb tools on files in other formats; for example, the <b>numarkup</b> parser understands <i>nuweb</i>(1) format. See <i>nowebfilters</i>(7) for more information. For experts only.</dd> 
<dt><b>-awk | -c | -icn | -icon | -ml | -m3 | -pascal | -f77 | -f90 | -tex</b></dt> 
<dd>When <i>nountangle</i> transforms documentation chunks into comments, use the comment format of the language named. <b>-c</b> is the default. <i>notangle</i> ignores these options.</dd> 
<dt><b>-w<i>n</i></b></dt> 
<dd>When <i>nountangle</i> transforms documentation chunks into comments, create comments on lines of width <i>n</i>. <i>notangle</i> ignores this option.</dd>
</dl> <h2>WEAVING</h2>
<p>Output from <i>noweave</i> can be used in <i>TeX</i> documents that <b>\input nwmac,</b> in <i>LaTeX</i> documents that use the <b>noweb</b> package (see <i>nowebstyle(1)</i>), and in <i>HTML</i> documents to be browsed with <i>Mosaic(1).</i> <i>Noweave</i> treats code chunks somewhat like <i>LaTeX list environments.</i> If the ``<b>@ </b>'' that terminates a code chunk is followed immediately by text, that text follows the code chunk without a paragraph break. If the rest of the line is blank, <i>noweave</i> puts <i>TeX</i> into ``vertical mode,'' and later text starts a fresh, indented paragraph.</p>
<p>No page breaks occur in the middle of code chunks unless necessary to avoid an overfull vbox. The documentation chunk immediately preceding a code chunk appears on the same page as that code chunk unless doing so would violate the previous rule.</p>
<p><i>Noweave</i> inserts no extra newlines in its <i>TeX</i> output, so the line numbers given in <i>TeX</i> error messages are the same as those in the input file.</p>
<p><i>noweave</i> has options that dictate choice of formatter and that support different formatting idioms and tools. Basic options are described here; options related to index and cross-reference information are described in the INDEXING AND CROSS-REFERENCE section.</p>
<dl> 
<dt><b>-latex</b></dt> 
<dd>Emit LaTeX, including wrapper in <b>article</b> style with the <b>noweb</b> package and page style. (Default)</dd> 
<dt><b>-tex</b></dt> 
<dd>Emit plain TeX, including wrapper with <b>nwmac</b> macros.</dd> 
<dt><b>-html</b></dt> 
<dd>Emit HTML, using HTML wrapper. The output is uninteresting without <b>-index</b> or <b>-x</b>. The tags <b>&lt;nowebchunks&gt;</b> and <b>&lt;nowebindex&gt;</b>, on lines by themselves, produce a list of chunks and an index of identifiers, respectively. If these tags are not present, the list and index are placed at the end of the file.</dd> 
<dt><b>-latex+html</b></dt> 
<dd>Assume documentation chunks are LaTeX, but generate HTML for code chunks, suitably marked so conversion with <i><a href="/docs/linux/man/1-latex2html/">latex2html</a>(1)</i> yields reasonable output. A LaTeX wrapper is implied, but can be turned off with <b>-n</b>. <i>Use of this option is</i> <b>deprecated;</b> use <b>-html</b> with <b>-filter l2h</b> instead.</dd> 
<dt><b>-troff</b></dt> 
<dd>Emit <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) markup (with no wrapper). The result should be processed with <i>noroff</i>(1). Bug reports for <b>-troff</b> to Arnold Robbins <b>&lt;arnold@skeeve.com&gt;.</b></dd> 
<dt><b>-n</b></dt> 
<dd>Don't use any wrapper (header or trailer). This option is useful when <i>noweave</i>'s output will be a part of a larger document. See also <b>-delay.</b></dd> 
<dt><b>-filter <i>cmd</i></b></dt> 
<dd>Filters the <i>noweb</i> source through <i>cmd</i> after converting it to tool form and before converting to <i>TeX.</i> <i>noweave</i> looks for <i>cmd</i> first on the user's <b>PATH,</b> then in <b>/usr/lib/noweb.</b> Such filters can be used to add features to <i>noweave;</i> for an example, see <b>/usr/lib/noweb/noxref.krom.</b> <i>Noweave</i> supports up to four filters; one can get more by shell trickery, for example, <b>-filter &quot;icon.filter | noidx&quot;</b>. The <b>-autodefs</b>, <b>-x</b>, <b>-index</b>, and <b>-indexfrom</b> options are implemented as filters. Filters are executed with the shell's <b>eval</b> command, so <i>cmd</i> should be quoted accordingly.</dd> 
<dt><b>-markup <i>parser</i></b></dt> 
<dd>Use <i>parser</i> to parse the input file. Enables use of noweb tools on files in other formats; for example, the <b>numarkup</b> parser understands <i>nuweb</i>(1) format. See <i>nowebfilters</i>(7) for more information. For experts only.</dd> 
<dt><b>-option <i>opt</i></b></dt> 
<dd>Adds <b>\noweboptions{</b><i>opt</i><b>}</b> to the <i>LaTeX</i> header. See <i>nowebstyle(1)</i> for values of <i>opt.</i> Normally useful only with the <b>-latex</b> option, but <b>-option longxref</b> works black magic with <b>-html.</b></dd> 
<dt><b>-delay</b></dt> 
<dd>By default, <i>noweave</i> puts file-name and other information into the output before the first chunk of the program. <b>-delay</b> delays that information until after the first documentation chunk, making act a little bit like the <i>WEB</i> ``limbo.'' The option is typically used to enable a user to put a specialized <i>LaTeX</i> <b>\documentclass</b> command and other preamble material in the first documentation chunk (i.e., <i>before</i> the first @ sign). This option also forces trailing cross-referencing information to be emitted just before the final chunk, instead of at the end of the document; the final chunk is expected to contain <b>\end{document}.</b> The <b>-delay</b> option implies the <b>-n</b> option.</dd> 
<dt><b>-t<i>k</i></b></dt> 
<dd>Expand tabs with stops every <i>k</i> columns. (Default is to expand every 8 columns.)</dd> 
<dt><b>-t</b></dt> 
<dd>Copy tabs to the output.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the pipeline and RCS info on standard error.</dd>
</dl> <h2>INDEXING AND CROSS-REFERENCE</h2>
<p>When used with <i>LaTeX</i>, <i>troff</i>, or <i>HTML,</i> <i>noweave</i> can provide indexing and cross-reference information for chunks and for programming-language identifiers. Identifier definitions may be marked by hand using backticks (`); the <b>-filter btdefn</b> option recognizes these markings. For some languages, definitions may be found automatically using the <b>-autodefs</b> option. This section describes the indexing and cross-reference options; it might well be skipped on first reading.</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>For <i>LaTeX,</i> add a page number to each chunk name identifying the location of that chunk's definition, and emit cross-reference information relating definitions and uses. For <i>HTML,</i> create hypertext links between uses and definitions of chunks. When <b>noweave -x</b> is used with <i>LaTeX,</i> the control sequence <b> webchunks</b> expands to a sorted list of all code chunks.</dd> 
<dt><b>-index</b></dt> 
<dd>Build cross-reference information (or hypertext links) for defined identifiers. Definitions are those found in the input files by <b>-autodefs</b> <i>language</i> or by <b>-filter</b>btdefn. Requires <i>LaTeX</i> or <i>HTML.</i> <b>-index</b> implies <b>-x;</b> including both will generate strange-looking output. <i>noweave</i> does not generate cross-references to identifiers that appear in quoted code (<b>@[[</b>...<b>@]]</b>), but it does generate hypertext links. When <b>noweave -index</b> is used with <i>LaTeX,</i> the control sequence <b> webindex</b> expands to an index of identifiers.</dd> 
<dt><b>-indexfrom <i>index</i></b></dt> 
<dd>Like <b>-index,</b> but the identifiers to be indexed are taken from file <i>index</i>. See <i>noindex(1).</i></dd> 
<dt><b>-autodefs <i>lang</i></b></dt> 
<dd>Discover identifier definitions automatically. Code in chunks must be in language <i>lang</i>. Permissible <i>lang</i>s vary but may include <b>tex</b> or <b>icon.</b> Useless without <b>-index,</b> which it must precede.</dd> 
<dt><b>-showautodefs</b></dt> 
<dd>Show values of <i>lang</i> usable with <b>-autodefs</b>.</dd>
</dl> <h2>ERROR MESSAGES</h2>
<p>If <i>notangle</i> or <i>noweave</i> encounters a chunk name within documentation, it assumes that this indicates an error, usually misspelling ``&lt;&lt;name&gt;&gt;=''. Other error messages should be self-explanatory.</p>
<p>It is incorrect to refer to a chunk that is never defined, but it is OK for chunks to be defined and not used.</p> <h2>EXAMPLES</h2>
<p>If you have trouble digesting this man page, you're not alone. Here are a few examples to get you started. I'll assume you have a <b>foo.nw</b> file with a C program in chunk <b>&lt;&lt;foo.c&gt;&gt;</b> and a header file in chunk <b>&lt;&lt;foo.h&gt;&gt;</b>, and that your documentation is marked up using <i><a href="/docs/linux/man/1-latex/">latex</a>(1)</i>. I'll show you how to build things using the most common options.</p>
<p>To rebuild your C source, try</p>
<p><b>notangle -L -Rfoo.c foo.nw &gt; foo.c</b></p><p>To rebuild your header file, try</p><p><b>notangle -Rfoo.h foo.nw | cpif foo.h</b></p><p>There are two compromises here. Omitting <b>-L</b> keeps <b>#line</b> out of your header file, and using <b>cpif</b> prevents the command from rewriting <b>foo.h</b> unless the contents have changed. Thus, this is good code to put in a Makefile rule.</p><p>To build a printed document, run</p>
<p><b>noweave -autodefs c -index foo.nw &gt; foo.tex</b></p><p>If you have your own preamble, containing <b>\documentclass</b> and all, you will also need the <b>-delay</b> option.</p><p>To build a web page, run</p>
<p><b>noweave -filter l2h -autodefs c -index -html foo.nw | htmltoc &gt; foo.html</b></p><p>Have fun!</p><h2>FILES</h2>
<pre>/usr/lib/noweb/markup	markup preprocessor
/usr/lib/noweb/unmarkup	inverts markup
/usr/lib/noweb/nt	notangle proper
/usr/lib/noweb/finduses	find uses of identifiers for index
/usr/lib/noweb/noidx	generate index and cross-reference info
/usr/lib/noweb/toroff	back end to emit <i>troff</i>
/usr/lib/noweb/totex	back end to emit <i>TeX</i> or <i>LaTeX</i>
/usr/lib/noweb/tohtml	back end to emit HTML
/usr/share/texmf/tex/plain/misc/nwmac.tex	formatting <i>TeX</i> macros
/usr/share/texmf/tex/plain/misc/noweb.sty	use in <i>LaTeX</i> documents; see <i>nowebstyle(7)</i></pre> <h2>SEE ALSO</h2>
<p><i>cpif</i>(1), <i>nodefs</i>(1), <i>noroots</i>(1), <i>noweb</i>(1), <i>noindex</i>(1), <i>noroff</i>(1), <i>nowebstyle</i>(7), <i>nowebfilters</i>(7)</p> <h2>BUGS</h2>
<p><i>notangle</i> and <i>nountangle</i> fail if names used on the command line contain single quotes.</p>
<p>Ignoring unused chunks can cause problems; if a chunk has multiple definitions and one is misspelled, the misspelled definition is silently ignored. <i>noroots</i>(1) can be used to catch this mistake.</p>

<p>The <i>-L</i> option of <i>notangle</i> puts an implicit initial newline in the format string.</p>
<p>The default <i>LaTeX</i> pagestyles don't set the width of the boxes containing headers and footers. Since <i>noweb</i> code paragraphs are extra wide, this <i>LaTeX</i> bug sometimes results in extra-wide headers and footers. The remedy is to redefine the relevant <b>ps@*</b> commands; <b>ps@noweb</b> in <b>noweb.sty</b> can be used as an example.</p>
<p><i><a href="/docs/linux/man/1-latex2html/">latex2html</a></i>(1) mangles some source files.</p>
<p><i>noweave</i> has too many options, and this man page is too long.</p> <h2>VERSION</h2>
<p>This man page is from <i>noweb</i> version 2.12.</p> <h2>AUTHOR</h2>
<p>Norman Ramsey, Tufts University. Internet address <b>Norman.Ramsey@tufts.edu</b>. <br/> Noweb home page at <b>http://www.cs.tufts.edu/~nr/noweb</b>.</p>
