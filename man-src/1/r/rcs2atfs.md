---
title: "rcs2atfs(1)"
name: "rcs2atfs"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcs2atfs/"
description: "rcs2atfs – convert RCS archives to AtFS format"
---

<p>rcs2atfs – convert RCS archives to AtFS format</p> <h2>SYNOPSIS</h2>
<pre><code>rcs2atfs [-o outputfile] [ -q] archive ...
rcs2atfs [-o outputfile] [ -q] -R directory ...</code></pre><h2>DESCRIPTION</h2>
<p><b>Rcs2atfs</b> converts version histories from RCS archives to ShapeTools' AtFS format. It uses <i><a href="/docs/linux/man/1-rlog/">rlog</a></i>(1) to get information about an RCS archive and issues shell commands (usually through a pipe directly to /bin/sh) to check out the RCS revisions and check the files in as AtFS versions, trying to keep as many attributes as possible.</p>
<p><b>The RCS archives are left unchanged.</b></p>
<p>It is recommended to create a special directory with the name RCS for the RCS archives, but AtFS histories are <i>always</i> kept in a special directory AtFS.</p>
<p><b>Rcs2atfs</b> treats its arguments as names of RCS archives. These can be the names of the archive files themselves, ending with ,v, or the names of the files stored in the archives.</p>
<p>If the <b>-R</b> option is given, the arguments are interpreted as directory names. <b>Rcs2atfs</b> recursively descends each directory tree (symbolic links are followed) and converts the RCS archives it finds. The correspondig AtFS archives are created where the RCS archives are found.</p>
<p><b>Rcs2atfs</b> tries to keep the revision numbers of the RCS history also as AtFS version numbers. This is impossible if an RCS history contains branches. In this case the revisions are saved as AtFS versions in the order of their check-in date. In either case the RCS revision number is kept as a symbolic name for the corresponding AtFS version, e.g. the AtFS version of RCS revision 1.2 will have the symbolic name ``r1.2''.</p> <h3>Attributes that don't change:</h3>
<ul> <li>author</li> <li>log message</li> <li>comment leader</li> <li>description</li> <li>symbolic names (with the exception of the <i>additional</i> symbolic name derived from the RCS revision number)</li>
</ul> <h3>Other attributes:</h3>
<dl> 
<dt>mtime</dt> 
<dd>set to the check-in date of the RCS revision</dd> 
<dt>state</dt> 
<dd>The value of this attribute is given to the AtFS attribute RCSstate. If it has the value Exp, the state of the AtFS version will be saved, if Stab, it will be proposed, if Rel, it will be published.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-R</b></dt> 
<dd>(recursive) <br/> The arguments are treated as directories. <b>Rcs2atfs</b> recursively descends the directory tree (symbolic links are followed) and builds an AtFS archive for each RCS archive it finds.</dd> 
<dt><b>-o</b><i> outputfile</i></dt> 
<dd><b>rcs2atfs</b> writes shell commands to <i>outputfile</i>, not directly to /bin/sh, and no conversion is done. If this shell script is executed from the directory where <b>rcs2atfs</b> was invoked, the archives are converted as if <b>rcs2atfs</b> had been invoked without <b>-o</b>. <br/> The main use of this option is to investigate problems with the conversion of archives.</dd> 
<dt><b>-q</b></dt> 
<dd>(quiet) <br/> The names and revision numbers of converted archives are not echoed on standard output.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The command</p>
<dl> 
 
<dd>rcs2atfs -R $HOME/development</dd>
</dl>
<p>traverses the directory tree $HOME/development and converts every RCS archive in it into an AtFS archive. During the conversion, the name of every RCS archive and every revision number is echoed on standard output.</p>
<dl> 
 
