---

title: "purifyeps(1)"
name: "purifyeps"
section: "1"
letter: "p"
url: "/docs/linux/man/1-purifyeps/"
description: "purifyeps – make an Encapsulated PostScript file work with both dvips and pdflatex"
---

<p>purifyeps – make an Encapsulated PostScript file work with both dvips and pdflatex</p> <h2>SYNOPSIS</h2>
<p>purifyeps --help</p><p>purifyeps --version</p><p>purifyeps [--fontmap=.fmp file] [.eps input file [.eps output file]]</p><p>purifyeps --make-man[=filename] [--section=section]</p><p>purifyeps --make-ps-man[=filename] [--section=section]</p><h2>DESCRIPTION</h2>
<p>While <b>pdflatex</b> has a number of nice features, its primary shortcoming relative to standard <b>latex</b>+<b>dvips</b> is that it is unable to read ordinary Encapsulated PostScript (EPS) files, the most common graphics format in the LaTeX world. <b>pdflatex</b> can read only the following types of graphics files:</p>
<dl> 
<dt>PDF</dt> 
<dd>Most people who use <b>pdflatex</b> convert their documents to PDF using a utility such as <b>epstopdf</b>. This works well and preserves the vector nature of the original EPS. Unfortunately, <b>dvips</b> does not read PDF, so two versions of the graphic must be maintained if the document is to be processed with both <b>latex</b>+<b>dvips</b> and <b>pdflatex</b>.</dd> 
<dt>PNG</dt> 
<dd>PNG is a bitmap format and therefore scales poorly. Also, <b>dvips</b> does not read PNG, so two versions of the graphic must be maintained if the document is to be processed with both <b>latex</b>+<b>dvips</b> and <b>pdflatex</b>.</dd> 
<dt>JPEG</dt> 
<dd>JPEG is a bitmap format and therefore scales poorly. Also, <b>dvips</b> does not read JPEG, so two versions of the graphic must be maintained if the document is to be processed with both <b>latex</b>+<b>dvips</b> and <b>pdflatex</b>.</dd> 
<dt>MPS</dt> 
<dd>This is probably the least-used <b>pdflatex</b>-compatible graphics format. MPS is actually a stylized version of EPS that MetaPost outputs. Like PDF, MPS is a vector format and remains as such when imported into a <b>pdflatex</b> document. Also like PDF, <b>dvips</b> does not read MPS, so two versions of the graphic must be maintained if the document is to be processed with both <b>latex</b>+<b>dvips</b> and <b>pdflatex</b>.</dd>
</dl>
<p>The insight behind <b>purifyeps</b> is that there are only a few, small differences between MPS and EPS and that a file can be converted into a format that matches both the MPS and EPS specifications simultaneously. <b>purifyeps</b> inputs an EPS file, uses <b>pstoedit</b>'s &quot;mpost&quot; filter to convert the file to MetaPost (<i>.mp</i>), runs <b>mpost</b> on the file to convert it to MPS, and finally performs some touchups on the result to convert the file back to EPS, while preserving its ability to be parsed by <b>pdflatex</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display &quot;Usage&quot; and &quot;Options&quot; from the <b>purifyeps</b> documentation.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display the <b>purifyeps</b> version number, copyright, and license.</dd> 
<dt><b>--fontmap</b>=<i>.fmp file</i></dt> 
<dd>Specify the name of a file that tells <b>purifyeps</b> how to map from TeX font names to PostScript font names. [Default: <i>mpost.fmp</i>]</dd> 
<dt><b>--make-man</b> [=<i>filename</i>]] [<b>--section</b>=<i>section</i>]</dt> 
<dd>Automatically create a Unix man page for <b>purifyeps</b>. <i>section</i> specifies the section [default: 1 (User Commands)]. <i>filename</i> defaults to <i>purifyeps.1</i> or an analogous filename if <i>section</i> is specified.</dd> 
<dt><b>--make-ps-man</b> [=<i>filename</i>]] [<b>--section</b>=<i>section</i>]</dt> 
<dd>Automatically create a PostScript version of the <b>purifyeps</b> documentation. The documentation is formatted like a Unix man page. <i>section</i> specifies the section [default: 1 (User Commands)]. <i>filename</i> defaults to <i>purifyeps.ps</i>.</dd>
</dl>
<p>In normal operation (i.e., when not run with &quot;--help&quot;, &quot;--make-man&quot;, or &quot;--make-ps-man&quot;), <b>purifyeps</b> takes the name of an input file and output file. The same filename can safely be used for both files. If the output filename is omitted, output will go to the standard output device. If the input filename is omitted, <b>purifyeps</b> will read from the standard input device.</p> <h2>EXAMPLES</h2>
<p>Create a PostScript version of the <b>purifyeps</b> documentation, but call it <i>happydoc.ps</i> instead of the default, <i>purifyeps.ps</i>:</p>

