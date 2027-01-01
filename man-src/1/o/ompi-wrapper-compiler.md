---
title: "ompi-wrapper-compiler(1)"
name: "ompi-wrapper-compiler"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ompi-wrapper-compiler/"
description: "mpicc, mpic++, mpicxx, mpifort, mpijavac – Open MPI wrapper compilers"
---

<p>mpicc, mpic++, mpicxx, mpifort, mpijavac – Open MPI wrapper compilers</p> <h2>SYNTAX</h2>
<p><b>mpicc [--showme | --showme:compile | --showme:link] ...</b></p>
<p><b>mpic++ [--showme | --showme:compile | --showme:link] ...</b></p>
<p><b>mpicxx [--showme | --showme:compile | --showme:link] ...</b></p>
<p><b>mpifort [--showme | --showme:compile | --showme:link] ...</b></p>
<p><b>mpijavac [--showme | --showme:compile | --showme:link] ...</b></p>
<p>The following deprecated commands are also available — but <b>mpifort</b> should be used instead:</p>
<p><b>mpif77 [--showme | --showme:compile | --showme:link] ...</b></p>
<p><b>mpif90 [--showme | --showme:compile | --showme:link] ...</b></p>
<p>On case-sensitive filesystems, the following command will also be available:</p>
<p><b>mpiCC [--showme | --showme:compile | --showme:link] ...</b></p> <h2>OPTIONS</h2>
<p>The options below apply to all of the wrapper compilers:</p> <dl> 
<dt>•</dt> 
<dd><b>--showme</b>: This option comes in several different variants (see below). None of the variants invokes the underlying compiler; they all provide information on how the underlying compiler would have been invoked had <b>--showme</b> not been used. The basic <b>--showme</b> option outputs the command line that would be executed to compile the program. <p><b>Note:</b></p> </dd>
</dl> <p>If a non-filename argument is passed on the command line, the <b>--showme</b> option will <i>not</i> display any additional flags. For example, both <b>&quot;mpicc --showme</b> and <b>mpicc --showme my_source.c</b> will show all the wrapper-supplied flags. But <b>mpicc</b> <b>--showme -v</b> will only show the underlying compiler name and <b>-v</b>.</p><ul> <li><b>--showme:compile</b>: Output the compiler flags that would have been supplied to the underlying compiler.</li> <li><b>--showme:link</b>: Output the linker flags that would have been supplied to the underlying compiler.</li> <li><b>--showme:command</b>: Outputs the underlying compiler command (which may be one or more tokens).</li> <li><b>--showme:incdirs</b>: Outputs a space-delimited (but otherwise undecorated) list of directories that the wrapper compiler would have provided to the underlying compiler to indicate where relevant header files are located.</li> <li><b>--showme:libdirs</b>: Outputs a space-delimited (but otherwise undecorated) list of directories that the wrapper compiler would have provided to the underlying linker to indicate where relevant libraries are located.</li> <li><b>--showme:libs</b> Outputs a space-delimited (but otherwise undecorated) list of library names that the wrapper compiler would have used to link an application. For example: <b>mpi open-pal</b> <b>util</b>.</li> <li><b>--showme:version</b>: Outputs the version number of Open MPI.</li> <li><b>--showme:help</b>: Output a brief usage help message.</li>
</ul><p>See the man page for your underlying compiler for other options that can be passed through mpicc.</p> <h2>DESCRIPTION</h2>
<p>Conceptually, the role of these commands is quite simple: transparently add relevant compiler and linker flags to the user’s command line that are necessary to compile / link Open MPI programs, and then invoke the underlying compiler to actually perform the command.</p>
<p>As such, these commands are frequently referred to as “wrapper” compilers because they do not actually compile or link applications themselves; they only add in command line flags and invoke the back-end compiler.</p> <h2>BACKGROUND</h2>
<p>Open MPI provides wrapper compilers for several languages:</p> <ul> <li><b>mpicc</b>: C</li> <li><b>mpic++</b>, <b>mpicxx</b> (and on systems with case-sensitive file systems, <b>mpiCC</b>): C++ <p><b>Note:</b></p> </li>
</ul> <p><b>mpic++</b>, <b>mpicxx</b>, and <b>mpiCC</b> all invoke the same underlying C++ compiler with the same options. All are provided as compatibility with other MPI implementations.</p><ul> <li><b>mpifort</b> (and its legacy/deprecated aliaes <b>mpif77</b> and <b>mpif90</b>): Fortran</li> <li><b>mpijavac</b>: Java</li>
</ul><p>The wrapper compilers for each of the languages are identical; they can be use interchangeably. The different names are provided solely for backwards compatibility.</p> <h2>FORTRAN NOTES</h2>
<p>The Fortran wrapper compiler for MPI (<b>mpifort</b>, and its legacy/deprecated names <b>mpif77</b> and <b>mpif90</b>) can compile and link MPI applications that use any/all of the MPI Fortran bindings: <b>mpif.h</b>, the <b>mpi</b> module, and the <b>mpi_f08</b> module (assuming Open MPI was installed with support for each of these Fortran bindings). Specifically: it is no longer necessary to use different wrapper compilers for applications that use <b>mpif.h</b> vs. applications that use the <b>mpi</b> module — just use <b>mpifort</b> for all Fortran MPI applications.</p>
<p>Note, however, that the Fortran compiler may require additional command-line options to enforce a specific Fortran dialect. For example, in some versions of the IBM XLF compiler, if <b>xlf90</b> is the underlying Fortran compiler, <b>-qfixed</b> may be necessary to compile fixed-format Fortran source files.</p>
<p>Finally, note that <b>mpifort</b> will be inoperative and will return an error on use if Fortran support was not built into the MPI layer.</p> <h2>OVERVIEW</h2>
<p><b>mpicc</b> is a convenience wrappers for the underlying C compiler. Translation of an Open MPI program requires the linkage of the Open MPI-specific libraries which may not reside in one of the standard search directories of <b><a href="/docs/linux/man/1-ld/">ld</a>(1)</b>. It also often requires the inclusion of header files what may also not be found in a standard location.</p>
<p><b>mpicc</b> passes its arguments to the underlying C compiler along with the <b>-I</b>, <b>-L</b> and <b>-l</b> options required by Open MPI programs.</p>
<p>The same is true for all the other language wrapper compilers.</p>
<p>The Open MPI Team <i>strongly</i> encourages using the wrapper compilers instead of attempting to link to the Open MPI libraries manually. This allows the specific implementation of Open MPI to change without forcing changes to linker directives in users’ Makefiles. Indeed, the specific set of flags and libraries used by the wrapper compilers depends on how Open MPI was configured and built; the values can change between different installations of the same version of Open MPI.</p>
<p>Indeed, since the wrappers are simply thin shells on top of an underlying compiler, there are very, very few compelling reasons <i>not</i> to use Open MPI’s wrapper compilers. When it is not possible to use the wrappers directly, the <b>--showme:compile</b> and <b>--showme:link</b> options should be used to determine what flags the wrappers would have used. For example:</p> 
<pre>shell$ cc -c file1.c `mpicc --showme:compile`
shell$ cc -c file2.c `mpicc --showme:compile`
shell$ cc file1.o file2.o `mpicc --showme:link` -o my_mpi_program
</pre>
<h2>NOTES</h2>
<p>It is possible to make the wrapper compilers multi-lib aware. That is, the libraries and includes specified may differ based on the compiler flags specified (for example, with the GNU compilers on Linux, a different library path may be used if <b>-m32</b> is seen versus <b>-m64</b> being seen). This is not the default behavior in a standard build, but can be activated (for example, in a binary package providing both 32 and 64 bit support). More information can be found here &lt;https://github.com/open-mpi/ompi/wiki/compilerwrapper3264&gt;.</p> <h2>FILES</h2>
<p>The strings that the wrapper compilers insert into the command line before invoking the underlying compiler are stored in a text file created by Open MPI and installed to <b>$pkgdata/NAME-wrapper-data.txt</b>, where:</p> <ul> <li><b>$pkgdata</b> is typically <b>$prefix/share/openmpi</b></li> <li><b>$prefix</b> is the top installation directory of Open MPI</li> <li><b>NAME</b> is the name of the wrapper compiler (e.g., <b>$pkgdata/mpicc-wrapper-data.txt</b>)</li>
</ul><p>It is rarely necessary to edit these files, but they can be examined to gain insight into what flags the wrappers are placing on the command line.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>By default, the wrappers use the compilers that were selected when Open MPI was configured. These compilers were either found automatically by Open MPI’s “configure” script, or were selected by the user in the <b>CC</b>, <b>CXX</b>, and/or <b>FC</b> environment variables before <b>configure</b> was invoked. Additionally, other arguments specific to the compiler may have been selected by configure.</p>
<p>These values can be selectively overridden by either editing the text files containing this configuration information (see the FILES section), or by setting selected environment variables of the form <b>ompi_value</b>.</p>
<p>Valid value names are:</p> <ul> <li><b>CPPFLAGS</b>: Flags added when invoking the preprocessor (C or C++)</li> <li><b>LDFLAGS</b>: Flags added when invoking the linker (C, C++, or Fortran)</li> <li><b>LIBS</b>: Libraries added when invoking the linker (C, C++, or Fortran)</li> <li><b>CC</b>: C compiler</li> <li><b>CFLAGS</b>: C compiler flags</li> <li><b>CXX</b>: C++ compiler</li> <li><b>CXXFLAGS</b>: C++ compiler flags</li> <li><b>FC</b>: Fortran compiler</li> <li><b>FCFLAGS</b>: Fortran compiler flags</li>
</ul><h2>Copyright</h2>
<p>2003-2026, The Open MPI Community</p>
