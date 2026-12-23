---

title: "ctangle(1)"
name: "ctangle"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ctangle/"
description: "ctangle, cweave – translate CWEB to C/C++ and/or TeX"
---

<p>ctangle, cweave – translate CWEB to C/C++ and/or TeX</p> <h2>SYNOPSIS</h2>
<p>ctangle [options] webfile[.w] [{changefile[.ch]|-} [outfile[.c]]]</p><p>cweave [options] webfile[.w] [{changefile[.ch]|-} [outfile[.tex]]]</p><h2>DESCRIPTION</h2>
<p>The <b>ctangle</b> program converts a CWEB source document into a C/C++ program that may be compiled in the usual way. The output file includes <b>#line</b> specifications so that debugging can be done in terms of the CWEB source file.</p>
<p>The <b>cweave</b> program converts the same CWEB file into a TeX file that may be formatted and printed in the usual way. It takes appropriate care of typographic details like page layout and the use of indentation, <i>italics</i>, <b>boldface</b>, etc., and it supplies extensive cross-index information that it gathers automatically.</p>
<p>CWEB allows you to prepare a single document containing all the information that is needed both to produce a compilable C/C++ program and to produce a well-formatted document describing the program in as much detail as the writer may desire. The user of CWEB ought to be familiar with TeX as well as C/C++.</p> <h2>USAGE</h2>
<p>The command line should have one, two, or three names on it. The first is taken as the CWEB input file (and <b>.w</b> is added if there is no extension). If there is a second name, it is a change file (and <b>.ch</b> is added if there is no extension). The change file overrides parts of the CWEB file, as described in the documentation. If there is a third name, it overrides the default name of the output file, which is ordinarily the same as the name of the input file (but on the current directory) with the extension <b>.tex</b>. If you just want to change the output file name, but don’t have a change file to apply, you can use `<b>-</b>' as the second argument.</p> <h2>DIFFERENCES TO ORIGINAL CWEB</h2>
<p>CWEBbin tries hard to be a drop-in replacement for CWEB, so in general you should not notice any differences in invoking the programs nor in the resulting output. There are, however, a few differences worth noting:</p>
<ul> <li>Options <b>--help</b>, <b>--quiet</b>, <b>--verbose</b>, <b>--version</b>, and flags <b>+c</b>, <b>-i</b>, <b>-o</b>, <b>+u</b>, and <b>+lX</b> are new in CWEBbin and TeX Live.</li> <li>Option <b>+lX</b> is accompanied by several wrapper files for <b>cwebmac.tex</b> with translated captions for German (<b>+ld</b>), French (<b>+lf</b>), and Italian (<b>+li</b>).</li> <li>File lookup with the environment variable CWEBINPUTS is extended to permit several, colon-separated, paths; see ENVIRONMENT below.</li> <li>If properly configured, the main programs <b>ctangle</b> and <b>cweave</b> are localized with the “GNU gettext utilities”.</li>
</ul> <h2>OPTIONS</h2>
<p>Options on the command line may be either turned off with `<b>-</b>' (if they are on by default) or turned on with `<b>+</b>' (if they are off by default). In fact, the options are processed from left to right, so a sequence like <b>--verbose -h</b> will only show the <b>banner line</b> (<b>+b</b>) and the <b>progress report</b> (<b>+p</b>), but leave out the <b>happy message</b> (<b>-h</b>).</p>
<p>The first batch of options are common to both <b>ctangle</b> and <b>cweave</b>:</p>
<ul> <li><b>+b</b>: print banner line on terminal</li> <li><b>+h</b>: print success message on completion</li> <li><b>+p</b>: print progress report messages</li> <li><b>+q</b>/<b>-q</b>: shortcut for <b>-bhp</b>; also <b>--quiet</b></li> <li><b>+v</b>/<b>-v</b>: shortcut for <b>+bhp</b>; also <b>--verbose</b> (default)</li> <li><b>+c</b>: check temporary output for changes</li> <li><b>+s</b>: print usage statistics</li> <li><b>--help</b>: display help message and exit</li> <li><b>--version</b>: output version information and exit</li>
</ul>
<p>There are two other options applicable to <b>ctangle</b> only:</p>
<ul> <li><b>+k</b>: keep separators in numeric literals in the output</li> <li><b>+u</b>: transliterate UTF-8 characters in C code</li>
</ul>
<p>There are eight other options applicable to <b>cweave</b> only:</p>
<ul> <li><b>-e</b>: do not enclose C/C++ material in <b>\PB{...}</b></li> <li><b>-f</b>: do not force a newline after every C/C++ statement in output</li> <li><b>-F</b>: do not force a compound statement to start on a new line</li> <li><b>-i</b>: suppress indentation of parameter declarations</li> <li><b>-o</b>: suppress separation of declarations and statements</li> <li><b>-x</b>: omit indices, section names, table of contents</li> <li><b>+lX</b>/<b>-lX</b>: use macros for language <i>X</i> as of <i>X</i><b>cwebmac.tex</b></li> <li><b>+t</b>: treat <b>typename</b> in a template like <b>typedef</b></li>
</ul> <h2>ENVIRONMENT</h2>
<p>The environment variable CWEBINPUTS is used to search for the input files, or the system default if CWEBINPUTS is not set. See <a href="/docs/linux/man/1-tex/">tex</a>(1) for the details of the searching. To avoid conflicts with other programs that also use the CWEBINPUTS environment, you can be more specific and use CWEBINPUTS_cweb for special requirements in CWEB.</p>
<p>If prepared for NLS support, <b>ctangle</b> and <b>cweave</b> use the environment variable TEXMFLOCALEDIR to configure the parent directory where the “GNU gettext utilities” search for translation catalogs.</p>
<p>These variables are preconfigured in TeX Live’s <b>texmf.cnf</b>.</p> <h2>FILES</h2>
<p>The location of the files mentioned below varies from system to system. Use the <b>kpsewhich</b> utility to find their locations.</p>
<ul> <li><b>cwebmac.tex</b>: The default TeX macros <b>\input</b> in the first line of the <b>cweave</b> output file.</li> <li><b>cwebman.tex</b>: The CWEB user manual, available in PDF from <a href="https://ctan.org/pkg/cweb">CTAN</a>.</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>The CWEB System of Structured Documentation: by Donald E. Knuth and Silvio Levy (hardcopy version of <b>cwebman.tex</b> and the source code listings of <b>common.w</b>, <b>ctangle.w</b>, and <b>cweave.w</b>).</li> <li>Literate Programming: by D. E. Knuth.</li> <li>Weaving a Program: by Wayne Sewell.</li>
</ul>
<p>cweb(1), <a href="/docs/linux/man/1-tex/">tex</a>(1), <a href="/docs/linux/man/1-cc/">cc</a>(1)</p> <h2>AUTHORS</h2>
<p>Don Knuth wrote WEB for TeX and Pascal.</p>
<p>Silvio Levy designed and developed CWEB by adapting the WEB conventions to C and by recoding everything in CWEB. Knuth began using CWEB and made further refinements.</p>
<p>Many other helpers are acknowledged in the CWEB manual.</p>
<p>Contemporary development on https://github.com/ascherer/cweb.</p>
