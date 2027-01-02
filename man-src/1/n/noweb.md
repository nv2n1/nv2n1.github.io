---
title: "noweb(1)"
name: "noweb"
section: "1"
letter: "n"
url: "/docs/linux/man/1-noweb/"
description: "noweb – a simple literate-programming tool"
---

<p>noweb – a simple literate-programming tool</p> <h2>SYNOPSIS</h2>
<pre><code>noweb [-t] [-o] [-Lformat] [-markup parser] [file] ...</code></pre><h2>DESCRIPTION</h2>
<p><i>Noweb</i> is a literate-programming tool like <i>FunnelWEB</i> or <i>nuweb</i>, only simpler. A <i>noweb</i> file contains program source code interleaved with documentation. When <i>noweb</i> is invoked, it writes the program source code to the output files mentioned in the noweb file, and it writes a <i>TeX</i> file for typeset documentation.</p>
<p>The <i>noweb</i>(1) command is for people who don't like reading man pages or who are switching from <i>nuweb</i>. To get the most out of <i>noweb</i>, use <i>notangle</i>(1) and <i>noweave</i>(1) instead.</p> <h2>FORMAT OF NOWEB FILES</h2>
<p>A <i>noweb</i> file is a sequence of <i>chunks</i>, which may appear in any order. A chunk may contain code or documentation. Documentation chunks begin with a line that starts with an at sign (@) followed by a space or newline. They have no names. Code chunks begin with <br/> &lt;&lt;<i>chunk name</i>&gt;&gt;= <br/> on a line by itself. The double left angle bracket (&lt;&lt;) must be in the first column. Chunks are terminated by the beginning of another chunk, or by end of file. If the first line in the file does not mark the beginning of a chunk, it is assumed to be the first line of a documentation chunk.</p>
<p>Documentation chunks contain text that is copied verbatim to the <i>TeX</i> file (except for quoted code). <i>noweb</i> works with <i>LaTeX</i>; the first documentation chunk must contain a <i>LaTeX</i> <b>\documentclass</b> command, it must contain <b>\usepackage{noweb}</b> in the preamble, and finally it must also contain a <i>LaTeX</i> <b>\begin{document}</b> command.</p>
<p>Code chunks contain program source code and references to other code chunks. Several code chunks may have the same name; <i>noweb</i> concatenates their definitions to produce a single chunk, just as other literate-programming tools do. <i>noweb</i> looks for chunks that are defined but not used in the source file. If the name of such a chunk contains no spaces, the chunk is an ``output file;'' <i>noweb</i> expands it and writes the result onto the file of the same name. A code-chunk definition is like a macro definition; it contains references to other chunks, which are themselves expanded, and so on. <i>noweb</i>'s output is readable; it preserves the indentation of expanded chunks with respect to the chunks in which they appear.</p>
<p>If a star (<b>*</b>) is appended to the name of an output file, <i>noweb</i> includes line-number information as specified by the <b>-L</b><i>format</i> option (or for C if no <b>-L</b><i>format</i> option is given). The name itself may not contain shell metacharacters.</p>
<p>Code may be quoted within documentation chunks by placing double square brackets (<b>[[</b><i>...</i><b>]]</b>) around it. These double square brackets are used to give the code special typographic treatment in the <i>TeX</i> file. If quoted code ends with three or more square brackets, <i>noweb</i> chooses the rightmost pair, so that, for example, <b>[[a[i]]]</b> is parsed correctly.</p>
<p>In code, noweb treats unpaired double left or right angle brackets as literal <b>&lt;&lt;</b> and <b>&gt;&gt;</b>. To force any such brackets, even paired brackets or brackets in documentation, to be treated as literal, use a preceding at sign (e.g. <b>@&lt;&lt;</b>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>Suppress generation of a <i>TeX</i> file.</dd> 
<dt><b>-o</b></dt> 
<dd>Suppress generation of output files.</dd> 
<dt><b>-L<i>format</i></b></dt> 
<dd>Use <i>format</i> to format line-number information for starred output files. (If the option is omitted, a format suitable for C is used.) <i>format</i> is as defined by <i>notangle</i>(1);</dd> 
<dt><b>-markup <i>parser</i></b></dt> 
<dd>Use <i>parser</i> to parse the input file. Enables use of noweb tools on files in other formats; for example, the <b>numarkup</b> parser understands <i>nuweb</i>(1) format. See <i>nowebfilters</i>(7) for more information. For experts only.</dd>
</dl> <h2>BUGS</h2>
<p>Ignoring unused chunks whose names contain spaces sometimes causes problems, especially in the case when a chunk has multiple definitions and one is misspelled; the misspelled definition will be silently ignored. <i>noroots</i>(1) can be used as a sanity checker to catch this sort of mistake.</p>
<p><i>noweb</i> is intended for users who don't want the power or the complexity of command-line options. More sophisticated users should avoid <i>noweb</i> and use <i>noweave</i> and <i>notangle</i> instead. If the design were better, we could all use the same commands.</p>
<p><i>noweb</i> requires the new version of <i>awk</i>. DEC <i>nawk</i> has a bug in that that causes problems with braces in <i>TeX</i> output. GNU <i>gawk</i> is reported to work.</p>
<p>The default <i>LaTeX</i> pagestyles don't set the width of the boxes containing headers and footers. Since <i>noweb</i> code paragraphs are extra wide, this <i>LaTeX</i> bug sometimes results in extra-wide headers and footers. The remedy is to redefine the relevant <b>ps@*</b> commands; <b>ps@noweb</b> in <b>noweb.sty</b> can be used as an example.</p> <h2>SEE ALSO</h2>
<p><i>notangle</i>(1), <i>noweave</i>(1), <i>noroots</i>(1), <i>nountangle</i>(1), <i>nowebstyle</i>(7), <i>nowebfilters</i>(7), <i>nuweb2noweb</i>(1) <br/> Norman Ramsey, <i>Literate programming simplified, IEEE Software</i> 11(5):97-105, September 1994.</p> <h2>VERSION</h2>
<p>This man page is from <i>noweb</i> version 2.12.</p> <h2>AUTHOR</h2>
<p>Norman Ramsey, Tufts University. Internet address <b>Norman.Ramsey@tufts.edu</b>. <br/> Noweb home page at <b>http://www.cs.tufts.edu/~nr/noweb</b>.</p>
