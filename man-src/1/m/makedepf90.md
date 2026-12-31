---

title: "makedepf90(1)"
name: "makedepf90"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makedepf90/"
description: "makedepf90 – creates Makefile dependency list for Fortran source files."
---

<p>makedepf90 – creates Makefile dependency list for Fortran source files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>makedepf90 [-h] [-V] [-W|-Wmissing] [-Wconfused] [-m fmt] [-u modulename] [-d file] [-r rule] [-R file rule] [-fixed|-free] [-o name-of-executable] [-coco] [-D NAME] [-b|-B path] [-I PATH1:PATH2:...] [-nosrc] sourcefile(s)</code></pre><h2>DESCRIPTION</h2>
<p><i>makedepf90</i> is a program for automatic creation of dependency lists and compilation rules for Makefiles.</p>
<p>The original idea was to provide the same functionality for Fortran as</p> <p>gcc -MM *.c</p> <p>does for C. Nowadays makedepf90 actually supersedes this functionality, making me wonder if I should extend makedepf90 to support C and C++ too ;-).</p>
<p><i>makedepf90</i> supports both <b>modules</b>, <b>include</b>:s, <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) <b>#include</b>:s, <b>f90ppr</b>(1) <b>$include</b>:s and <b>coco</b>(1) <b>??includes</b> and set-files.</p>
<p><i>makedepf90</i> reads Fortran source files given on the command line, and writes a dependency list to stdout; for every file it writes a line with the following format:</p> <p><i>targets</i> : <i>prerequisites</i></p> <p><i>Targets</i> are the files that will be the result of compiling the file with the <b>-c</b> option, and <i>prerequisites</i> are files that are needed to compile the file. In addition, <i>makedepf90</i> can optionally create the dependency line and make-rule needed to link the final executable.</p> <h3>Fortran dependencies</h3>
<p>The files needed to compile a file, i.e the <i>prerequisites</i> of the file are:</p>
<dl> 
<dt><b>—</b></dt> 
<dd>The source file itself</dd> 
<dt><b>—</b></dt> 
<dd>Files with interface information about USEd modules, created by the compiler while compiling the modules (often named <i>modulename</i>.mod or something similar, hereafter called <i>mod-files</i>).</dd> 
<dt><b>—</b></dt> 
<dd>Include-files (including files included and mod-files of modules USEd from these include-files).</dd> 
<dt><b>—</b></dt> 
<dd><b>Coco</b> set-files, if <b>coco</b>(1) is being used and set-files exist.</dd>
</dl>
<p>Since different compilers use different naming conventions for the mod-files, listing them in the dependency list results in non-portable makefiles. Therefore it's common practise to list the object file (<i>filename</i>.o) corresponding to the sourcefile containing the USEd modules instead. This is the default behaviour of <i>makedepf90</i>. To change this, use the <b>-m</b> option (e.g <b>-m</b> <b>&quot;%m.mod&quot;</b> if your compiler names the mod files <i>modulename</i>.mod)</p>
<p>Include files not found in the working directory will not be listed in the dependency list, assuming they are part of a (seldom changing) library not part of the program. Neither will mod-files of modules whose definitions aren't found be listed by the same reason.</p>
 <h2>OPTIONS</h2>
<p>These options may be given anywhere, in any order, on the command line. Space between an option and its argument is optional. Options may not be grouped (<b>-hW</b> is not the same thing as <b>-h -W</b>).</p>
<dl> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Print a short help message to stdout and quit.</dd> 
<dt><b>-V</b> or <b>--version</b></dt> 
<dd>Print version and copyright information to stdout and quit</dd> 
<dt><b>-W</b> or <b>-Wmissing</b></dt> 
<dd>Print warnings about missing modules and include files</dd> 
<dt><b>-Wconfused</b></dt> 
<dd>Print warnings when confused (either because of bugs in makedepf90 itself, or because of wierd things in your source files). If makedepf90 misses some dependencies, or do other wierd things, this option might give some idea on whats going on.</dd> 
<dt><b>-m</b><i> fmt</i></dt> 
<dd>Tell <i>makedepf90</i> that mod-files will have names of the format <i>fmt</i>. <i>fmt</i> may contain the modifiers <b>%f</b> for <i>filename</i> (without file name .suffix), <b>%m</b> for <i>modulename</i> (in lowercase), <b>%M</b> for <i>MODULENAME</i> (in uppercase) and <b>%%</b> for '%'. Default is &quot;%f.o&quot;.</dd> 
<dt><b>-u</b><i> modulename</i></dt> 
<dd>Ignore all modules named <i>modulename</i>.</dd> 
<dt><b>-d</b><i> file</i></dt> 
<dd>Make all targets dependent on <i>file</i>.</dd> 
<dt><b>-r</b><i> rule</i></dt> 
<dd>Add <i>rule</i> (indented by a tab) to all dependency lines except lines given rule(s) with the <b>-R</b> option.</dd>
</dl>

