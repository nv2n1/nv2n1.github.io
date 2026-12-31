---

title: "latexdiff-git(1)"
name: "latexdiff-git"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latexdiff-git/"
description: "latexdiff-vc – wrapper script that calls latexdiff for different versions of a file under version management (CVS, RCS or SVN)"
---

<p>latexdiff-vc – wrapper script that calls latexdiff for different versions of a file under version management (CVS, RCS or SVN)</p> <h2>SYNOPSIS</h2>
<p>latexdiff-vc [ latexdiff-options ] [ latexdiff-vc-options ] -r [rev1] [-r rev2] file1.tex [ file2.tex ...]</p><pre><code> or</code></pre><p>latexdiff-vc [ latexdiff-options ] [ latexdiff-vc-options ][ --postscript | --pdf ] old.tex new.tex</p><h2>DESCRIPTION</h2>
<p><i>latexdiff-vc</i> is a wrapper script that applies <i>latexdiff</i> to a file, or multiple files under version control (git, subversion (SVN), mercurial (hg), CVS, RCS), and optionally runs the sequence of &quot;latex&quot; and &quot;dvips&quot; or &quot;pdflatex&quot; commands necessary to produce pdf or postscript output of the difference tex file(s). It can also be applied to a pair of files to automatise the generation of difference file in postscript or pdf format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--rcs</b>, <b>--svn</b>, <b>--cvs</b>, <b>--git</b> or <b>--hg</b></dt> 
<dd>Set the version control system used. If no version system is specified, latexdiff-vc will venture a guess. <p>latexdiff-cvs, latexdiff-rcs etc are variants of latexdiff-vc which default to the respective versioning system. However, this default can still be overridden using the options above.</p> <p>Note that hg needs to support the &quot;--root&quot; option (version &gt;= 2.9)</p> </dd> 
<dt><b>-r</b>, <b>-r</b> <i>rev</i> or <b>--revision</b>, <b>--revision=</b><i>rev</i></dt> 
<dd>Choose revision (under RCS, CVS, SVN, GIT or HG). One or two <b>-r</b> options can be specified, and they result in different behaviour:</dd>
</dl> <dl> 
<dt><b>latexdiff-vc</b> -r <i>file.tex</i> ...</dt> 
<dd>compares <i>file.tex</i> with the most recently checked-in version checked.</dd> 
<dt><b>latexdiff-vc</b> -r <i>rev1</i> <i>file.tex</i> ...</dt> 
<dd>compares <i>file.tex</i> with revision <i>rev1</i>.</dd> 
<dt><b>latexdiff-vc</b> -r <i>rev1</i> -r <i>rev2</i> <i>file.tex</i> ...</dt> 
<dd>compares revisions <i>rev1</i> and <i>rev2</i> of <i>file.tex</i>. <p>Multiple files can be specified for all of the above options. All files must have the extensions &quot;.tex&quot;, &quot;.bbl&quot;, or &quot;.flt&quot;, though.</p> </dd> 
<dt><b>latexdiff-vc</b> <i>old.tex</i> <i>new.tex</i></dt> 
<dd>compares two files.</dd>
</dl> <p>The name of the difference file is generated automatically and reported to stdout.</p> <dl> 
<dt><b>-d</b> or <b>--dir</b> <b>-d</b> <i>path</i> or <b>--dir=</b><i>path</i></dt> 
<dd>Rather than appending the string &quot;diff&quot; and optionally the version numbers given to the output-file, this will prepend a directory name &quot;diff&quot; to the original filename, creating the directory and sub-directories should they not exist already. This is particularly useful in order to clone a complete directory hierarchy. Optionally, a pathname <i>path</i> can be specified, which is prepended instead of &quot;diff&quot;.</dd> 
<dt><b>--flatten,--flatten=keep-intermediate</b></dt> 
<dd>If combined with &quot;--git&quot;, &quot;--svn&quot; or &quot;--hg&quot; option or the corresponding modes, check out the revisions to compare in a separate temporary directory, and then pass on option &quot;--flatten&quot; to latexdiff. The directory in which &quot;latexdiff-vc&quot; is invoked defines the subtree which will be checked out. Note that if additional files are needed which are not included in the flatten procedure (package files, included graphics), they need to be accessible in the current directory. If you use bibtex, it is recommended to include the &quot;.bbl&quot; file in the version management. <p>The generic usage of this function is : &quot;latexdiff-vc --flatten -r rev1 [-r rev2] master.tex&quot; where master.tex is the project file containing the highest level of includes etc.</p> <p>With &quot;--flatten=keep-intermediate&quot;, the intermediate revision snapshots are kept in the current directory (Default is to store them in a temporary directory and delete them after generating the diff file.)</p> </dd> 
<dt><b>--only-changes</b></dt> 
<dd>Post-process the output such that only pages with changes on them are displayed. This requires the use of subtype ZLABEL in latexdiff, which will be set automatically, but any manually set -s option will be overruled (also requires zref package to be installed). This option also disables internal links (as implemented by hyperref package) and graphics markup. (note that this option must be combined with --ps or --pdf to make sense)</dd> 
<dt><b>--force</b></dt> 
<dd>Overwrite existing diff files without asking for confirmation. Default behaviour is to ask for confirmation before overwriting an existing difference file.</dd> 
<dt><b>--run</b></dt> 
<dd>run latex command on diff file after generation of diff file.</dd> 
<dt><b>--dvi</b></dt> 
<dd>run latex and dvixxx commands after generation of diff file.</dd> 
<dt><b>-c configfile</b> =item <b>--config var1=val1,var2=val2,...</b> or <b>-c var1=val1,..</b></dt> 
<dd>Set configuration variables for latexdiff and latexdiff-vc. The option can be repeated to set different variables (as an alternative to the comma-separated list). Available variables for latexdiff-vc:</dd>
</dl> <dl> 
<dt>&quot;LATEXDIFF&quot; latexdiff command (e.g. latexdiff-fast, latexdiff-so). This command should support the option &quot;--interaction=batchmode&quot;</dt> 
 
