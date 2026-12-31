---

title: "ctanify(1)"
name: "ctanify"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ctanify/"
description: "ctanify – Prepare a package for upload to CTAN"
---

<p>ctanify – Prepare a package for upload to CTAN</p> <h2>SYNOPSIS</h2>
<p>ctanify [--pkgname=string] [--[no]auto] [--tdsonly=filespec ...] [--[no]unixify] [--[no]skip] [--tdsdir=dirname ...] [--tex=macro_pkg] [--[no]miscify] [--[no]tds] filespec[=dirname] ...</p><p>ctanify [--help]</p><p>ctanify [--version]</p><h2>DESCRIPTION</h2>
<p><b>ctanify</b> is intended for developers who have a LaTeX package that they want to distribute via the Comprehensive TeX Archive Network (CTAN). Given a list of filenames, <b>ctanify</b> creates a tarball (a <i>.tar.gz</i> file) with the files laid out in CTAN's preferred structure. The tarball additionally contains a ZIP (<i>.zip</i>) file with copies of all files laid out in the standard TeX Directory Structure (TDS), which facilitates inclusion of the package in the TeX Live distribution.</p> <h2>OPTIONS</h2>
<p><b>ctanify</b> accepts the following command-line options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Output basic usage information and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output <b>ctanify</b>'s version number and exit.</dd> 
<dt><b>-p</b> <i>string</i>, <b>--pkgname</b>=<i>string</i></dt> 
<dd>Specify explicitly a package name. Normally, <b>ctanify</b> uses the base name of the first <i>.ins</i> or <i>.sty</i> file listed as the package name. The package name forms the base name of the tarball that <b>ctanify</b> produces.</dd> 
<dt><b>--noauto</b></dt> 
<dd>Do not automatically add files to the tarball. Normally, <b>ctanify</b> automatically includes all files mentioned in a <i>.ins</i> file.</dd> 
<dt><b>-t</b> <i>filespec</i>, <b>--tdsonly</b>=<i>filespec</i></dt> 
<dd>Specify a subset of the files named on the command line to include only in the TDS ZIP file, not in the CTAN package directory. Wildcards are allowed (quoted if necessary), and <b>--tdsonly</b> can be used multiple times on the same command line.</dd>
</dl>
<p>At least one filename must be specified on the command line. <b>ctanify</b> automatically places files in the TDS tree based on their extension, but this can be overridden by specifying explicitly a target TDS directory using the form <i>filespec</i>=<i>dirname</i>. Wildcards are allowed for the filespec (quoted if necessary).</p> <h2>ADDITIONAL OPTIONS</h2>
<p>The following options are unlikely to be necessary in ordinary usage. They are provided for special circumstances that may arise.</p>
<dl> 
<dt><b>-d</b> <i>dirname</i>, <b>--tdsdir</b>=<i>dirname</i></dt> 
<dd>Instead of creating a tarball for CTAN, merely create the package TDS tree rooted in directory <i>dirname</i>.</dd> 
<dt><b>-T</b> <i>macro_pkg</i>, <b>--tex</b>=<i>macro_pkg</i></dt> 
<dd>Assert that the files being packaged for CTAN target a TeX macro package other than LaTeX. Some common examples of <i>macro_pkg</i> are &quot;generic&quot;, &quot;plain&quot;, and &quot;context&quot;.</dd> 
<dt><b>-nou</b>, <b>--no-unixify</b></dt> 
<dd>Store text files unmodified instead of converting their end-of-line character to Unix format (a single linefeed character with no carriage-return character), even though CTAN prefers receiving all files with Unix-format end-of-line characters.</dd> 
<dt><b>-nok</b>, <b>--no-skip</b></dt> 
<dd>Force <b>ctanify</b> to include files such as Unix hidden files, Emacs backup files, and version-control metadata files, all of which CTAN dislikes receiving.</dd> 
<dt><b>-m</b>, <b>--miscify</b></dt> 
<dd>Rename directories containing a single file to &quot;misc&quot;. (For example, rename &quot;tex/latex/mypackage/mypackage.sty&quot; to &quot;tex/latex/misc/mypackage.sty&quot;.) This was common practice in the past but is now strongly discouraged.</dd> 
<dt><b>-nos</b>, <b>--no-tds</b></dt> 
<dd>Do not embed a .tds.zip file in the generated tarball.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Failed to copy <i>filename</i> (No such file or directory)&quot;</dt> 
<dd>This message is typically caused by a <i>.ins</i> file that generates <i>filename</i> but that has not already been run through <i>tex</i> or <i>latex</i> to actually produce <i>filename</i>. <b>ctanify</b> does not automatically run <i>tex</i> or <i>latex</i>; this needs to be done manually by the user. See &quot;CAVEATS&quot; for more information.</dd> 
<dt>&quot;Modified <i>filename</i> to use Unix line endings (use --no-unixify to prevent this)&quot;</dt> 
<dd>For consistency, CTAN stores all text files with Unix-style line endings (a single linefeed character with no carriage-return character). To help in this effort, <b>ctanify</b> automatically replaces non-Unix-style line endings. The preceding merely message notifies the user that he should not be alarmed to see a different size for <i>filename</i> in the tarball versus the original <i>filename</i> on disk (which <b>ctanify</b> never modifies). If there's a good reason to preserve the original line endings (and there rarely is), the <b>--no-unixify</b> option can be used to prevent <b>ctanify</b> from altering any files when storing them in the tarball.</dd> 
<dt>&quot;Excluding <i>filename</i> (use --no-skip to force inclusion)&quot;</dt> 
<dd><b>ctanify</b> normally ignores files--even when specified explicitly on the command line--that CTAN prefers not receiving. These include files whose names start with &quot;<i>.</i>&quot; (Unix hidden files), end in &quot;<i>~</i>&quot; (Emacs automatic backups), or that come from a <i>CVS</i> or <i>.svn</i> directory (version-control metadata files). If there's a good reason to submit such files to CTAN (and there rarely is), the <b>--no-skip</b> option can be used to prevent <b>ctanify</b> from ignoring them.</dd> 
<dt>&quot;CTAN prefers having only PDF documentation (re: <i>filename</i>)&quot;</dt> 
<dd>Because of the popularity of the PDF format, CTAN wants to have as much documentation as possible distributed in PDF. The preceding message asks the user to replace any PostScript or DVI documentation with PDF if possible. (<b>ctanify</b> will still include PostScript and DVI documentation in the tarball; the preceding message is merely a polite request.)</dd> 
<dt>&quot;Not including <i>filename</i> in the TDS tree (unknown extension)&quot;</dt> 
<dd><b>ctanify</b> places files in the TDS tree based on a table of file extensions. For example, all <i>.sty</i> files are placed in <i>tex/latex/</i><i>package-name</i><i></i>. If <b>ctanify</b> does not know where to put a file it does not put it anywhere. See the last paragraph of &quot;OPTIONS&quot; for an explanation of how to specify explicitly a file's target location in the TDS tree. For common file extensions that happen to be absent from <b>ctanify</b>'s table, consider also notifying <b>ctanify</b>'s author at the address shown below under &quot;AUTHOR&quot;.</dd>
</dl> <h2>EXAMPLES</h2> <h3>The Common Case</h3>
<p>Normally, all that's needed is to tell <b>ctanify</b> the name of the <i>.ins</i> file (or <i>.sty</i> if the package does not use DocStrip) and the prebuilt documentation, if any:</p>

