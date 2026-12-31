---

title: "bundledoc(1)"
name: "bundledoc"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundledoc/"
description: "bundledoc – bundle all the files needed by a LaTeX document"
---

<p>bundledoc – bundle all the files needed by a LaTeX document</p> <h2>SYNOPSIS</h2>
<pre><code>bundledoc [--version] [--help] [--[no]verbose] [--texfile=file.tex] [--directory=directory] [--[no]localonly] [--exclude=string] [--include=filespec] [--manifest=file] [--listdeps=[yes|no|only|rel]...] [--[no]keepdirs] [--config=file.cfg] file.dep</code></pre><h2>DESCRIPTION</h2>
<p><b>bundledoc</b> is a post-processor for the <b>snapshot</b> package that bundles together all the classes, packages, and files needed to build a given LaTeX document. It reads the <i>.dep</i> file that <b>snapshot</b> produces, finds each of the files mentioned therein, and packages them into a single archive file (e.g., a <i>.tar.gz</i> file), suitable for moving across systems, transmitting to a colleague, etc.</p>
<p>As the simplest example possible, consider a LaTeX file called, say, <i>hello.tex</i>:</p>

<pre>    \RequirePackage{snapshot}       % Needed by bundledoc
    \documentclass[11pt]{article}
    \begin{document}
    Hello, world!
    \end{document}
