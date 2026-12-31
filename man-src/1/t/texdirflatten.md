---

title: "texdirflatten(1)"
name: "texdirflatten"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texdirflatten/"
description: "texdirflatten – Collects all components of a (La)TeX file in a single output directory -- i.e., flattens its hierarchy."
---

<p>texdirflatten – Collects all components of a (La)TeX file in a single output directory -- i.e., flattens its hierarchy.</p> <h2>SYNOPSIS</h2>
<pre><code>texdirflatten [-1|--onetex] [-f|--file input.tex] [-o outputdir]
[--imgexts .ext1,.ext2,...] [--debug] [-V|--version] [-?|--help]</code></pre><h2>DESCRIPTION</h2>
<p>This Perl script parses a LaTeX file recursively, scanning all child files, and collects details of any included and other data files, such as graphics and BiBTeX bibliography files. These component files, are then all put into a single directory (thus &quot;flattening&quot; the document's directory tree). This is useful in distributing manuscripts to collaborators or in submitting to journals.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--file</b>, <b>-f</b> <i>input.tex</i></dt> 
<dd>Specifies input (La)TeX file.</dd> 
<dt><b>--onetex</b>, <b>-1</b></dt> 
<dd>If specified, produces a single TeX file by expanding all \input and \include commands in place.</dd> 
<dt><b>--output</b>, <b>-o</b> <i>outputdir</i></dt> 
<dd>Directory to collect all files. <b>texdirflatten</b> will copy each source file, graphics and bibliography file to this directory. It will be created if it is unexistent. If unspecified, it defaults to &quot;flat/&quot;.</dd> 
<dt><b>--imgexts</b> <i>.ext1,.ext2[,...]</i></dt> 
<dd>Prepends to the prioritized list of image extensions to search when trying to find the image to copy to output folder. The first file with the extension found will be copied and search stopped. Default order is &quot;&quot;, &quot;.eps&quot;, &quot;.pdf&quot;, &quot;.pstex&quot; (note that it includes files with no extension). If using pdflatex, one may want to add PDF before EPS with &quot;--imgexts .pdf&quot;. Don't forget the dot before the extension!</dd> 
<dt><b>--debug</b></dt> 
<dd>Enables copious amounts of debugging output - useful if something is going wrong.</dd> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>Displays the current version number and the usage and exits.</dd> 
<dt><b>--help</b>, <b>-?</b></dt> 
<dd>Show this manual page.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example scans &quot;manuscript.tex&quot; in the current directory and gathers it and all its components in the &quot;submit_01/&quot; directory:</p>

<pre> $ texdirflatten -f manuscript.tex -o submit_01
</pre> <h2>CAVEATS</h2>
<p>Please take backups before running this command. No warranties whatsoever provided.</p>
<p>You may need to run &quot;epstopdf&quot; on EPS files if you are using &quot;pdflatex&quot;:</p>

<pre> $ for i in *.eps; do epstopdf $i; done
</pre> <h2>BUGS</h2>
<p>Bug reports and patches are welcome.</p> <h2>AUTHOR</h2>
<p>Cengiz Gunay &lt;cengique&lt;AT&gt;users.sf.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyleft 2003-2017, Cengiz Gunay</p>
<p>This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
