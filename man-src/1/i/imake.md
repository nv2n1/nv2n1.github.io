---

title: "imake(1)"
name: "imake"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imake/"
description: "imake – C preprocessor interface to the make utility"
---

<p>imake – C preprocessor interface to the make utility</p> <h2>SYNOPSIS</h2>
<pre><code>imake [ -Ddefine ] [ -Idir ] [ -Udefine ] [ -Ttemplate ] [ -f filename ] [ -C filename ] [ -s filename ] [ -e ] [ -v ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Imake</i> is used to generate <i>Makefiles</i> from a template, a set of <i>cpp</i> macro functions, and a per-directory input file called an <i>Imakefile</i>. This allows machine dependencies (such as compiler options, alternate command names, and special <i>make</i> rules) to be kept separate from the descriptions of the various items to be built.</p> <h2>OPTIONS</h2>
<p>The following command line options may be passed to <i>imake</i>:</p>
<dl> 
<dt><b>-D<i>define</i></b></dt> 
<dd>This option is passed directly to <i>cpp</i>. It is typically used to set directory-specific variables. For example, the X Window System used this flag to set <i>TOPDIR</i> to the name of the directory containing the top of the core distribution and <i>CURDIR</i> to the name of the current directory, relative to the top.</dd> 
<dt><b>-I<i>directory</i></b></dt> 
<dd>This option is passed directly to <i>cpp</i>. It is typically used to indicate the directory in which the <i>imake</i> template and configuration files may be found.</dd> 
<dt><b>-U<i>define</i></b></dt> 
<dd>This option is passed directly to <i>cpp</i>. It is typically used to unset variables when debugging <i>imake</i> configuration files.</dd> 
<dt><b>-T<i>template</i></b></dt> 
<dd>This option specifies the name of the master template file (which is usually located in the directory specified with <i>-I</i>) used by <i>cpp</i>. The default is <i>Imake.tmpl</i>.</dd> 
<dt><b>-f <i>filename</i></b></dt> 
<dd>This option specifies the name of the per-directory input file. The default is <i>Imakefile</i>.</dd> 
<dt><b>-C <i>filename</i></b></dt> 
<dd>This option specifies the name of the .c file that is constructed in the current directory. The default is <i>Imakefile.c</i>.</dd> 
<dt><b>-s <i>filename</i></b></dt> 
<dd>This option specifies the name of the <i>make</i> description file to be generated but <i>make</i> should not be invoked. If the <i>filename</i> is a dash (-), the output is written to <i>stdout</i>. The default is to generate, but not execute, a <i>Makefile</i>.</dd> 
<dt><b>-e</b></dt> 
<dd>This option indicates the <i>imake</i> should execute the generated <i>Makefile</i>. The default is to leave this to the user.</dd> 
<dt><b>-v</b></dt> 
<dd>This option indicates that <i>imake</i> should print the <i>cpp</i> command line that it is using to generate the <i>Makefile</i>.</dd>
</dl> <h2>HOW IT WORKS</h2>
<p><i>Imake</i> invokes <i>cpp</i> with any <i>-I</i> or <i>-D</i> flags passed on the command line and passes the name of a file containing the following 3 lines:</p>
<pre>		#define IMAKE_TEMPLATE &quot;Imake.tmpl&quot;
		#define INCLUDE_IMAKEFILE &lt;Imakefile&gt;
		#include IMAKE_TEMPLATE
</pre>
<p>where <i>Imake.tmpl</i> and <i>Imakefile</i> may be overridden by the <i>-T</i> and <i>-f</i> command options, respectively.</p>
<p>The IMAKE_TEMPLATE typically reads in a file containing machine-dependent parameters (specified as <i>cpp</i> symbols), a site-specific parameters file, a file defining variables, a file containing <i>cpp</i> macro functions for generating <i>make</i> rules, and finally the <i>Imakefile</i> (specified by INCLUDE_IMAKEFILE) in the current directory. The <i>Imakefile</i> uses the macro functions to indicate what targets should be built; <i>imake</i> takes care of generating the appropriate rules.</p>
<p><i>Imake</i> configuration files contain two types of variables, imake variables and make variables. The imake variables are interpreted by cpp when <i>imake</i> is run. By convention they are mixed case. The make variables are written into the <i>Makefile</i> for later interpretation by <i>make.</i> By convention make variables are upper case.</p>
<p>The rules file (usually named <i>Imake.rules</i> in the configuration directory) contains a variety of <i>cpp</i> macro functions that are configured according to the current platform. <i>Imake</i> replaces any occurrences of the string ``@@'' with a newline to allow macros that generate more than one line of <i>make</i> rules. For example, the macro</p>
<pre> #define      program_target(program, objlist)        @@\
program:        objlist         @@\
        $(CC)  -o  $@  objlist  $(LDFLAGS)
</pre><p>when called with <i>program_target(foo, foo1.o foo2.o)</i> will expand to</p><pre>foo:    foo1.o  foo2.o
        $(CC)  -o  $@  foo1.o  foo2.o  $(LDFLAGS)
</pre>
<p><i>Imake</i> also replaces any occurrences of the word ``XCOMM'' with the character ``#'' to permit placing comments in the Makefile without causing ``invalid directive'' errors from the preprocessor.</p>
<p>Some complex <i>imake</i> macros require generated <i>make</i> variables local to each invocation of the macro, often because their value depends on parameters passed to the macro. Such variables can be created by using an <i>imake</i> variable of the form <b>XVARdef</b><i>n</i>, where <i>n</i> is a single digit. A unique <i>make</i> variable will be substituted. Later occurrences of the variable <b>XVARuse</b><i>n</i> will be replaced by the variable created by the corresponding <b>XVARdef</b><i>n</i>.</p>
<p>On systems whose <i>cpp</i> reduces multiple tabs and spaces to a single space, <i>imake</i> attempts to put back any necessary tabs (<i>make</i> is very picky about the difference between tabs and spaces). For this reason, colons (:) in command lines must be preceded by a backslash (\).</p> <h2>USE WITH THE X WINDOW SYSTEM</h2>
<p>The X Window System used <i>imake</i> extensively up through the X11R6.9 release, for both full builds within the source tree and external software. X has since moved to GNU autoconf and automake for its build system in X11R7.0 and later releases, but still maintains imake for building existing external software programs that have not yet converted.</p>
<p>As mentioned above, two special variables, <i>TOPDIR</i> and <i>CURDIR,</i> are set to make referencing files using relative path names easier. For example, the following command is generated automatically to build the <i>Makefile</i> in the directory <i>lib/X/</i> (relative to the top of the sources):</p>
<pre>	%  ../.././config/imake  -I../.././config  \
		-DTOPDIR=../../.   -DCURDIR=./lib/X
</pre><p>When building X programs outside the source tree, a special symbol <i>UseInstalled</i> is defined and <i>TOPDIR</i> and <i>CURDIR</i> are omitted. If the configuration files have been properly installed, the script <i><a href="/docs/linux/man/1-xmkmf/">xmkmf</a></i>(1) may be used.</p><h2>INPUT FILES</h2>
<p>Here is a summary of the files read by <i>imake</i> as used by X. The indentation shows what files include what other files.</p>
<pre>    Imake.tmpl  generic variables
        site.def        site-specific, BeforeVendorCF defined
        *.cf    machine-specific
            *Lib.rules  shared library rules
        site.def        site-specific, AfterVendorCF defined
        Imake.rules     rules
        Project.tmpl    X-specific variables
            *Lib.tmpl   shared library variables
        Imakefile
            Library.tmpl        library rules
            Server.tmpl server rules
            Threads.tmpl        multi-threaded rules
</pre>
<p>Note that <i>site.def</i> gets included twice, once before the <i>*.cf</i> file and once after. Although most site customizations should be specified after the <i>*.cf</i> file, some, such as the choice of compiler, need to be specified before, because other variable settings may depend on them.</p>
<p>The first time <i>site.def</i> is included, the variable BeforeVendorCF is defined, and the second time, the variable AfterVendorCF is defined. All code in <i>site.def</i> should be inside an #ifdef for one of these symbols.</p> <h2>FILES</h2>
<dl> 
<dt>Imakefile.c</dt> 
<dd>temporary input file for cpp</dd> 
<dt>/tmp/Imf.XXXXXX</dt> 
<dd>temporary Makefile for -s</dd> 
<dt>/tmp/IIf.XXXXXX</dt> 
<dd>temporary Imakefile if specified Imakefile uses # comments</dd> 
<dt>/usr/bin/cpp</dt> 
<dd>default C preprocessor</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-make/">make</a>(1), <a href="/docs/linux/man/1-xmkmf/">xmkmf</a>(1)</p>
<dl> 
<dt>Paul DuBois</dt> 
<dd>imake-Related Software and Documentation, http://www.snake.net/software/imake-stuff/</dd> 
<dt>Paul DuBois</dt> 
<dd>Software Portability with imake, Second Edition, O'Reilly &amp; Associates, 1996.</dd> 
<dt>S. I. Feldman,</dt> 
<dd>Make — A Program for Maintaining Computer Programs</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables may be set, however their use is not recommended as they introduce dependencies that are not readily apparent when <i>imake</i> is run:</p>
<dl> 
<dt><b>IMAKEINCLUDE</b></dt> 
<dd>If defined, this specifies a ``-I'' include argument to pass to the C preprocessor. E.g., ``-I/usr/X11/config''.</dd> 
<dt><b>IMAKECPP</b></dt> 
<dd>If defined, this should be a valid path to a preprocessor program. E.g., ``/usr/local/cpp''. By default, <i>imake</i> will use cc -E or /usr/bin/cpp, depending on the OS specific configuration.</dd> 
<dt><b>IMAKEMAKE</b></dt> 
<dd>If defined, this should be a valid path to a make program, such as ``/usr/local/make''. By default, <i>imake</i> will use whatever <i>make</i> program is found using <i><a href="/docs/linux/man/3-execvp/">execvp</a>(3).</i> This variable is only used if the ``-e'' option is specified.</dd>
</dl> <h2>AUTHOR</h2>
<p>Todd Brunhoff, Tektronix and MIT Project Athena; Jim Fulton, MIT X Consortium</p>
