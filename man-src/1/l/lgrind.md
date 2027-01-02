---
title: "lgrind(1)"
name: "lgrind"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lgrind/"
description: "lgrind – grind nice program listings using LaTeX"
---

<p>lgrind – grind nice program listings using LaTeX</p> <h2>NOTE</h2>
<p>This man page is not yet much outdated, but might be soon except somebody asks me to work on it. Consider the LaTeX docs the real docs.</p> <h2>SYNOPSIS</h2>
<pre><code>lgrind [ -e ] [ -i ] [ - ] [ -n ] [ -c ] [ -t &lt;width&gt; ] [ -h &lt;header&gt; ] [ -d &lt;description file&gt; ] [ -l&lt;language&gt; ] [ -s ] &lt;name&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>LGrind formats program sources in a nice style using <a href="/docs/linux/man/1-latex/">LaTeX</a>(1). Comments are placed in roman, keywords in bold face, variables in italics, and strings in typewriter font. Source file line numbers appear in the right margin (every 10 lines).</p>
<p>LGrind processes its input file(s) and writes the result to standard output. This output can be saved for later editing, inclusion in a larger document, etc.</p>
<p>The options are:</p>
<dl> 
<dt><b>-e</b></dt> 
<dd>process a LaTeX file for embedded code.</dd> 
<dt><b>-i</b></dt> 
<dd>process source code file for inclusion in a LaTeX document.</dd> 
<dt><b>-</b></dt> 
<dd>take input from standard input.</dd> 
<dt><b>-n</b></dt> 
<dd>don't boldface keywords.</dd> 
<dt><b>-c</b></dt> 
<dd>don't treat @, etc. specially in comments.</dd> 
<dt><b>-t</b></dt> 
<dd>change tab width (default 8).</dd> 
<dt><b>-h</b></dt> 
<dd>specifies text to go into the header.</dd> 
<dt><b>-d</b></dt> 
<dd>specifies the language definitions file (default is <b>/usr/lib/texmf/tex/latex/lgrind/lgrindef</b>).</dd> 
<dt><b>-d!</b></dt> 
<dd>same as above, but write patched executable.</dd> 
<dt><b>-l</b></dt> 
<dd>specifies the language to use.</dd> 
<dt><b>-s</b></dt> 
<dd>shows a list of currently known languages.</dd>
</dl>
<p>If LGrind is called without parameters, a help screen will be shown. If neither <b>-e</b> nor <b>-i</b> are specified, a complete LaTeX file is produced. When no language is specified, LGrind tries to find out the language used itself; C is used when this fails.</p> <h2>USAGE</h2>
<p>For example, to include a C file named <b>foo.c</b> into your LaTeX document, first give the command:</p>
<dl> 
<dt> lgrind -i -lc foo.c &gt; foo.tex<b></b></dt> 

