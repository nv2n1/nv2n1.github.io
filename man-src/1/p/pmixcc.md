---
title: "pmixcc(1)"
name: "pmixcc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmixcc/"
description: "pmixcc – PMIx wrapper compiler"
---

<p>pmixcc – PMIx wrapper compiler</p> <h2>SYNTAX</h2>
<p><b>pmixcc [--showme | --showme:compile | --showme:link] ...</b></p> <h2>OPTIONS</h2>
<p>The options include:</p> <dl> 
<dt>•</dt> 
<dd><b>--showme</b>: This option comes in several different variants (see below). None of the variants invokes the underlying compiler; they all provide information on how the underlying compiler would have been invoked had <b>--showme</b> not been used. The basic <b>--showme</b> option outputs the command line that would be executed to compile the program. <p><b>Note:</b></p> </dd>
</dl> <p>If a non-filename argument is passed on the command line, the <b>--showme</b> option will <i>not</i> display any additional flags. For example, both <b>&quot;pmixcc --showme</b> and <b>pmixcc --showme my_source.c</b> will show all the wrapper-supplied flags. But <b>pmixcc</b> <b>--showme -v</b> will only show the underlying compiler name and <b>-v</b>.</p><ul> <li><b>--showme:compile</b>: Output the compiler flags that would have been supplied to the underlying compiler.</li> <li><b>--showme:link</b>: Output the linker flags that would have been supplied to the underlying compiler.</li> <li><b>--showme:command</b>: Outputs the underlying compiler command (which may be one or more tokens).</li> <li><b>--showme:incdirs</b>: Outputs a space-delimited (but otherwise undecorated) list of directories that the wrapper compiler would have provided to the underlying compiler to indicate where relevant header files are located.</li> <li><b>--showme:libdirs</b>: Outputs a space-delimited (but otherwise undecorated) list of directories that the wrapper compiler would have provided to the underlying linker to indicate where relevant libraries are located.</li> <li><b>--showme:libs</b> Outputs a space-delimited (but otherwise undecorated) list of library names that the wrapper compiler would have used to link an application. For example: <b>pmix util</b>.</li> <li><b>--showme:version</b>: Outputs the version number of PMIx.</li> <li><b>--showme:help</b>: Output a brief usage help message.</li>
</ul><p>See the man page for your underlying compiler for other options that can be passed through pmixcc.</p> <h2>DESCRIPTION</h2>
<p>Conceptually, the role of these commands is quite simple: transparently add relevant compiler and linker flags to the user’s command line that are necessary to compile / link PMIx-based programs, and then invoke the underlying compiler to actually perform the command.</p>
<p>As such, these commands are frequently referred to as “wrapper” compilers because they do not actually compile or link applications themselves; they only add in command line flags and invoke the back-end compiler.</p> <h2>OVERVIEW</h2>
<p><b>pmixcc</b> is a convenience wrapper for the underlying C compiler. Translation of a PMIx-based program requires the linkage of the PMIx-specific libraries which may not reside in one of the standard search directories of <b><a href="/docs/linux/man/1-ld/">ld</a>(1)</b>. It also often requires the inclusion of header files what may also not be found in a standard location.</p>
<p><b>pmixcc</b> passes its arguments to the underlying C compiler along with the <b>-I</b>, <b>-L</b> and <b>-l</b> options required by PMIx-based programs.</p>
<p>The PMIx Team <i>strongly</i> encourages using the wrapper compiler instead of attempting to link to the PMIx library manually. This allows the specific implementation of PMIx to change without forcing changes to linker directives in users’ Makefiles. Indeed, the specific set of flags and libraries used by the wrapper compiler depends on how PMIx was configured and built; the values can change between different installations of the same version of PMIx.</p>
<p>Indeed, since the wrappers are simply thin shells on top of an underlying compiler, there are very, very few compelling reasons <i>not</i> to use PMIx’s wrapper compiler. When it is not possible to use the wrapper directly, the <b>--showme:compile</b> and <b>--showme:link</b> options should be used to determine what flags the wrapper would have used. For example:</p> 
<pre>shell$ cc -c file1.c `pmixcc --showme:compile`
shell$ cc -c file2.c `pmixcc --showme:compile`
shell$ cc file1.o file2.o `pmixcc --showme:link` -o my_program
</pre>
<h2>FILES</h2>
<p>The strings that the wrapper compiler inserts into the command line before invoking the underlying compiler are stored in a text file created by PMIx and installed to <b>$pkgdata/pmixcc-wrapper-data.txt</b>, where:</p> <ul> <li><b>$pkgdata</b> is typically <b>$prefix/share/pmix</b></li> <li><b>$prefix</b> is the top installation directory of PMIx</li>
</ul><p>It is rarely necessary to edit this file, but it can be examined to gain insight into what flags the wrapper is placing on the command line.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>By default, the wrapper uses the compiler that was selected when PMIx was configured. This compiler was either found automatically by PMIx’s “configure” script, or was selected by the user via the <b>CC</b> environment variable before <b>configure</b> was invoked. Additionally, other arguments specific to the compiler may have been selected by configure.</p>
<p>These values can be selectively overridden by either editing the text files containing this configuration information (see the FILES section), or by setting selected environment variables of the form <b>pmix_value</b>.</p>
<p>Valid value names are:</p> <ul> <li><b>CPPFLAGS</b>: Flags added when invoking the preprocessor</li> <li><b>LDFLAGS</b>: Flags added when invoking the linker</li> <li><b>LIBS</b>: Libraries added when invoking the linker</li> <li><b>CC</b>: C compiler</li> <li><b>CFLAGS</b>: C compiler flags</li>
</ul><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