</pre>
<p>The &quot;\RequirePackage{snapshot}&quot; causes a <i>hello.dep</i> file to be produced. When <b>bundledoc</b> is then given &quot;hello.dep&quot; as an argument, it locates the dependent files -- <i>snapshot.sty</i>, <i>article.cls</i>, and <i>size11.clo</i> -- and bundles them into a single archive file, along with <i>hello.tex</i> and a <i>MANIFEST</i> file (described in &quot;OPTIONS&quot;, below).</p> <h2>OPTIONS</h2>
<p>In the following descriptions, <i>somefile</i> refers to the name of your main LaTeX document (no extension).</p>
<p><b>bundledoc</b> requires the name of the dependency file produced by <b>snapshot</b>, normally <i>somefile</i><i>.dep</i>). (For convenience, the file can be specified without its <i>.dep</i> extension.) The following options may also be given:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Output the <b>bundledoc</b> script's version number. This overrides all of the remaining options.</dd> 
<dt><b>--help</b></dt> 
<dd>Give a brief usage message. This overrides all of the remaining options.</dd> 
<dt><b>--verbose</b></dt> 
<dd><b>bundledoc</b> normally does not output anything except error messages. With &quot;--verbose&quot;, it outputs copious status messages. Additional uses of &quot;--verbose&quot; increase the verbosity.</dd> 
<dt><b>--texfile</b>=<i>main .tex file</i> (default: <i>somefile</i><i>.tex</i>)</dt> 
<dd><b>snapshot</b>'s dependency file does not list the main LaTeX file (the one that gets passed to <b>latex</b>). In order for <b>bundledoc</b> to find and bundle that file, <b>bundledoc</b> assumes it has the same name as the <b>snapshot</b> dependency file but with a <i>.tex</i> extension. If this is not the case, then use &quot;--texfile&quot; to specify the correct filename.</dd> 
<dt><b>--directory</b>=<i>archive directory</i> (default: <i>somefile</i>)</dt> 
<dd>When <b>bundledoc</b> creates an archive (e.g., a <i>.tar</i> or <i>.zip</i> file) containing the document's files, it puts all of them in a directory to avoid cluttering the current directory with files. If the given dependency file is called <i>somefile</i><i>.dep</i> then the resulting archive will, by default, store all the dependent files in a <i>somefile</i> directory. To change the directory name use the &quot;--directory&quot; option.</dd> 
<dt><b>--</b>[<b>no</b>]<b>localonly</b> (default: &quot;nolocalonly&quot;)</dt> 
<dd>Although <b>bundledoc</b> normally archives all of the files named in the <i>.dep</i> file, the &quot;--localonly&quot; option tells <b>bundledoc</b> to exclude all files located in a directory other than the <i>.tex</i> file's directory or one of its subdirectories.</dd> 
<dt><b>--exclude</b>=<i>string</i> (default: <i>none</i>)</dt> 
<dd>While &quot;--localonly&quot; causes files outside of the <i>.tex</i> file's directory tree to be omitted from the archive, &quot;--exclude&quot; provides finer-grained control over files to omit from the archive. The &quot;--exclude&quot; option, which can be specified repeatedly on the command line, causes all files whose name contains <i>string</i> to be omitted from the archive.</dd> 
<dt><b>--include</b>=<i>filespec</i> (default: <i>none</i>)</dt> 
<dd>The &quot;--include&quot; option, which can be specified repeatedly on the command line, instructs <b>bundledoc</b> to include in the archive all of the files matching <i>filespec</i>, even if they're not referenced in the <i>.dep</i> file.</dd> 
<dt><b>--manifest</b>=<i>manifest file</i> (default: <i>MANIFEST</i>)</dt> 
<dd>In addition to the dependent files, <b>bundledoc</b> includes in the archive file one extra file called, by default, ``<i>MANIFEST</i>''. <i>MANIFEST</i> is a text file that lists the original filenames of all the dependencies. To change the filename from ``<i>MANIFEST</i>'' to something else, use the &quot;--manifest&quot; option. As a special case, &quot;--manifest=&quot;&quot;&quot; tells <b>bundledoc</b> not to include a manifest file at all.</dd> 
<dt><b>--listdeps</b>=[yes|no|only|rel]...] (default: &quot;no&quot;)</dt> 
<dd>&quot;--listdeps&quot; accepts one or more of &quot;yes&quot;, &quot;no&quot;, &quot;only&quot;, or &quot;rel&quot; as a comma-separated list. As long as &quot;no&quot; does not appear in this list, <b>bundledoc</b> outputs all of the main LaTeX file's dependencies. If the list contains &quot;rel&quot;, then <b>bundledoc</b> outputs the list of dependencies with relative pathnames. If the list contains &quot;only&quot;, then <b>bundledoc</b> exits after displaying the list, without producing an archive.</dd> 
<dt><b>--</b>[<b>no</b>]<b>keepdirs</b> (default: &quot;nokeepdirs&quot;)</dt> 
<dd>Normally, the archive file that <b>bundledoc</b> produces contains a single directory -- and subdirectories, if the document refers explicitly to them -- in which all the dependent files lie. If &quot;--keepdirs&quot; is specified, all the dependent files are stored with their original pathnames. For example, if <i>somefile.tex</i> depends on <i>figures/somefigure.eps</i>, <i>article.cls</i>, and <i>snapshot.sty</i>, then the <i>somefile</i> archive will normally contain the following files:</dd>
</dl> <ul> <li><i>somefile/somefile.tex</i></li> <li><i>somefile/figures/somefigure.eps</i></li> <li><i>somefile/article.cls</i></li> <li><i>somefile/snapshot.sty</i></li> <li><i>somefile/MANIFEST</i></li>
</ul> <p>However, &quot;--keepdirs&quot; will cause the <i>somefile</i> archive to contain the following sorts of filenames instead:</p>
<ul> <li><i>home/me/mydocs/somefile.tex</i></li> <li><i>home/me/mydocs/figures/somefigure.eps</i></li> <li><i>usr/share/texmf/tex/latex/base/article.cls</i></li> <li><i>usr/share/texmf/tex/latex/snapshot/snapshot.sty</i></li>
</ul> <p>&quot;--directory&quot; is not used when &quot;--keepdirs&quot; is in effect. In addition, no manifest file is written to the archive file as it contains redundant information.</p> <dl> 
<dt><b>--config</b>=<i>configuration file</i> (default: &lt;none&gt;)</dt> 
<dd>The &quot;--config&quot; option is used to point <b>bundledoc</b> to the appropriate configuration (<i>.cfg</i>) file for your TeX distribution and operating system. <b>bundledoc</b> comes with a few configuration files and it's easy to write more. See &quot;CONFIGURATION FILES&quot; (below) for a description of the configuration file format. For convenience, the file can be specified without its <i>.cfg</i> extension.</dd>
</dl> <h2>CONFIGURATION FILES</h2> <h3>Format</h3>
<p>Configuration files follow a fairly simple format. Lines beginning with &quot;#&quot; are comments. Blank lines are ignored. All other lines are of the form:</p>

<pre>    variable: value
</pre>
<p>The current version of <b>bundledoc</b> recognizes the following variables:</p>
<dl> 
<dt><b>bundle</b></dt> 
<dd>The command to use to bundle a set of files into a single archive file</dd> 
<dt><b>sink</b></dt> 
<dd>The affix to a command to discard its output</dd> 
<dt><b>find</b></dt> 
<dd>The command to find a file within the TeX tree(s).</dd>
</dl>
<p>Values that are too long for one line can be split across multiple lines by using &quot;\&quot; as the line-continuation symbol.</p>
<p>There are two environment variables that <b>bundledoc</b> makes available for use by configuration-file commands: &quot;BDBASE&quot;, which is set to <i>somefile</i> (as in &quot;OPTIONS&quot;), and &quot;BDINPUTS&quot;, which is set to a space-separated list of files that a command is to operate upon. That is, when the command associated with &quot;bundle&quot; is running, &quot;BDINPUTS&quot; contains the list of all the files that are to be archived. In contrast, when the command associated with &quot;find&quot; is running, &quot;BDINPUTS&quot; contains the name of the file to search for.</p> <h3>Examples</h3>
<p>The following configuration file parallels <b>bundledoc</b>'s default values of the various configuration-file variables, which represents a kpathsea-based TeX distribution running on a generic Unix system, which doesn't necessarily have any of the GNU tools, such as <b>gzip</b> or GNU <b>tar</b>:</p>