<pre>    purifyeps --make-ps-man=happydoc.ps
</pre>
<p>Create a Unix man page for <b>purifyeps</b> (in the usual roff format), but indicate that it belongs in section &quot;LOCAL&quot; instead of the default of section 1:</p>

<pre>    purifyeps --make-man --section=LOCAL
</pre>
<p>Purify <i>sample.eps</i> (<i>mpost.fmp</i> is in the current directory):</p>

<pre>    purifyeps sample.eps sample.eps
</pre>
<p>Purify <i>sample.eps</i> (<i>mpost.fmp</i> is in a different location):</p>

<pre>    purifyeps --fontmap=/usr/share/pstoedit/mpost.fmp sample.eps sample.eps
</pre>
<p>Rename the purified version while purifying:</p>

<pre>    purifyeps sample.eps sample-pure.eps
</pre>
<p>Do the same, but in a Unix pipeline:</p>

<pre>    cat sample.eps | purifyeps &gt; sample-pure.eps
</pre>
<p>When you run <b>purifyeps</b>, you should see the output from both <b>pstoedit</b> and <b>mpost</b>, followed by a success message from <b>purifyeps</b>:</p>

<pre>    % cat sample.eps | purifyeps &gt; sample-pure.eps
    pstoedit: version 3.30 / DLL interface 107 (build Mar 14 2002) :
    Copyright (C) 1993 - 2001 Wolfgang Glunz
    Interpreter finished. Return status 0
    This is MetaPost, Version 0.641 (Web2C 7.3.1)
    (/tmp/purifyeps-jdeGPkh9.mp [1] )
    1 output file written: purifyeps-jdeGPkh9.1
    Transcript written on purifyeps-jdeGPkh9.log.
    File seems to have been purified successfully.
</pre> <h2>FILES</h2>
<dl> 
<dt><i>mpost.fmp</i></dt> 
<dd>File containing mappings between TeX and PostScript font names. See &quot;NOTES&quot; for a description of this file's contents.</dd>
</dl> <h2>BUGS</h2>
<p>Error reporting could definitely stand to be improved. Error messages produced by <b>pstoedit</b> and <b>mpost</b> are sometimes silently ignored. Also, errors sometimes cause <b>purifyeps</b> to leave temporary files (<i>purifyeps-</i><i>#####</i>) lying around.</p>
<p><b>purifyeps</b> is subject to all of the limitations that affect <b>pstoedit</b> and especially the &quot;mpost&quot; backend to <b>pstoedit</b>. As a result, <b>purifyeps</b> ignores certain PostScript constructs, such as nonuniformly scaled text.</p> <h2>NOTES</h2>
<p><b>purifyeps</b> needs a file that tells it how to map from TeX font names to PostScript font names. This file must contain two, space-separated columns. The first lists a PostScript font name, and the second lists the TeX equivalent. Blank lines and lines that start with &quot;%&quot; are ignored. The following is a sample <i>.fmp</i> file:</p>

<pre>    % This is a sample font map for purifyeps.
    Times-Bold                           ptmb
    Times-Italic                         ptmri
    Times-Roman                          ptmr
    Helvetica                            phvr
    Helvetica-Bold                       phvb
    Helvetica-Oblique                    phvro
    Courier                              pcrr
    Courier-Bold                         pcrb
    Courier-Oblique                      pcrro
</pre>
<p>Note that this is exactly the same format that <b>pstoedit</b> uses. By default, <b>purifyeps</b> looks in the current directory for a font map called <i>mpost.fmp</i>. The &quot;--fontmap&quot; command-line option tells <b>purifyeps</b> to use a different font map, which will typically be the <i>mpost.fmp</i> file that comes with <b>pstoedit</b>.</p>
<p>Once you create purified EPS files with <b>purifyeps</b>, you need to instruct <b>pdflatex</b> to use them. The pdfLaTeX configuration of the &quot;graphics&quot; and &quot;graphicx&quot; packages (<i>pdftex.def</i>) normally ignores <i>.eps</i> files. Putting the following LaTeX code in your document's preamble tells <b>pdflatex</b> that all <i>.eps</i> files are in MPS format:</p>

<pre>    % Tell pdfLaTeX that all .eps files were produced by MetaPost.
    \usepackage{graphicx} % or graphics
    \usepackage{ifpdf}
    \ifpdf
      \DeclareGraphicsRule{.eps}{mps}{*}{}
      \makeatletter
        \g@addto@macro\Gin@extensions{,.eps}
      \makeatother
    \fi
</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-dvips/">dvips</a></i>(1), <i><a href="/docs/linux/man/1-epstopdf/">epstopdf</a></i>(1), <i><a href="/docs/linux/man/1-latex/">latex</a></i>(1), <i><a href="/docs/linux/man/1-mpost/">mpost</a></i>(1), <i><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></i>(1), <i><a href="/docs/linux/man/1-pstoedit/">pstoedit</a></i>(1)</p> <h2>AUTHOR</h2>
<p>Scott Pakin, <i>scott+peps@pakin.org</i></p>