</dl>
<p>This will generate foo.tex<b>, which will have the</b> <b>pretty-printed version of foo.c</b> with a lot of LaTeX commands.</p>
<p>Then include lgrind.sty<b> as you include any other style,</b> <b>namely with the \usepackage{lgrind}</b> line at the beginning of your LaTeX document. Having done this, within the document you can include foo.tex<b> using one of the</b> <b>following commands:</b></p>
<dl> 
<dt>\lgrindfile{foo.tex}<b></b></dt> 
<dd>which will simply include the file at that point of text, and will draw horizontal lines before and after the listing.</dd> 
<dt>\lagrind[htbp]{foo.tex}{caption}{label}<b></b></dt> 
<dd>which will put the listing also within a figure environment, using the float options, caption and label you gave.</dd>
</dl>
<p>To produce a standalone LaTeX file from, say, a Yacc file:</p>
<dl> 
<dt> lgrind -ly bary.y &gt; bary.tex<b></b></dt> 
<dd>This uses Piet van Oostrum's fancyhdr.sty<b> to make the</b> <b>headers and footers.</b></dd>
</dl>
<p>For a more detailed explanation of these commands, refer to /usr/TeX/texmf/doc/latex/lgrind.dvi<b>.</b></p> <h2>EMBEDDED PROGRAMS WITHIN A LaTeX FILE</h2>
<p>(From Jerry Leichter's notes.)</p>
<p>Within the text of your LaTeX file, you mark groups of lines as either text- or display-style program code:</p>
<p>Text style:</p>
<table> <tr> </tr> <tr> <td></td> <td>The expression</td> </tr> <tr> <td></td> <td>%(</td> </tr> <tr> <td></td> <td>a + 3</td> </tr> <tr> <td></td> <td>%)</td> </tr> <tr> <td></td> <td>produces 10.</td> </tr>
</table><p>prints something like: &quot;The expression <i>a</i> + 3 produces 10.&quot; (with &quot;a + 3&quot; set as a program.)</p><p>The same effect can be achieved with inline @'s.</p>
<table> <tr> <td></td> <td>The expression @a + 3@ produces 10.</td> </tr>
</table>
<p>Display style:</p>
<table> <tr> <td></td> <td>The statement</td> </tr> <tr> <td></td> <td>%[</td> </tr> <tr> <td></td> <td>a += 3;</td> </tr> <tr> <td></td> <td>%]</td> </tr> <tr> <td></td> <td>is an example of an incrementing operator.</td> </tr>
</table><p>prints something like:</p><table> <tr> <td></td> <td>The statement</td> </tr> <tr> <td></td> <td> a += 3;</td> </tr> <tr> <td></td> <td>is an example of an incrementing operator.</td> </tr>
</table>
<p>Important rules:</p>
<dl> 
 
<dd>% and the following character must be the first two characters on the line to be recognized.</dd> 
 
<dd>Put <i>nothing</i> on the line after the % and the key character. If you do that, LGrind will provide a default environment that will produce an \hbox for %( )%, and a \vbox for %[ - %]. If you put stuff on the line, LGrind assumes you want to control the format completely. Doing this requires understanding <i>exactly</i> what the code LGrind produces is doing. (Sometimes I'm not sure I do!)</dd> 
 
<dd>%)<i> and %]</i> are, if I remember right, simply ignored outside of a code group, but any extra %(<i> or %[</i> produces a warning, so a missing %)<i> or %]</i> is usually caught.</dd>
</dl>
<p>You can insert your own code by using a line starting with %=<i> in</i> <i>the program text. Whatever you enter after that is left in the</i> <i>output, exactly as you typed it. It will be executed in a strange</i> <i>environment, so doing anything fancy is very tricky. A macro, \Line</i>, is provided to help you do simple things. For example,</p>
<table> <tr> <td>%[</td> </tr> <tr> <td>%=\Line{________\vdots}</td> </tr> <tr> <td> a = 1;</td> </tr> <tr> <td>%]</td> </tr>
</table><p>produces:</p><table> <tr> <td> .</td> </tr> <tr> <td> .</td> </tr> <tr> <td> .</td> </tr> <tr> <td> a = 1;</td> </tr>
</table>
<p>(Within the program text, _ is active and expands to a fixed-width space. A whole bunch of macros are also defined. If you understand how LGrind sets lines up, you can replace the 8 _'s with a call to \Tab — but I'll let you hang yourself on that one.)</p>
<p>The output of LGrind always contains exactly one output line for each input line. Hence, you can look up line numbers in TeX error messages in your original file, rather than in the lgrind'ed (lground?) file. (Of course, if the problem is in the LGrind output....)</p>
<p>Many things are controllable by re-defining various macros. You can change what fonts LGrind will use for various kinds of things, how much it indents the output, whether it adds line numbers, and if so at what interval it prints them and whether it sticks them on the left or right, and so on. This stuff is all described in lgrind.dvi, though probably not very well. The default settings produce output that looks reasonable to me, though I can't say I'm ecstatic about it. Doing a <i>really</i> good job would require defining some special fonts.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/bin/lgrind<i></i></dt> 
<dd>Executable</dd> 
<dt>/usr/share/doc/lgrind/lgrind.dvi.gz<i></i></dt> 
<dd>Documentation</dd> 
<dt>/usr/share/texmf/tex/latex/lgrind/lgrind.sty<i></i></dt> 
<dd>LaTeX style file</dd> 
<dt>/usr/share/texmf/tex/latex/lgrind/lgrindef<i></i></dt> 
<dd>Language descriptions</dd>
</dl> <h2>AUTHORS</h2>
<p>Van Jacobson, Lawrence Berkeley Laboratory (based on &quot;vgrind&quot; by Dave Presotto &amp; William Joy of UC Berkeley), wrote it for TeX.</p>
<p>Jerry Leichter of Yale University modified it for LaTeX.</p>
<p>George V. Reilly of Brown University changed the name to lgrind, fixed up the man page, and added the program-text-within-comments and @-within-LaTeX features.</p>
<p>Michael Piefel of Humboldt-University Berlin adapted it to LaTeX2e and wrote decent documentation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), <b>vgrind</b>(1), <b>lgrindef</b>(5)</p>