<pre>    $ ctanify mypackage.ins mypackage.pdf README
      490347  mypackage.tar.gz
                  1771  mypackage/README
                 15453  mypackage/mypackage.dtx
                  1957  mypackage/mypackage.ins
                277683  mypackage/mypackage.pdf
                246935  mypackage.tds.zip
                            1771  doc/latex/mypackage/README
                          277683  doc/latex/mypackage/mypackage.pdf
                           15453  source/latex/mypackage/mypackage.dtx
                            1957  source/latex/mypackage/mypackage.ins
                            1725  tex/latex/mypackage/mypackage.sty
</pre>
<p><b>ctanify</b> outputs the size in bytes of the resulting tarball, each file within it, and each file within the contained ZIP file. In the preceding example, notice how <b>ctanify</b> automatically performed all of the following operations:</p>
<ul> <li>including <i>mypackage.dtx</i> (found by parsing <i>mypackage.ins</i>) in both the <i>mypackage</i> directory and the ZIP file,</li> <li>including <i>mypackage.sty</i> (found by parsing <i>mypackage.ins</i>) in the ZIP file but, because it's a generated file, not in the <i>mypackage</i> directory, and</li> <li>placing all files into appropriate TDS directories (documentation, source, main package) within the ZIP file.</li>
</ul>
<p>Consider what it would take to manually produce an equivalent <i>mypackage.tar.gz</i> file. <b>ctanify</b> is definitely a simpler, quicker alternative.</p> <h3>Advanced Usage</h3>
<p><b>ctanify</b> assumes that PostScript files are documentation and therefore stores them under <i>doc/latex/</i><i>package-name</i><i>/</i> in the TDS tree within the ZIP File. Suppose, however, that a LaTeX package uses a set of PostScript files to control <b>dvips</b>'s output. In this case, <b>ctanify</b> must be told to include those PostScript files in the package directory, not the documentation directory.</p>