<pre>    # &quot;Default&quot; configuration file
    # By Scott Pakin &lt;scott+bdoc@pakin.org&gt;
    bundle: (tar -cvf - $BDINPUTS | compress &gt; $BDBASE.tar.Z)
    sink:   &gt; /dev/null 2&gt;&amp;1
    find:   kpsewhich -progname=latex $BDINPUTS
</pre>
<p>The parentheses in the &quot;bundle:&quot; line tell the Unix shell to run the command in a subshell. This is to make the &quot;sink:&quot; affix work properly (i.e., so there aren't two &quot;&gt;&quot;'s in the same command).</p>
<p>Notice how the commands treat &quot;BDBASE&quot; and &quot;BDINPUTS&quot; like any other environment variables in a Unix shell, using &quot;$&quot; to take their value. Other operating systems use different conventions for referring to environment variables. For instance, a configuration file for a Windows-based TeX distribution would use &quot;%BDBASE%&quot; and &quot;%BDINPUTS%&quot; instead.</p>
<p>The value for &quot;sink:&quot; is specific to an operating system. The value for &quot;find:&quot; is specific to a TeX distribution. &quot;bundle:&quot; is where the most opportunity for customization lies. You can use &quot;bundle:&quot; to specify your favorite archive format. For example, you can produce a shar file on Unix with something like:</p>

<pre>    bundle: (shar --archive-name=&quot;$BDBASE&quot; $BDINPUTS &gt; $BDBASE.sh)
</pre>
<p>or a CAB file on Microsoft Windows with something like:</p>

<pre>    bundle: cabarc -r -p N %BDBASE%.cab %BDINPUTS%
</pre> <h2>EXAMPLES</h2>
<p>Assume that <i>myfile.dep</i> was produced from <i>myfile.tex</i> by following the instructions in the Description section. The following command produces a <i>.zip</i> file with the MikTeX TeX distribution running on Microsoft Windows:</p>

<pre>    bundledoc --config=miktex.cfg myfile.dep
</pre>
<p>This can be abbreviated to</p>

<pre>    bundledoc --config=miktex myfile
</pre>
<p>The following builds a <i>.tar.gz</i> archive with the TeX Live distribution running on a Unix-like operating system. <b>bundledoc</b> will produce verbose output describing its operations. All files not in the same directory tree as <i>myfile.tex</i> and all files containing &quot;.fd&quot; or &quot;.sty&quot; in their names are omitted. However, all <i>.bib</i> files in the current directory will be included in the archive even though none of them are referenced by <i>myfile.dep</i>. Finally, no <i>MANIFEST</i> file will be produced.</p>

<pre>    bundledoc --config=texlive-unix.cfg --verbose --localonly \
      --exclude=.fd --exclude=.cfg --include=&quot;*.bib&quot; --manifest=&quot;&quot; \
      myfile.dep
