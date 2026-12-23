---

title: "initex(1)"
name: "initex"
section: "1"
letter: "i"
url: "/docs/linux/man/1-initex/"
description: "tex, initex – text formatting and typesetting"
---

<p>tex, initex – text formatting and typesetting</p> <h2>SYNOPSIS</h2>
<pre><code>tex [options] [&amp;format] [
    file [ more-input ] | [ \more-input ]</code></pre><h2>DESCRIPTION</h2>
<p>Run the TeX typesetter on <i>file</i>[.tex], usually creating <i>file.dvi</i>. If the file argument has no extension, &quot;.tex&quot; will be appended to it.</p>
<p>The normal usage is to run</p>
<div>tex paper</div>
<p>to process <i>paper.tex</i> with TeX. The name <i>paper</i> will be the so-called &quot;jobname&quot;, and is used in forming output filenames. If TeX doesn't get a filename in the first line, the jobname is <i>texput</i>. When looking for a file, TeX looks for the name with and without the default extension (<i>.tex</i>) appended, unless the name already contains that extension. If <i>paper</i> is the jobname, a log of error messages, with rather more detail than normally appears on the screen, will be written to <i>paper.log</i>, and the output file will be <i>paper.dvi</i>. The <b>--jobname</b> option sets the jobname explicitly.</p>
<p>TeX formats the interspersed text and commands contained in the input and outputs a so-called <i>DVI</i> file, which is short for <i>DeVice Independent</i>. DVI files are a device-independent binary representation of the pages in the output document. They can be displayed online (e.g., <b><a href="/docs/linux/man/1-xdvi/">xdvi</a></b>(1)), translated to PDF (<b><a href="/docs/linux/man/1-dvipdfmx/">dvipdfmx</a></b>(1)), PostScript (<b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1)), or otherwise manipulated. Other engines (<b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1), <b><a href="/docs/linux/man/1-luatex/">luatex</a></b>(1)), descendants of original TeX, can output PDF directly.</p>
<p>TeX's capabilities and language are described in many places (see the references), including Donald Knuth's original book, <i>The TeXbook</i>. TeX is normally used with a large body of precompiled macros, called a format. Knuth's original format is named <i>plain</i>. Other formats, notably <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), are much larger, but still implemented entirely as TeX macros.</p>
<p><b>Command line processing</b></p>
<p>To process the command line, after first reading any <i>option</i>(s) (listed below), if the first non-option argument does not begin with an escape character (normally a backslash), TeX internally prepends <b>\input</b> to the non-option arguments. Whether the <b>\input</b> was prepended or not, TeX then processes the text as normal TeX input, including macro expansion.</p>
<p>With no non-option arguments, TeX gives you a <b>**</b> interactive prompt; whatever text you enter is processed in exactly the same way as non-option command line arguments.</p>
<p>Examples:</p>
<dl> 
<dt><b>tex foo</b></dt> 
<dd>executes &quot;\input foo&quot;.</dd> 
<dt><b>tex foo bar</b></dt> 
<dd>executes &quot;\input foo bar&quot;, which inputs <i>foo.tex</i> and then typesets the string &quot;bar&quot;.</dd> 
<dt><b>tex \\end</b></dt> 
<dd>executes \end; here the double backslash is one common way of escaping the backslash for the shell. TeX must see only one backslash.</dd>
</dl>
<p>To reiterate, the text of an input filename, as well as any text following a filename, is subject to TeX's macro expansion. As a result, a ~ character is normally not usable within a filename, since ~ is conventionally defined to be an active character that expands into several primitive tokens, which can't be part of a filename. You can usually use \string~ to get a literal ~ character. More on input filenames: https://tug.org/texinfohtml/web2c.html#Input-filenames</p>
<p><b>Format (.fmt) selection</b></p>
<p>With an argument <b>&amp;</b><i>format</i>, TeX reads the set of precompiled commands contained in the (binary) file <i>format</i>.fmt instead of the default tex.fmt (searched for using the TEXFORMATS path; see environment section below). This is sometimes more convenient than the <b>-fmt</b> <i>format</i> option, which is equivalent.</p>
<p>The TeX implementation in TeX Live (a.k.a. Web2C) looks at its command line to find the name it was invoked as. When called as <b>initex</b> (or when the <b>-ini</b> option is given, which is equivalent) it can be used to precompile macros into a <i>.fmt</i> file. When called as <b>virtex</b> it will use the <i>plain</i> format. Nowadays, if either or both of the executables <b>initex</b> and <b>virtex</b> exist, they are symbolic links to the <b>tex</b> executable; the <b>virtex</b> symlink is not made by default in TeX Live.</p>
<p>When invoked as any other name, TeX will use that name as the name of the format to use. Most notably, when invoked as <b>tex</b> the format file <i>tex.fmt</i> is read, which is identical to the <i>plain</i> format. The commands defined by the <i>plain</i> format are described in Appendix B of <i>The TeXbook</i>, among other places (see references below). The other TeX engines follow the same convention; for example, the <b>latex</b> command is a symlink to the <b>pdftex</b> binary, and reads <i>latex.fmt</i>.</p>
<p>This implementation of TeX can look in the first line of the file <i>paper.tex</i> to see if it begins with the magic two-character sequence <i>%&amp;</i>. If the first line begins with <b>%&amp;</b><i>format</i> <b>-translate-file</b><i> tcxname</i> then TeX will use the named format and (if specified) translation table <i>tcxname</i> to process the source file. Either the format name or the <b>-translate-file</b> specification may be omitted, but not both. This overrides the format selection based on the name by which the program is invoked. The <b>-parse-first-line</b> option or the <i>parse_first_line</i> configuration variable controls whether this behavior is enabled. It is disabled for the original TeX, and enabled for all other engines.</p>
<p><b>Input encodings</b></p>
<p>TeX, predating Unicode as it does, reads input byte by byte, and has no native recognition for UTF-8 or any other encoding. This is also the case for pdfTeX. However, to a large extent, UTF-8 can be parsed at the TeX macro level, and packages have been developed for this. For native recognition of Unicode, the engines <b><a href="/docs/linux/man/1-luatex/">luatex</a></b>(1) and <b><a href="/docs/linux/man/1-xetex/">xetex</a></b>(1) are available, with corresponding formats.</p>
<p><b>Error handling</b></p>
<p>TeX's error messages can be rather unfortunately cryptic. As general advice, sometimes only the first error matters, so it's worth trying to fix that first. Cutting down the input file can be helpful if mysteries remain. For more advice, including on a few specific problems: https://texfaq.org/index#errors</p>
<p>A convenient file in most distributions is <i>null.tex</i>, containing nothing. When TeX can't find a file it thinks you want to input, it keeps asking you for another filename; responding &quot;null&quot; gets you out of the loop if you don't want to input anything. You can also type your EOF character (usually control-D).</p>
<p>When TeX reports an error, by default it puts you into an interactive dialog with a ? prompt. Responding with another ? shows you the available responses, for example, <i>x</i> quits immediately. The <i>e</i> response to TeX's error prompt causes the system default editor to start up at the current line of the current file. The environment variable TEXEDIT can be used to change the editor used. It may contain a string with &quot;%s&quot; indicating where the filename goes and &quot;%d&quot; indicating where the decimal line number (if any) goes. For example, a TEXEDIT string specifying emacs to be run can be set like this (in Bourne shell syntax):</p>
<div>TEXEDIT=&quot;emacs +%d %s&quot;; export TEXEDIT</div>
<p>To debug problems with finding files, see the <b>--kpathsea-debug</b> option below.</p> <h2>OPTIONS</h2>
<p>TeX (in TeX Live and Web2C) understands the following command line options. Most of these options are also supported by the derived engines.</p>
<p>Options can be started with either - or --; in this and other documentation, we use &quot;-&quot; and &quot;--&quot; interchangeably. Options can be separated from their values with either an = character or whitespace. Put filenames or other non-options that start with a dash after an option --. All the programs in the TeX family (and many non-TeX programs; this command-line parsing comes originally from the GNU <a href="/docs/linux/man/3-getopt_long_only/">getopt_long_only</a>(3) library function) follow these conventions.</p>
<p>In TeX and the other engines, all options must precede any non-option arguments, due to the peculiarities of TeX's first-line parsing described above. For the TeX utilities, options and non-options can be given in any order.</p>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-cnf-line</b><i> string</i></dt> 
<dd>Parse <i>string</i> as a <i>texmf.cnf</i> configuration line. See the Kpathsea manual.</dd> 
<dt><b>-enc</b></dt> 
<dd>Enable the encTeX extensions. This option is only effective in combination with <b>-ini</b>. For documentation of the encTeX extensions see http://www.olsak.net/enctex.html.</dd> 
<dt><b>-[no-]file-line-error</b></dt> 
<dd>Print error messages in the form <i>file:line:error</i> which is similar to the way many other compilers format them. By default, or with <b>-no-</b>, TeX's default error format is used, usually starting with an ! character.</dd> 
<dt><b>-file-line-error-style</b></dt> 
<dd>This is the old name of the <b>-file-line-error</b> option.</dd> 
<dt><b>-fmt</b><i> format</i></dt> 
<dd>Use <i>format</i> as the name of the format to be used, instead of the name by which TeX was called or a <i>%&amp;</i> line. (See above and below for more on formats.)</dd> 
<dt><b>-halt-on-error</b></dt> 
<dd>Exit with an error code when an error is encountered during processing.</dd> 
<dt><b>-ini</b></dt> 
<dd>Start in <i>INI</i> mode, which is used to dump formats. The <i>INI</i> mode can be used for typesetting, but no format is preloaded, and basic initializations like setting catcodes may be required.</dd> 
<dt><b>-interaction</b><i> mode</i></dt> 
<dd>Sets the interaction mode. The mode can be either <i>batchmode</i>, <i>nonstopmode</i>, <i>scrollmode</i>, and <i>errorstopmode</i>. The meaning of these modes is the same as that of the corresponding \commands.</dd> 
<dt><b>-ipc</b></dt> 
<dd>Send DVI output to a socket as well as the usual output file. Whether this option is available is the choice of the installer.</dd> 
<dt><b>-ipc-start</b></dt> 
<dd>As <b>-ipc</b>, and starts the server at the other end as well. Whether this option is available is the choice of the installer.</dd> 
<dt><b>-jobname</b><i> name</i></dt> 
<dd>Use <i>name</i> for the job name, instead of deriving it from the name of the input file. (See above.)</dd> 
<dt><b>-kpathsea-debug</b><i> bitmask</i></dt> 
<dd>Sets path searching debugging flags according to the bitmask. See the <i>Kpathsea</i> manual for details: https://tug.org/texinfohtml/kpathsea.html#Debugging</dd> 
<dt><b>-[no-]mktex</b><i> fmt</i></dt> 
<dd>Enable (disable) mktex<i>fmt</i>, where <i>fmt</i> must be <i>fmt</i>, <i>tex</i>, or <i>tfm</i>. See the Kpathsea manual: https://tug.org/texinfohtml/kpathsea.html#mktex-scripts</dd> 
<dt><b>-mltex</b></dt> 
<dd>Enable MLTeX (Multi-lingual TeX) extensions. Only effective in combination with <b>-ini</b>. More info: https://tug.org/texinfohtml/web2c.html#MLTeX</dd> 
<dt><b>-output-comment</b><i> string</i></dt> 
<dd>Use <i>string</i> for the <i>DVI</i> file comment instead of the date.</dd> 
<dt><b>-output-directory</b><i> directory</i></dt> 
<dd>Write output files in <i>directory</i> instead of the current directory. Look up input files in <i>directory</i> first, then along the normal search path. See also the description below of the TEXMFOUTPUT environment variable.</dd> 
<dt><b>-[no-]parse-first-line</b></dt> 
<dd>Enable (or disable) checking the first line of the main input file for <i>%&amp;</i> and, if so, parsing it to look for a format name or a <b>-translate-file</b> option.</dd> 
<dt><b>-progname</b><i> name</i></dt> 
<dd>Pretend to be program <i>name</i> for purposes of Kpathsea lookups. This affects both the format used and the search paths.</dd> 
<dt><b>-recorder</b></dt> 
<dd>Enable the filename recorder. This outputs a machine-readable trace of all files opened for input and output in a file with the usual jobname and extension <i>.fls</i>.</dd> 
<dt><b>-[no-]shell-escape</b></dt> 
<dd>Allow (or disallow) documents to execute arbitrary shell commands via the <b>\write18{</b><i>command</i><b>}</b> construct. This feature is normally restricted for security reasons to a very few known-safe programs. You should use this option, which enables execution of any command at all, only for trusted documents. More on shell escapes: https://tug.org/texinfohtml/web2c.html#Shell-escapes</dd> 
<dt><b>-src-specials</b></dt> 
<dd>Insert source specials into the dvi file. This is used for <b><a href="/docs/linux/man/1-synctex/">synctex</a></b>(1). In editors that support SyncTeX, you can click in the output window and get back to the corresponding location in the source.</dd> 
<dt><b>-src-specials</b><i> where</i></dt> 
<dd>Insert source specials in certain places of the <i>DVI</i> file; <i>where</i> is a comma-separated value list: <i>cr</i>, <i>display</i>, <i>hbox</i>, <i>math</i>, <i>par</i>, <i>parent</i>, or <i>vbox</i>.</dd> 
<dt><b>-translate-file</b><i> tcxname</i></dt> 
<dd>Use the translation table in the file <i>tcxname</i> to set the mapping of input characters and re-mapping of output characters.</dd> 
<dt><b>-default-translate-file</b><i> tcxname</i></dt> 
<dd>Like <b>-translate-file</b> except that a <i>%&amp;</i> line can override this setting.</dd> 
<dt><b>-8bit</b></dt> 
<dd>Make all characters printable by default.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Numerous environment variables can be used to find files. A few are mentioned here, but see the Kpathsea(rch) library documentation (e.g., https://tug.org/texinfohtml/kpathsea.html#TeX-support) for a more comprehensive list, and how they are used. The <b><a href="/docs/linux/man/1-kpsewhich/">kpsewhich</a></b>(1) utility can be used to query the values of the variables. In Kpathsea specifications, &quot;//&quot; means to search subdirectories recursively.</p>
<p>Every variable setting in <i>texmf.cnf</i> can be overridden by the environment variable of the same (or associated) name, as explained tersely at the top of <i>texmf.cnf</i>, and more completely in the Kpathsea documentation.</p>
<dl> 
<dt><b>TEXMFOUTPUT</b></dt> 
<dd>Normally, TeX puts its output files in the current directory. If any output file cannot be opened there, it tries to open it in the directory specified in the environment variable TEXMFOUTPUT. There is no default value for that variable. For example, if you say <i>tex paper</i> and the current directory is not writable, if TEXMFOUTPUT has the value <i>/tmp</i>, TeX attempts to create <i>/tmp/paper.log</i> (and <i>/tmp/paper.dvi</i>, if any output is produced.) TEXMFOUTPUT is also checked for input files, as TeX often generates files that need to be subsequently read; for input, no suffixes (such as &quot;.tex&quot;) are added; the input name is simply checked as given.</dd>
</dl>
<p>If the <b>-output-directory</b> option is given, TeX sets TEXMFOUTPUT in the environment to its value, so that programs invoked by TeX have it available.</p>
<p>More on output file location: https://tug.org/texinfohtml/web2c.html#Output-file-location</p>
<dl> 
<dt><b>TEXINPUTS</b></dt> 
<dd>Search path for <i>\input</i> and <i>\openin</i> files. By default, this starts with . (a period, meaning the current directory as usual), so that user files are found before system files. An empty path component will be replaced with the paths defined in the <i>texmf.cnf</i> file. For example, set TEXINPUTS to &quot;.:/home/user/tex:&quot; to prepend the current directory and &quot;/home/user/tex&quot; to the standard search path.</dd> 
<dt><b>TEXMFDOTDIR</b></dt> 
<dd>In TeX Live's <i>texmf.cnf</i>, TEXINPUTS and other paths don't start literally with &quot;.&quot;, but rather with $TEXMFDOTDIR, which in turn defaults to &quot;.&quot;. This indirection makes it easy to, for example, search the current directory and all its subdirectories for everything: set TEXMFDOTDIR to &quot;.//&quot;.</dd> 
<dt><b>TEXFORMATS</b></dt> 
<dd>Search path for format files (<i>.fmt</i>). They are typically stored under the TEXMFSYSVAR directory. You can find the exact location of <i>tex.fmt</i> (for example) with this kpsewhich invocation: <br/> kpsewhich -engine=/ -all tex.fmt</dd> 
<dt><b>TEXPOOL</b></dt> 
<dd>Search path for TeX's internal strings (<i>.pool</i>); this is only relevant for original TeX; the extended engines all have the strings compiled into the binary.</dd> 
<dt><b>TFMFONTS</b></dt> 
<dd>Search path for font metric (<i>.tfm</i>) files.</dd> 
<dt><b>TEXEDIT</b></dt> 
<dd>Command template for switching to editor (see above). The default, usually <b>vi</b>, is set when TeX is compiled.</dd>
</dl>
<p>Notes for Debian developers: please keep in mind, that this version of the TeX interpreter ignores the <b>SOURCE_DATE_EPOCH</b> variable. Instead the current timestamp is written into the <i>DVI</i> file. If you need a reproducible time stamp, please use any engine based on pdfTeX, e.g., etex, pdftex, latex, pdflatex.</p> <h2>FILES</h2>
<p>The locations of the files mentioned below varies from system to system. Use the <b>kpsewhich</b> utility to find their locations.</p>
<dl> 
<dt><i>texmf.cnf</i></dt> 
<dd>Configuration file. This contains definitions of search paths as well as other configuration parameters like <i>parse_first_line</i>.</dd> 
<dt><i>tex.pool</i></dt> 
<dd>Text file containing TeX's internal strings.</dd> 
<dt><i>*.tfm</i></dt> 
<dd>Metric files for TeX's fonts.</dd> 
<dt><i>*.fmt</i></dt> 
<dd>Predigested TeX format (.fmt) files.</dd> 
<dt><i>$TEXMFMAIN/tex/plain/base/plain.tex</i></dt> 
<dd>The basic macro package described in <i>The TeXbook</i>.</dd> 
<dt><i>$TEXMFMAIN/tex/plain/config/tex.ini</i></dt> 
<dd>The driver file that builds the plain format file, <i>tex.fmt</i>, in TeX Live.</dd>
</dl> <h2>BUGS</h2>
<p>This version of TeX implements a number of extensions, which technically conflict with the definition of original TeX (although almost never make a difference in practice). When such extensions are enabled, the banner printed when TeX starts is changed to print &quot;TeXk&quot; instead of &quot;TeX&quot;.</p>
<p>This version of TeX fails to trap arithmetic overflow when dimensions are added or subtracted. Cases where this occurs are rare, but when it does the program may crash, and/or the generated DVI file will be invalid. Patches to catch such overflow cases would be welcome.</p>
<p>Knuth still accepts new bug reports for TeX, but only reviews them every several years. They are vetted in advance by a small group of experienced volunteers. For a list of submitted reports and other information: https://tug.org/texmfbug.</p>
<p>Naturally, bugs in engines other than original TeX should be directed to their respective mailing lists and maintainers.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mf/">mf</a></b>(1), <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1), <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-luatex/">luatex</a></b>(1), and plenty more. <br/> Donald E. Knuth, <i>The TeXbook</i>, Addison-Wesley. <br/> Leslie Lamport, <i>LaTeX: A Document Preparation System</i>, Addison-Wesley.</p>
<p>Some free documentation on the TeX language: <br/> Petr Olsak, TeX in a Nutshell: https://ctan.org/pkg/tex-nutshell <br/> Plain TeX documentation topic on CTAN: https://ctan.org/topic/tut-plaintex <br/> Victor Eijkhout, <i>TeX By Topic</i>, A TeXnician's reference: https://www.eijkhout.net/tex/tex-by-topic.html <br/> Paul W. Abrahams, Kathryn Hargreaves, Karl Berry, <i>TeX for the Impatient</i>, on TeX, plain TeX, and <b><a href="/docs/linux/man/1-eplain/">eplain</a></b>(1); available in French and Chinese translations: https://ctan.org/pkg/impatient</p>
<p>Some online information: <br/> Getting Started with TeX, LaTeX, and friends, a short web page with selected resources: https://tug.org/begin <br/> David Bausum, TeX primitive control sequences: https://tug.org/utilities/plain/cseq.html <br/> Levels of TeX, briefly describing the various engines and formats: https://tug.org/levels <br/> TeX Live web pages: https://tug.org/texlive <br/> Web2C Texinfo manual and web page: https://tug.org/web2c <br/> Kpathsea Texinfo manual and web page: https://tug.org/kpathsea <br/> Sources for the TeX-world literate programs, as pdf: https://ctan.org/pkg/knuth-pdf <br/> <i>TUGboat</i> (the journal of the TeX Users Group; submissions welcome): https://tug.org/TUGboat</p>
<p>If you find TeX useful, please consider joining or supporting the TeX Users Group, or another user group in your area: <br/> https://tug.org <br/> https://tug.org/usergroups.html</p> <h2>TRIVIA</h2>
<p>TeX, pronounced properly, rhymes with ``blecchhh''. The proper spelling in typewriter-like fonts is ``TeX'' and not ``TEX'' or ``tex''.</p> <h2>AUTHORS</h2>
<p>TeX was created by Donald E. Knuth, who implemented it using his WEB system for Pascal programs. It was ported to Unix at Stanford by Howard Trickey, and at Cornell by Pavel Curtis. The version now included in TeX Live, the current Unix TeX distribution, is generated by the Web2C system originally written by Tomas Rokicki and Tim Morgan.</p>
<p>Bug reports in original TeX (exceedingly rare): https://tug.org/texmfbug <br/> Public mailing list for implementation questions and reports: https://lists.tug.org/tex-k <br/> Public discussion list for TeX Live: https://lists.tug.org/tex-live <br/> Public discussion list for all things TeX (and LaTeX): https://lists.tug.org/texhax</p>