<pre>    $ ctanify mypackage.ins &quot;mypackage*.ps=tex/latex/mypackage&quot;
</pre> <h2>FILES</h2>
<dl> 
<dt><i>perl</i></dt> 
<dd><b>ctanify</b> is written in Perl and needs a Perl installation to run.</dd> 
<dt><i>tar</i>, <i>gzip</i></dt> 
<dd><b>ctanify</b> requires the GNU <i>tar</i> and <i>gzip</i> programs to create a compressed tarball (<i>.tar.gz</i>).</dd> 
<dt><i>zip</i></dt> 
<dd><b>ctanify</b> uses a <i>zip</i> program to archive the TDS tree within the main tarball.</dd>
</dl> <h2>CAVEATS</h2>
<p><b>ctanify</b> does not invoke <i>tex</i> or <i>latex</i> on its own, e.g., to process a <i>.ins</i> file. The reason is that <b>ctanify</b> does not know in the general case how to produce all of a package's generated files. It was deemed better to do nothing than to risk overwriting existing <i>.sty</i> (or other) files or to include outdated generated files in the tarball. In short, before running <b>ctanify</b> you should manually process any <i>.ins</i> files and otherwise generate any files that should be sent to CTAN.</p>
<p><b>ctanify</b> has been tested only on Linux. It may work on OS X. I've been told that it works on Windows when run using Cygwin. Volunteers willing to help port <b>ctanify</b> to other platforms are extremely welcome.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-tar/">tar</a></i>(1), <i><a href="/docs/linux/man/1-zip/">zip</a></i>(1), <i><a href="/docs/linux/man/1-latex/">latex</a></i>(1), Guidelines for uploading TDS-Packaged materials to CTAN (&lt;http://www.ctan.org/TDS-guidelines&gt;), A Directory Structure for TeX Files (&lt;http://tug.org/tds/&gt;),</p> <h2>AUTHOR</h2>
<p>Scott Pakin, <i>scott+ctify@pakin.org</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2017 Scott Pakin</p>
<p>This work may be distributed and/or modified under the conditions of the LaTeX Project Public License, either version 1.3c of this license or (at your option) any later version. The latest version of this license is in</p>

<p>&lt;http://www.latex-project.org/lppl.txt&gt;</p>
<p>and version 1.3c or later is part of all distributions of LaTeX version 2008/05/04 or later.</p>