<dd>rcs2atfs -q RCS/*</dd>
</dl>
<p>Each archive in the RCS directory is converted to an AtFS history. The names and revision numbers of the converted archives are not echoed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sh/">sh</a>(1), <a href="/docs/linux/man/1-rcsintro/">rcsintro</a>(1), <a href="/docs/linux/man/1-rcs/">rcs</a>(1), <a href="/docs/linux/man/1-rlog/">rlog</a>(1), <a href="/docs/linux/man/1-co/">co</a>(1), vcintro(1), save(1), vadm(1), utime(1)</p> <h2>DIAGNOSTICS</h2> <h3>Warnings</h3>
<dl> 
<dt>-R flag not set, directory skipped</dt> 
<dd>If the <b>-R</b> flag is not set, directories given as arguments in the command line are ignored.</dd> 
<dt>locked version(s) exist</dt> 
<dd>A revision of the specified RCS history is locked. This is not really a problem, but perhaps <b>rcs2atfs</b> does not convert the most recent version of the file.</dd> 
<dt>branches exist, can't keep revision numbers</dt> 
<dd>If the RCS history contains branches, the numbers of AtFS versions cannot be the same as those of the corresponding RCS revisions.</dd> 
<dt>symbolic name to non-existent revision</dt> 
<dd><i>rlog</i> has reported a symbolic name of a revision that does not exist in this archive. Probably this never happens (I don't know), but if, the symbolic name is ignored.</dd>
</dl> <h3>Errors</h3>
<dl> 
<dt>ATFS history exists, file skipped</dt> 
<dd>The specified file is already known to AtFS as a history or a busy version. This file will nor be converted.</dd>
</dl>
<p>colon after symbolic name missing, file skipped <br/> revision not found, file skipped <br/> date not found, file skipped <br/> author not found, file skipped <br/> status not found, file skipped <br/> rlog information missing, file skipped</p>
<dl> 
 
<dd>These messages indicate problems with the <i>rlog</i> output, perhaps an old rlog version is used. (<b>rcs2atfs</b> works correctly with <i>rlog</i> version 5.5.) <br/> The specified file will not be converted.</dd>
</dl>
<dl> 
<dt>rlog command failed, file skipped</dt> 
<dd>For some unknown reason <i>rlog</i> returned a non-zero exit status. <i>rlog</i> should have provided an explanatory message.</dd>
</dl> <h3>Fatal Errors</h3>
<dl> 
<dt>popen to rlog command failed</dt> 
<dd>The <i>rlog</i> command could not be invoked.</dd> 
<dt>popen to shell failed</dt> 
<dd>The shell could not be invoked.</dd> 
<dt>no more core</dt> 
<dd><b>Rcs2atfs</b> could not allocate enough memory. The amount of memory in your machine should be increased.</dd>
</dl> <h3>Internal Errors</h3>
<p>Oops? Unknown reader state in readin_rcsfile! <br/> revision numbers corrupted <br/> number of revisions is wrong!</p>
<dl> 
 
<dd>You should never see these error messages.</dd>
</dl> <h2>CAVEATS</h2>
<p>If <b>rcs2atfs</b> visits the same RCS archive twice (e.g. because a symbolic link is followed to a directory which is also accessed directly), the check for existing AtFS archives may be done a second time before the conversion commands from the first visit are executed by the shell. This results in lots of annoying messages and duplicate AtFS versions of RCS revisions. To avoid this, make sure that <b>rcs2atfs</b> doesn't reach a directory twice.</p> <h2>BUGS</h2>
<p><b>Rcs2atfs</b> is rather slow since it invokes a shell command for every action.</p>
<p>Attribute citations in files are not translated from RCS to AtFS (e.g. ``$Header: ... $'' to ``$__Header$'').</p>
<p><b>Rcs2atfs</b> strongly relies on the format of <i>rlog</i>'s output. Since I don't know any other <i>rlog</i> than our version (5.5), it may fail to work with other versions.</p>
<p>Due to the lack of serious RCS archives, <b>rcs2atfs</b> isn't thoroughly tested yet. (Well, we use ShapeTools. :-)</p> <h2>AUTHOR</h2>
<p>Juergen.Nickelsen@cs.tu-berlin.de</p>
