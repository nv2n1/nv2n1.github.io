---
title: "texprof(1)"
name: "texprof"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texprof/"
description: "texprof – A profiler for TeX source files"
---

<p>texprof – A profiler for TeX source files</p> <h2>SYNOPSIS</h2>
<pre><code>texprof [options] [&amp;format] [file|\commands]</code></pre><h2>DESCRIPTION</h2>
<p>Run the TeX profiler on <i>file</i>, usually creating <i>file.dvi</i> and <i>file.tprof</i>. If the <i>file</i> argument has no extension, &quot;.tex&quot; will be appended to it. Instead of a file name, a list of TeX commands can be given, the first of which must start with a backslash. With a <b>&amp;</b><i>format</i> argument, the TeX profiler uses a different set of precompiled commands, contained in <i>format<b>.fmt</b></i>; it is usually better to use the <b>-fmt</b> <i>format</i> option instead.</p>
<p>The TeX profiler is a version of TeX that measures the time TeX needs to execute individual input lines or macros. It writes the collected data to a file with extension <i>.tprof</i>. A separate program, <b>texprofile</b> (see <b>texprofile</b>(1)), is used to display the content of a <i>.tprof</i> file in a readable form.</p>

<p>The typical use of the TeX profiler is with pre generated formats. The <b>texprof</b> command uses the equivalent of the plain TeX format, and the <b>latexprof</b> command uses the equivalent of the LaTeX format. To investigate the timing of macros targeted to <b>pdftex</b> or <b>pdflatex,</b> you can use <b>pdftexprof</b> or <b>pdflatexprof.</b></p>

<p>The TeX profiler's handling of its command-line arguments is similar to that of the other TeX programs in the <i>web2c</i> implementation.</p>
 <h2>OPTIONS</h2>
