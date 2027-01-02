---
title: "nowebfilters(7)"
name: "nowebfilters"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nowebfilters/"
description: "nowebfilters – filters and parsers for use with noweb"
---

<p>nowebfilters – filters and parsers for use with noweb</p> <h2>SYNOPSIS</h2>
<pre><code>[noweave|notangle|noweb] [-filter filter|-markup parser] ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page documents the various filters and parsers that are supplied with <i>noweb</i>(1). A filter, which transforms the pipeline representation, is used with the <b>-filter</b> option. A parser, which reads a source file and emits the pipeline representation, is used with the <b>-markup</b> option. Not all filters and parsers are available at all installations.</p> <h2>FILTERS</h2>
<dl> 
<dt><b>autodefs.*</b></dt> 
<dd><i>noweave's</i> <b>-autodefs</b> and <b>-showautodefs</b> options use these filters, which automatically find defined identifiers. The <b>*</b> stands for the name of a programming language. (Icon installation only.)</dd> 
<dt><b>btdefn</b></dt> 
<dd>The <b>btdefn</b> filter uses Dave Hanson's convention to mark definitions. In code chunks, each defining instances of an identifier should be preceded by a single backtick character (ASCII 140). The <b>btdefn</b> filter removes these backticks from the code and converts them to definitions, thus: <b>`definition</b>. It, not <b>@ %def</b>, should be used with both <i>notangle</i>(1) and <i>noweave</i>(1), at least for programs written in C-like languages.</dd> 
<dt><b>disambiguate</b></dt> 
<dd>The <b>disambiguate</b> filter makes it possible to abbreviate chunk names using a trailing ellipsis (three periods), in the style of WEB and <i>nuweb</i>(1).</dd> 
<dt><b>docs2comments</b><i> options</i></dt> 
<dd>The <b>docs2comments</b> filter converts documentation chunks to comments in code chunks. Options include <b>-all</b>, which converts all documentation chunks into comments; <b>-one</b> converts only one documentation chunk preceding each code chunk. The <b>-w</b><i>k</i> option formats comments <i>k</i> columns wide.</dd>
<dd>Other options control the language and style of the comment. Languages available include <b>-awk</b>, <b>-c</b>, <b>-c++</b>, <b>-f77</b>, <b>-f90</b>, <b>-icn</b>, <b>-icon</b>, <b>-lisp</b>, <b>-m3</b>, <b>-ml</b>, <b>-ocamlweb</b>, <b>-pascal</b>, <b>-scm</b>, and <b>-tex</b>.</dd> 
 
<dd>Norman recommends using <b>notangle</b>(1) with <b>docstocomments</b> instead of <b>nountangle</b>(1). (Icon installation only.)</dd></dl>
<dl> 
<dt><b>elide <i>patterns</i></b></dt> 
<dd>The <b>elide</b> filter removes from the stream any code chunk matching any of the arguments. Each argument is a pattern in which <b>?</b> matches any single character and <b>* matches any sequence of characters.</b></dd> 
<dt><b>emptydefn</b></dt> 
<dd>The <b>emptydefn</b> filter makes an empty definition (<b>&lt;&lt;&gt;&gt;=</b>) an abbreviation for a continuation of the previous definition.</dd> 
<dt><b>l2h</b> [<b>-show-unknowns</b>] [<b>-html-quotes</b>]</dt> 
<dd>The <b>l2h</b> filter converts LaTeX to HTML in documentation chunks. If the <b>-show-unknowns</b> options is given, unrecognized LaTeX control sequences appear in bold in the output. If the <b>-html-quotes</b> option is given, <b>l2h</b> converts LaTeX double-quote ligatures into HTML 4 double-quote entities. <b>l2h</b> uses the LaTeX-generated .toc and .bbl files to help create table of contents and bibliography. (Icon installation only.)</dd> 
<dt><b>pipedocs<i> command</i></b></dt> 
<dd>The <b>pipedocs</b> filter runs each documentation chunk through an invocation of <i>command</i>, which may be any Unix command. The Noweb library includes the command <b>h2a</b>, which uses <i><a href="/docs/linux/man/1-lynx/">lynx</a></i>(1) to convert HTML to ASCII.</dd> 
<dt><b>xchunks</b><i> files</i></dt> 
<dd>The <b>xchunks</b> filter pulls in code chunks from an external source. The <i>files</i> argument lists one or more noweb files, which are used only for their definitions of code chunks. Empty chunk definitions in the main document are replaced with the external definitions of the same name. This filter makes it possible to include the same code chunks in multiple documents, or even the same code chunks multiple times in the same document. (Icon installation only.)</dd>
</dl> <h2>PARSERS</h2>
<p>A parser converts a source file to the noweb pipeline format, interpreting the ``markup'' in that file. By default, the tools use the standard noweb markup, but some installations may support nuweb markup as well. Parsers include</p>
<dl> 
<dt><b>markup</b></dt> 
<dd>Converts standard <i>noweb</i>(1) markup to pipeline format.</dd> 
<dt><b>numarkup</b></dt> 
<dd>Converts <i>nuweb</i>(1) markup to noweb pipeline format. It is not part of the standard installation, but it can be found in <i>noweb</i>'s <b>contrib/norman</b> directory.</dd>
</dl> <h2>FILES</h2>
<p>All filters and parsers are stored in <b>/usr/lib/noweb</b></p> <h2>BUGS</h2>
<p>It is possible to tell <b>l2h</b> about new control sequences by putting special TeX comments in one's documentation chunks, but there's no documentation. Use the source, Luke.</p>
<p><b>numarkup</b> loses information, e.g., about the proper treatment of tabs. It also doesn't compensate for <i>notangle</i>'s newline-removal heuristic, which means results on <i>nuweb</i> files may differ subtly from those produced by <i>nuweb.</i></p>
<p>Many filters are not available in installations that use Awk instead of Icon.</p> <h2>SEE ALSO</h2>
<p><i>noweave</i>(1), <i>notangle</i>(1), <i>noweb</i>(1) <br/> The <i>Noweb Hacker's Guide</i></p> <h2>VERSION</h2>
<p>This man page is from <i>noweb</i> version 2.12.</p> <h2>AUTHOR</h2>
<p>Norman Ramsey, Tufts University. Internet address <b>Norman.Ramsey@tufts.edu</b>. <br/> Noweb home page at <b>http://www.cs.tufts.edu/~nr/noweb</b>.</p>