<dt>&quot;LATEX&quot; latex command (e.g. pdflatex, lualatex)</dt> 
 
<dt>&quot;DVI2&quot; Command for conversion of dvi file (e.g. dvips, dvipdf)</dt> 
 
<dt>&quot;BIBTEX&quot; Command replacing bibtex</dt> 

</dl> <p>All other config variables are passed to latexdiff. Explicitly set configuration changes always override implicit changes by the following shortcut options <b>--fast</b>, <b>--so</b>, <b>--ps</b> and <b>--pdf</b>.</p> <dl> 
<dt><b>--fast</b> or <b>--so</b></dt> 
<dd>Use &quot;latexdiff-fast&quot; or &quot;latexdiff-so&quot;, respectively (instead of &quot;latexdiff&quot;).</dd> 
<dt><b>--ps</b> or <b>--postscript</b></dt> 
<dd>Generate postscript output from difference file. This will run the sequence &quot;latex; latex; dvips&quot; on the difference file (do not use this option in the rare cases, where three &quot;latex&quot; commands are required if you care about correct referencing). If the difference file contains a &quot;\bibliography&quot; tag, run the sequence &quot;latex; bibtex; latex; latex; dvips&quot;.</dd> 
<dt><b>--pdf</b></dt> 
<dd>Generate pdf output from difference file using &quot;pdflatex&quot;. This will run the sequence &quot;pdflatex; pdflatex&quot; on the difference file, or &quot;pdflatex; bibtex; pdflatex; pdflatex&quot; for files requiring bibtex. Note that this is not just a shortcut for setting configuration variable but also triggers some special behaviour.</dd> 
<dt><b>--show-config</b></dt> 
<dd>Show values of configuration variables.</dd> 
<dt><b>--help</b> or <b>-h</b></dt> 
<dd>Show help text</dd> 
<dt><b>--version</b></dt> 
<dd>Show version number</dd>
</dl>
<p>All other options are passed on to &quot;latexdiff&quot;.</p> <h2>SEE ALSO</h2>
<p>latexdiff</p> <h2>PORTABILITY</h2>
<p><i>latexdiff-vc</i> uses external commands and is therefore dependent on the system architecture; it has been tested mainly on Unix-like systems. It also requires a version control system and latex to be installed on the system to make use of all features. Modules from Perl 5.8 or higher are required.</p> <h2>BUG REPORTING</h2>
<p>Please submit bug reports using the issue tracker of the github repository page <i>https://github.com/ftilmann/latexdiff.git</i>, or send them to <i>tilmann -- AT -- gfz-potsdam.de</i>. Include the version number of <i>latexdiff-vc</i> (option &quot;--version&quot;).</p> <h2>AUTHOR</h2>
<p>Version 1.2.1 Copyright (C) 2005-2017 Frederik Tilmann</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License Version 3 Contributors: S Utcke, H Bruyninckx; some ideas have been inspired by git-latexdiff bash script. C. Junghans: Mercurial Support.</p>