<p>This version of the TeX profiler understands the following command line options.</p>
<dl> 
<dt><b>-cnf-line</b><i> string</i></dt> 
<dd>Parse <i>string</i> as a <i>texmf.cnf</i> configuration line. See the Kpathsea manual.</dd> 
<dt><b>-etex</b></dt> 
<dd>Enable the e-TeX extensions. This option is only effective in combination with <b>-ini</b>. See <b><a href="/docs/linux/man/1-etex/">etex</a></b>(1).</dd> 
<dt><b>-file-line-error</b></dt> 
<dd>Print error messages in the form <i>file:line:error</i> which is similar to the way many compilers format them.</dd> 
<dt><b>-no-file-line-error</b></dt> 
<dd>Disable printing error messages in the <i>file:line:error</i> style.</dd> 
<dt><b>-fmt</b><i> format</i></dt> 
<dd>Use <i>format</i> as the name of the format to be used, instead of the name by which the TeX profiler was called or a <i>%&amp;</i> line.</dd> 
<dt><b>-help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-ini</b></dt> 
<dd>Start in <i>INI</i> mode, which is used to dump formats. The <i>INI</i> mode can be used for typesetting, but no format is preloaded, and basic initializations like setting catcodes may be required.</dd> 
<dt><b>-interaction</b><i> mode</i></dt> 
<dd>Sets the interaction mode. The mode can be either <i>batchmode</i>, <i>nonstopmode</i>, <i>scrollmode</i>, and <i>errorstopmode</i>. The meaning of these modes is the same as that of the corresponding \commands.</dd> 
<dt><b>-jobname</b><i> name</i></dt> 
<dd>Use <i>name</i> for the job name, instead of deriving it from the name of the input file.</dd> 
<dt><b>-kpathsea-debug</b><i> bitmask</i></dt> 
<dd>Sets path searching debugging flags according to the bitmask. See the <i>Kpathsea</i> manual for details.</dd> 
<dt><b>-ltx</b></dt> 
<dd>Enable the LaTeX extensions. This option is only effective in combination with <b>-ini</b>. See <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1).</dd> 
<dt><b>-mktex</b><i> fmt</i></dt> 
<dd>Enable mktex<i>fmt</i>, where <i>fmt</i> must be either <i>tex</i>, <i>tfm</i>, <i>fmt</i>, or <i>pk</i>.</dd> 
<dt><b>-no-mktex</b><i> fmt</i></dt> 
<dd>Disable mktex<i>fmt</i>, where <i>fmt</i> must be either <i>tex</i>, <i>tfm</i>, <i>fmt</i>, or <i>pk</i>.</dd> 
<dt><b>-output-directory</b><i> directory</i></dt> 
<dd>Write output files in <i>directory</i> instead of the current directory. Look up input files in <i>directory</i> first, then along the normal search path.</dd> 
<dt><b>-parse-first-line</b></dt> 
<dd>If the first line of the main input file begins with <i>%&amp;</i> parse it to look for a dump name.</dd> 
<dt><b>-no-parse-first-line</b></dt> 
<dd>Disable parsing of the first line of the main input file.</dd> 
<dt><b>-pdf</b></dt> 
<dd>Enable the simulation of common <b>pdftex</b> primitives. This option requires the <b>-ini</b> option and implies the <b>-ltx</b> option. See <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1).</dd> 
<dt><b>-prof</b></dt> 
<dd>Enable profiling as soon as TeX enters the main loop. If tis option it not used, profiling needs to switched on using the \profileon primitive. Profiling can be switched of with the \profileoff primitive.</dd> 
<dt><b>-progname</b><i> name</i></dt> 
<dd>Pretend to be program <i>name</i>. This affects both the format used and the search paths.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>See the Kpathsea library documentation (e.g., the `Path specifications' node) for precise details of how the environment variables are used. The <b>kpsewhich</b> utility can be used to query the values of the variables.</p>
<dl> 
<dt><b>TEXMFOUTPUT</b></dt> 
<dd>Normally, TeX puts its output files in the current directory. If any output file cannot be opened there, it tries to open it in the directory specified in the environment variable TEXMFOUTPUT. There is no default value for that variable. For example, if you say <i>texprof paper</i> and the current directory is not writable and TEXMFOUTPUT has the value <i>/tmp</i>, TeX attempts to create <i>/tmp/paper.log ,</i> <i>/tmp/paper.dvi ,</i> and <i>/tmp/paper.tprof .</i> TEXMFOUTPUT is also checked for input files, as TeX often generates files that need to be subsequently read; for input, no suffixes (such as ``.tex'') are added by default, the input name is simply checked as given.</dd> 
<dt><b>TEXINPUTS</b></dt> 
<dd>Search path for <i>\input</i> and <i>\openin</i> files. This normally starts with ``.'', so that user files are found before system files. An empty path component will be replaced with the paths defined in the <i>texmf.cnf</i> file. For example, set TEXINPUTS to &quot;.:/home/user/tex:&quot; to prepend the current directory and ``/home/user/tex'' to the standard search path.</dd> 
<dt><b>TEXFORMATS</b></dt> 
<dd>Search path for format files.</dd> 
<dt><b>TFMFONTS</b></dt> 
<dd>Search path for font metric (<i>.tfm</i>) files.</dd> 
<dt><b>SOURCE_DATE_EPOCH</b></dt> 
<dd>If set, its value, taken to be in epoch-seconds, will be used for the creation date and as the reference moment for the time related primitives of LaTeX. This is useful for making reproducible builds.</dd> 
<dt><b>FORCE_SOURCE_DATE</b></dt> 
<dd>If set to the value &quot;1&quot;, the time-related TeX primitives (<i>\year</i>, <i>\month</i>, <i>\day</i>, <i>\time</i>) are also initialized from the value of SOURCE_DATE_EPOCH. This is not recommended if there is any viable alternative.</dd>
</dl>
<p>Many, many more environment variables may be consulted related to path searching. See the Kpathsea manual.</p> <h2>FILES</h2>
<p>The location of the files mentioned below varies from system to system. Use the <b>kpsewhich</b> utility to find their locations.</p>
<dl> 
<dt><i>*.tfm</i></dt> 
<dd>Metric files for TeX's fonts.</dd> 
<dt><i>*.fmt</i></dt> 
<dd>Predigested TeX format files.</dd> 
<dt><i>*.pk *.pfb</i></dt> 
<dd>Font files used by TeX.</dd>
</dl> <h2>NOTES</h2>
<p>This manual page is not meant to be exhaustive. The complete documentation for the TeX profiler can be found in <i>texprof.pdf</i>. Further information can be found in the manual of the <i>Kpathsea library</i>.</p> <h2>BUGS</h2>
<p>This version of the TeX profiler does not implement all of the primitives that pdftex provides, and further, it will not produce the same side effects.</p> <h2>AVAILABILITY</h2>
<p>The TeX profiler should compile on a large variety of machine architectures and operating systems. The function to obtain timing information id POSIX specific.</p>
<p>The sources of the TeX profiler are hosted at <b>https://github.com/ruckertm/HINT</b></p> <h2>SEE ALSO</h2>
<p><b>texprofiler</b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1), <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1),<b>and</b> <b><a href="/docs/linux/man/1-kpsewhich/">kpsewhich</a></b>(1).</p> <h2>AUTHORS</h2>
<p>The primary author of the TeX profiler is Martin Ruckert, with eTeX extensions by Peter Breitenlohner, LaTeX extensions by Thierry Laronde, and the kpathsearch library by Karl Berry.</p>
<p>TeX was designed by Donald E. Knuth, who implemented it using his Web system for Pascal programs.</p>
<p>Many, many more contributed to the typesetting system now known as TeX; far too many to name all of them here.</p>