</pre> <h2>FILES</h2>
<p>The user must have previously installed <i>snapshot.sty</i> and used it to produce a dependency file for his document. Besides that, the set of external files needed by <b>bundledoc</b> is system-specific and depends on the configuration file used. (See &quot;CONFIGURATION FILES&quot;, above.)</p>
<p><b>bundledoc</b> currently comes with two configuration files:</p>
<dl> 
<dt><i>texlive-unix.cfg</i></dt> 
<dd>Configuration file for TeX Live installations on Unix or Linux. TeX Live is a kpathsea-based TeX distribution that runs on various flavors of Unix and Microsoft Windows. <i>texlive-unix.cfg</i> assumes you have <b>gzip</b> and uses it to produce a <i>.tar.gz</i> archive file. The configuration file has <b>bundledoc</b> use <b>kpsewhich</b> to find LaTeX files.</dd> 
<dt><i>miktex.cfg</i></dt> 
<dd>Configuration file for MikTeX installations. MikTeX is a popular TeX distribution for Microsoft Windows. <i>miktex.cfg</i> assumes you have <b>zip</b> and uses it to produce a <i>.zip</i> archive file. The configuration file now has <b>bundledoc</b> use <b>kpsewhich</b> to find LaTeX files; older version of MikTeX required the rather nonstandard <b>initexmf</b> for this purpose.</dd> 
<dt><i>texlive-unix-arlatex.cfg</i></dt> 
<dd>This is a variant of <i>texlive-unix.cfg</i> that uses <b>arlatex</b> instead of <b>gzip</b> to archive files. <b>arlatex</b> is a script included in the <b>bundledoc</b> distribution that generates a self-extracting <i>.tex</i> file based on LaTeX's &quot;filecontents&quot; environment.</dd>
</dl> <h2>NOTES</h2> <h3>Including and excluding files</h3>
<p>The &quot;--localonly&quot;, &quot;--exclude&quot;, and &quot;--include&quot; options provide control over the archive's contents. &quot;--exclude&quot; and &quot;--include&quot; can be specified repeatedly on the command line. The order in which these options are specified is immaterial; <b>bundledoc</b> processes file inclusions and exclusions in the following order:</p>
<dl> 
<dt>1.</dt> 
<dd>All files referenced by the <i>.dep</i> file are added to the list of files to archive.</dd> 
<dt>2.</dt> 
<dd>If &quot;--localonly&quot; is specified, all files not found in the <i>.tex</i> file's directory are removed from the list.</dd> 
<dt>3.</dt> 
<dd>For each &quot;--exclude&quot; string specified, all files containing that string are removed from the list.</dd> 
<dt>4.</dt> 
<dd>For each &quot;--include&quot; file specification, the set of files designated by its expansion are added to the list.</dd>
</dl> <h3>Issues When Running Under Microsoft Windows</h3>
<p>First, because <b>bundledoc</b> is a Perl script, you should do one of the following to run it under Windows:</p>
<ul> <li>&quot;perl bundledoc&quot;</li> <li>Rename <i>bundledoc</i> to <i>bundledoc.pl</i> and run &quot;bundledoc.pl&quot;. (This is assuming you have a file association set up for <i>.pl</i>.)</li> <li>Run the <b>pl2bat</b> script (if you have it) to convert <i>bundledoc</i> to <i>bundledoc.bat</i>, then run &quot;bundledoc&quot;.</li>
</ul>
<p>Second, Windows uses a multi-rooted filesystem (i.e., multiple drive letters). I wouldn't be surprised if bad things were to happen if the files to be bundled are scattered across drives. In addition, Windows supports ``UNC'' filenames, which have no drive letter at all, just a machine and share name. UNC filenames are also untested waters for <b>bundledoc</b>. Be careful!</p> <h3>Testing Status</h3>
<p>I have tested <b>bundledoc</b> only with Perl v5.6.0 and later and only on the following platforms:</p>
<ul> <li>Linux + TeX Live</li> <li>Linux + teTeX</li> <li>Windows NT + MiKTeX</li> <li>Solaris + ??? (something kpathsea-based)</li>
</ul>
<p>It is my hope that <b>bundledoc</b> works on many more platforms than those. I tried to make the program itself fairly independent of the operating system; only the configuration files should have to change to run <b>bundledoc</b> on a different system.</p> <h3>Future Work</h3>
<p>I'd like <b>bundledoc</b> to work on as wide a variety of TeX distributions as possible. If your platform is significantly different from the ones listed in &quot;Testing Status&quot; (e.g., if you're running OS X) and you need to create a substantially different configuration file from <i>texlive-unix.cfg</i> and <i>miktex.cfg</i>, please send it to me at the address listed in &quot;AUTHOR&quot; so I can include it in a future version of <b>bundledoc</b>. (I make no promises, though).</p>
<p>Once <b>bundledoc</b> works on all the major operating systems and TeX distributions it would be really convenient if I could get <b>bundledoc</b> to detect the platform it's running on and automatically select an appropriate configuration file.</p>
<p>Finally, it would be handy for <b>bundledoc</b> to include fonts in the archive file. At a minimum, it should include <i>.tfm</i> files, but it would be even better if it included <i>.mf</i>, <i>.pfb</i>, <i>.ttf</i>, and other common font formats, as well.</p> <h3>Acknowledgments</h3>
<p>Thanks to Fabien Vignes-Tourneret for suggesting what became the &quot;--localonly&quot; option and for a discussion that led to the &quot;--exclude&quot; and &quot;--include&quot; options; to Marius Kleiner for updating <b>bundledoc</b> to properly handle document subdirectories; and to Frank Mittelbach for suggesting using Kpathsea to help find <i>.cfg</i> files and to automatically append <i>.cfg</i> and <i>.dep</i> extensions if necessary.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arlatex/">arlatex</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-kpsewhich/">kpsewhich</a></b>(1), <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-zip/">zip</a></b>(1), the <b>snapshot</b> documentation</p> <h2>AUTHOR</h2>
<p>Scott Pakin, <i>scott+bdoc@pakin.org</i></p>