<p><i>rule</i> may contains the following modifiers: <b>%f</b> for the name of the source file (without suffix) the dependency line is created for, and <b>%%</b> for '%'.</p>
<dl> 
<dt><b>-R</b><i> 'pattern' 'rule'</i></dt> 
<dd>Compile files matching the shell pattern <i>pattern</i> using the rule <i>rule</i>. In <i>pattern</i>, the following wildcards can be used: <b>*</b> = any number of any characters, <b>?</b> = any character and <b>[abc]</b> = any of <b>a</b>, <b>b</b> or <b>c</b>. Note that the patter-matching is to be performed by <i>makedepf90</i>, not the shell. Therefore <i>pattern</i> should be enclosed in quotes (<b>&quot;</b> or <b>'</b>). For <i>rule</i> applies the same rules as for <b>-r</b> above.</dd>
</dl>

<p>Note that there is a subtle difference between &quot;<b>-r</b> <i>rule</i>&quot; and &quot;<b>-R</b> '*' <i>rule</i>&quot;. In the former case <i>rule</i> will be applied only to lines not given any rule using <b>-R</b>, while in the latter case, <i>rule</i> will be applied to <i>all</i> lines.</p>
<dl> 
<dt><b>-fixed</b> / <b>-free</b></dt> 
<dd>Treat the files as fixed/free source format. If both options are given, the latter is used. Default: Files with suffixes <b>.f, .F, .for, .FOR </b>or<b> .ftn</b> are treated as fixed format and <b>.f90, .F90, .f95 </b>or<b> .F95</b> are treated as free format.</dd> 
<dt><b>-o</b><i> name</i></dt> 
<dd>This option will cause <i>makedepf90</i> to define the Makefile macro <b>FOBJ</b>=<i>objectfiles</i>, and a dependency line + rule for the final linking process to create the executable <i>name</i>. To set the linking rule, use the option <b>-l</b>.</dd> 
<dt><b>-l</b><i> rule</i></dt> 
<dd>Use <i>rule</i> when linking the executable. The default is <br/> <b>$(FC) -o $@ $(FFLAGS) $(LDFLAGS) $(FOBJ) $(LIBS)</b>. <br/> This option has no effect unless <b>-o</b> is used.</dd> 
<dt><b>-coco</b></dt> 
<dd>Look for <b>coco</b>(1) set-files (<b>coco</b> ??include:s are supported automatically). This option implies <b>-free</b>.</dd> 
<dt><b>-D</b><i> NAME</i></dt> 
<dd>Define the pre-processor symbol <i>NAME</i>.</dd> 
<dt><b>-b</b><i> path</i></dt> 
<dd>Dependency tree and link rule will assume objects are placed in <i>path</i>. This is useful if the build places object files in a different directory than the source files.</dd> 
<dt><b>-B</b><i> path</i></dt> 
<dd>Dependency tree and link rule will assume objects are placed in <i>path</i> using the same directory structure as the source files. This is useful if the build places object files in a different directory than the source files and the source directory structure is needed to avoid object name collisions.</dd> 
<dt><b>-I</b><i> list-of-paths</i></dt> 
<dd>Look for source/include files in the <i>list-of-paths</i>, if not found in current working directory. Here, <i>list-of-paths</i> is a colon separated list of path names.</dd> 
<dt><b>-nosrc</b></dt> 
<dd>Don't list the source file among the prerequisites.  </dd>
</dl> <h2>EXAMPLES</h2> <h3>Basic Usage</h3>
<p>Here's an example of basic <i>makedepf90</i> usage together with <b><a href="/docs/linux/man/1-make/">make</a></b>(1). Create a file named <b>Makefile</b> with the following contents:</p>
<p>----------------------</p>
<p> <br/> # FC = the compiler to use <br/> FC=f90</p>
<p> <br/> # Compiler options <br/> FFLAGS=-O</p>
<p> <br/> # List libraries used by the program here <br/> LIBS=</p>
<p> <br/> # Suffix-rules: Begin by throwing away all old suffix- <br/> # rules, and then create new ones for compiling <br/> # *.f90-files. <br/> .SUFFIXES: <br/> .SUFFIXES: .f90 .o</p>
<p> <br/> .f90.o: <br/> $(FC) -c $(FFLAGS) $&lt;</p>
<p> <br/> # Include the dependency-list created by makedepf90 below <br/> include .depend</p>
<p> <br/> # target 'clean' for deleting object- *.mod- and other <br/> # unwanted files <br/> clean: <br/> rm -f *.o *.mod core</p>
<p> <br/> # Create a dependency list using makedepf90. All files <br/> # that needs to be compiled to build the program, <br/> # i.e all source files except include files, should <br/> # be given on the command line to makedepf90. <br/> # <br/> # The argument to the '-o' option will be the name of the <br/> # resulting program when running 'make', in this case <br/> # 'foobar' <br/> depend .depend: <br/> makedepf90 -o foobar *.f90 &gt; .depend</p>
<p>-----------------------</p>
<p>(Note that all the indented lines should be indented with tabs, not spaces)</p>
<p>With this makefile, the command <b>make</b> should perform all the commands needed to compile and link the program <i>foobar</i> out of all *.f90 files in the working directory.</p>
<p>The dependency list <i>.depend</i> will be (re)created if <i>.depend</i> doesn't exist, or if the command <b>make depend</b> is run. This should be done every time changes has been made to the program that affect the dependencies of the files (e.g if new source files has been added to the project).</p> <h3>Example With Coco</h3>
<p>If you are using a pre-processor, things might get more complicated. If you are lucky, your compiler supports your pre-processor and runs it on your code automatically, but if it doesn't, you have to give the commands to run the pre-processor yourself. Below is an example of an Makefile for <b>coco</b>(1)-users.</p>
<p>----------------------- <br/> FC=f90 <br/> FFLAGS=-O <br/> PREPROCESSOR=coco</p>
<p> <br/> .SUFFIXES: <br/> .SUFFIXES: .f .f90 .o</p>
<p> <br/> # Files ending in .f90 are compiled directly ... <br/> .f90.o: <br/> $(FC) -c $(FFLAGS) $&lt;</p>
<p> <br/> # ... while those ending in .f are preprocessed first. <br/> .f.o: <br/> $(PREPROCESSOR) $*; $(FC) -c $(FFLAGS) $*.f90</p>

<p> <br/> include .depend</p>
<p> <br/> clean: <br/> rm -f *.o *.mod core</p>
<p> <br/> depend .depend: <br/> makedepf90 -coco -o foobar *.f90 *.f &gt; .depend</p>
<p>-----------------------</p>
<p><b>NOTE:</b> Some implementations of <b><a href="/docs/linux/man/1-make/">make</a></b>(1) will not execute any commands — not even <b>make depend</b> — with the Makefiles above unless there exists a file named <i>.depend</i>. To overcome this problem, either run <i>makedepf90</i> manually, or begin by creating an empty <i>.depend</i> file with the command <b>touch .depend</b>.</p>
 <h2>DIAGNOSTICS</h2>
<p>Most error and warning messages are self explanatory, but some of them might need some further explanations:</p>
<dl> 
<dt><b>WARNING: recursion limit reached in file </b><i>filename</i></dt> 
<dd>When recursively parsing include files, makedepf90 has reached the recursion limit. Possible reasons are: either you have some <i>really</i> complicated systems of include files, or you have recursive includes (e.g an include file that includes itself). In the latter case; fix it, your Fortran compiler will not like it either.  </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Makedepf90's support for pre processor conditionals and macro expension (#if:s, #define:s etc) is rather weak, but should work well enough for most cases.</p>
<p>The include file search algorithm is broken. I may fix it some day.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-make/">make</a></b>(1), <b>f90</b>(1), <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1), <b>fpp</b>(1), <b>f90ppr</b>(1), <b>coco</b>(1)</p>
<p>The makedepf90 web site is found at <br/> http://www.iki.fi/erik.edelmann/makedepf90</p>

 <h2>COPYING</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
 <h2>AUTHOR</h2>
<p>Erik Edelmann &lt;Erik.Edelmann@iki.fi&gt;</p>
