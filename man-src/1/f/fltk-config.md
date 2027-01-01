---

title: "fltk-config(1)"
name: "fltk-config"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fltk-config/"
description: "fltk-config – script to get information about the installed version of fltk."
---

<p>fltk-config – script to get information about the installed version of fltk.</p>
 <h2>SYNOPSIS</h2>
<pre><code>fltk-config [ --prefix [=DIR] ] [ --exec-prefix [=DIR] ] [ --version ] [ --api-version ] [ --use-gl ] [ --use-images ] [ --use-glut ] [ --cc ] [ --cxx ] [ --cflags ] [ --cxxflags ] [ --ldflags ] [ --ldstaticflags ] [ --libs ] [ -Dname[=value] ] [ -g ] [ --compile program.cxx ]</code></pre><h2>DESCRIPTION</h2>
<p><i>fltk-config</i> is a utility script that can be used to get information about the current version of FLTK that is installed on the system, what compiler and linker options to use when building FLTK-based applications, and to build simple FLTK applications.</p>
<p>The following options are supported:</p>
<dl> 
<dt>--api-version</dt> 
<dd>Displays the current FLTK API version number, e.g. &quot;1.1&quot;.</dd> 
<dt>--cc</dt> 
 
<dt>--cxx</dt> 
<dd>Displays the C/C++ compiler that was used to compile FLTK.</dd> 
<dt>--cflags</dt> 
 
<dt>--cxxflags</dt> 
<dd>Displays the C/C++ compiler options to use when compiling source files that use FLTK.</dd> 
<dt>--compile <i>program.cxx</i></dt> 
<dd>Compiles the source file <i>program.cxx</i> into <i>program</i>. This option implies &quot;--post <i>program</i>&quot;.</dd> 
<dt>-g</dt> 
<dd>Enables debugging information when compiling with the <i>--compile</i> option.</dd> 
<dt>--ldflags</dt> 
<dd>Displays the linker options to use when linking a FLTK application.</dd> 
<dt>--ldstaticflags</dt> 
<dd>Displays the linker options to use when linking a FLTK application to the static FLTK libraries.</dd> 
<dt>--libs</dt> 
<dd>Displays the full path to the FLTK library files, to be used for dependency checking.</dd> 
<dt>--use-gl</dt> 
<dd>Enables OpenGL support.</dd> 
<dt>--use-glut</dt> 
<dd>Enables GLUT support.</dd> 
<dt>--use-images</dt> 
<dd>Enables image file support.</dd> 
<dt>--version</dt> 
<dd>Displays the current FLTK version number, e.g. &quot;1.1.0&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fluid/">fluid</a>(1), <a href="/docs/linux/man/3-fltk/">fltk</a>(3) <br/> FLTK Programming Manual <br/> FLTK Web Site, http://www.fltk.org/</p> <h2>AUTHORS</h2>
<p>Bill Spitzak and others.</p>
