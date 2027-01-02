---
title: "icmbuild(1)"
name: "icmbuild"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icmbuild/"
description: "icmbuild – A generic, C++/C program maintenance facility"
---

<p>icmbuild – A generic, C++/C program maintenance facility</p> <h2>SYNOPSIS</h2>
<pre><code>icmbuild [-h] [-c] args</code></pre><h2>DESCRIPTION</h2>
<p><i>Icmbuild</i> is a small <b>C++</b> program calling <b>icmake</b>(1) to do program maintenance as defined by the <i>icmbuild</i> script (commonly found in <i>/usr/libexec/icmake</i>).</p>
<p><i>Icmbuild’s</i> actions are tailored through a configuration file (<i>icmconf</i>) which must be present in the directory where program maintenance is requested. This file is automatically installed by <b>icmstart</b>(1). Refer to <b>icmconf</b>(7)’s man-page for details about this file.</p>
<p><i>Icmbuild</i> assumes that your sources exist in and below the current working directory. The file <i>icmconf</i> in <b>icmake</b>(1)’s distribution provides an example of an <i>icmconf</i> file that can be used by <i>icmbuild</i>. In that example it is assumed that a <b>C++</b> project is maintained, but program maintenance for, e.g., a <b>C</b> project can also easily be configured. If <i>icmbuild</i> is called, but <i>icmconf</i> is not available it displays a usage-summary after which <i>icmbuild</i> ends.</p>
<p><i>Icmbuild</i>() handles the maintenance for all sources in each of the subdirectories named in the file <i>CLASSES</i>, and also of all sources in the current working directory. `Maintenance’ involves compiling all as yet uncompiled source files, recompilation of modified source files, optionally library maintenance and optionally constructing a Single Pre-Compiled Header (SPCH) and multi-threaded source file compilation, resulting in a marked reduction of source compilation times.</p>
<p>When source files are compiled object files result which may be stored in a library, against which the object file of the program’s <i>main</i> function is linked. It is also possible to specify additional libraries against which the program must be linked.</p>
<p>If a library is constructed it is kept up to date by <i>icmbuild</i>. When a source is successfully compiled its new object module replaces the old one in the library. At that point the separate object files are no longer required and are removed by <i>icmbuild</i>.</p> <h2>KICK-STARTING ICMBUILD</h2>
<p>To use <i>icmbuild</i> do as follows:</p>
<dl> 
<dt>o</dt> 
<dd>Install <i>icmbuild</i> in your path (<i>icmake’s</i> installation procedure should already have taken care of that);</dd> 
<dt>o</dt> 
<dd>Copy <i>icmconf</i> (and probably a file <i>CLASSES</i>) to your project’s base directory (i.e., the directory where and below which the project’s sources are found). Usually this has already been taken care of by the (icmstart) script;  </dd>
</dl>
<p>Next:</p>
<dl> 
<dt>o</dt> 
<dd>Modify the <i>#defines</i> in the file <i>icmconf</i> to taste;</dd> 
<dt>o</dt> 
<dd>Enter the names of subdirectories containing sources on separate lines in the file <i>CLASSES</i></dd> 
 
<dd>Note that the order of the classes mentioned in <i>CLASSES</i> <i>is</i> relevant in that new class (subdirectory) names can always be added to the end of the file <i>CLASSES</i>. Reordering the lines in the <i>CLASSES</i> file should be avoided as that most likely results in overwriting identically named object files from already existing directories.</dd> 
 
<dd>If reordering is necessary, then first run the command <i>icmbuild</i> <i>clean</i> to remove all files that were thus far created by <i>icmbuild</i>. Recompilation is necessary as the names of the object files contain class order-numbers for identification. These class-order numbers prevent file-name collisions (e.g., two classes might use a file <i>data.cc</i>) and because of the number-prefixes replacement of a file <i>x.o</i> from class <i>A</i> by file <i>x.o</i> from class <i>B</i> is prevented;</dd> 
<dt>o</dt> 
<dd>Start <i>icmbuild</i>.  </dd>
</dl>
<p>The next section covers <i>icmbuild’s</i> modes of operation.</p> <h2>OPTIONS</h2>
<p><i>Icmbuild</i> recognizes three options of which only one can be specified. See the following section for information about which option is recognized by which <i>icmbuild</i> command.</p>
<dl> 
<dt>o</dt> 
<dd><i>-h</i>: display usage information (which is also automatically shown when the current directory does not contain a file <i>icmconf</i>) and terminate <i>icmbuild</i>;</dd> 
<dt>o</dt> 
<dd><i>-c</i>: clear the screen (by calling <i>tput clear</i>) before starting the compilation process;</dd> 
<dt>o</dt> 
<dd><i>-s</i>: strip the compiled program or library at its installation directory (see the various <i>install</i> modes below).  </dd>
</dl> <h2>ICMBUILD COMMANDS</h2>
<p><i>Icmbuild</i> recognizes the following commands (possible options are shown between square brackets). With the <i>install</i> commands a <i>path</i> argument must be specified, which must be an existing user-writable directory:</p>
<dl> 
<dt>o</dt> 
<dd><i>clean</i> <br/> clean up remnants of previous actions (the directory specified by the <i>TMP_DIR</i> define in <i>icmconf</i> is removed). If precompiled headers were created (i.e., <i>PRECOMP</i> in <i>icmconf</i> was specified) then all files having extension <i>.gch</i> in the main directory and in the directories listed in the <i>CLASSES</i> file are also removed. If <i>USE_ALL</i> was specified then those files are also removed;</dd> 
<dt>o</dt> 
<dd><i>cleangch</i> <br/> all <i>.gch</i> files that were precompiled are removed (whether existing in the <i>gch</i> subdirectory of the <i>TMP_DIR</i> directory (specified in <i>icmconf</i>), or in directories specified in the <i>CLASSES</i> file, or in the project’s main directory). If <i>icmconf</i> does not specify <i>PRECOMP</i> then nothing happens;</dd> 
<dt>o</dt> 
<dd><i>cleantmp</i> <br/> same as <i>icmbuild clean</i>, but the <i>.gch</i> files and files specified by the <i>USE_ALL</i> define in <i>icmconf</i> are not removed;</dd> 
<dt>o</dt> 
<dd><i>[-s] install program path</i> <br/> install the constructed program in the specified <i>path</i> (to be used after issuing <i>icmbuild</i> <i>program</i>, see below). Path can be absolute or relative and may optionally specify the name of the installed program. Example: <pre>    icmbuild install program ~/bin/prog
            </pre> This installs the constructed binary program in the user’s <i>bin</i> directory with the name <i>prog</i>;</dd> 
<dt>o</dt> 
<dd><i>[-s] install static path</i> <br/> install the constructed static library in the specified path (to be used after issuing <i>icmbuild</i> <i>library</i>, see below). Path can be absolute or relative and may optionally specify the name of the installed library. Example: <pre>    icmbuild install static /usr/lib/
       </pre> This installs the constructed static library (assume its name is <i>libspecial.a</i>) in <i>/usr/lib</i> as <i>/usr/lib/libspecial.a</i>.  </dd> 
<dt>o</dt> 
<dd><i>[-s] install shared path</i> when using this installation command, <i>icmconf</i> must contain <i>#define SHARED</i> (cf. <b>icmconf</b>(7)). It installs the constructed shared library in the specified path (to be used after issuing <i>icmbuild</i> <i>library</i>). Path can be absolute or relative, and must specify an existing directory. Example: <pre>    icmbuild install shared /usr/lib/
       </pre> This installs the constructed binary shared library (e.g. <i>libspecial.so</i>) in <i>/usr/lib</i> as <i>/usr/lib/libspecial.so</i>. In addition, the soft-links <pre>    libspecial.so -&gt; libspecial.so.X
    libspecial.so.X -&gt; libspecial.so.X.Y.Y.Z 
            </pre> are defined in <i>/usr/lib</i>, where <i>X.Y.Z</i> are the major, minor and subminor versions defined in the file <i>VERSION</i>.</dd> 
<dt>o</dt> 
<dd><i>[-c] library</i> <br/> do library maintenance (builds a static and optionally (if <i>icmconf</i> defines <i>SHARED</i>) a shared (dynamic) library);</dd> 
<dt>o</dt> 
<dd><i>[-c] program</i> <br/> do program maintenance (builds a program from the sources in the current working directory and from the sources in the directories specified in the file <i>CLASSES</i>);</dd> 
<dt>o</dt> 
<dd>If no commands are specified (but optionally only <i>-c</i>) then the <i>DEFCOM</i> specification in the <i>icmconf</i> is inspected. Recognized specifications are: <pre>    #define DEFCOM &quot;program&quot;
        </pre> which is quivalent to the command <i>icmbuild</i> <i>[-c] program</i>; <br/> if <i>DEFCOM</i> is specified as <pre>    #define DEFCOM &quot;library&quot;
        </pre> then this is quivalent to the command <i>icmbuild</i> <i>[-c] library</i>.  </dd> 
 
<dd>If an explicit command is passed to <i>icmbuild</i> then <i>DEFCOM</i> specifications are ignored.  </dd>
</dl> <h2>ICM-DEP</h2>
<p>Class dependencies are handled by <i>icmake</i>’s support program <i>icm-dep</i>. It can be called from <i>icmake</i> when specifying option <i>-d</i>. All options and arguments following <i>-d</i> are forwared to <i>icm-dep</i>.</p>
<p>The program <b>icm-dep</b> is automatically called by <i>icmbuild</i> to handle class dependencies. Refer to the <b>icmake</b>(1) manpage, section <b>ICM-DEP</b> for a description of the <b>icm-dep</b> program.</p>
<p>By default <i>icmbuild</i> calls <i>icmake -d -V go</i>: <i>icm_dep</i> is called to perform its duties and to show its actions on the standard output stream. By specifying a <i>#define ICM_DEP</i> parameter in the <i>icmconf</i> file this default can be overruled (cf. <b>icmconf</b>(7)).</p> <h2>FILES</h2>
<p>The mentioned paths are sugestive only and may be installation dependent:</p>
<dl> 
<dt>o</dt> 
<dd><b>/usr/share/icmake/icmconf</b> Unabbreviated example of an <i>icmbuild</i> configuration file;</dd> 
<dt>o</dt> 
<dd><b>/usr/share/icmake/CLASSES</b> Example of an <i>icmbuild</i> <i>CLASSES</i> file.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Here is an example of the configuration file <i>icmconf</i> for a concrete program, using facilities of the <i>bobcat</i> library:</p>
<pre>    #define CLS
    #define LIBRARY             &quot;ofiles&quot;
    #define MAIN                &quot;main.cc&quot;
    #define SOURCES             &quot;*.cc&quot;
    #define OBJ_EXT             &quot;.o&quot;
    #define SHAREDREQ           &quot;&quot;
    #define TMP_DIR             &quot;tmp&quot;
    #define USE_ALL             &quot;a&quot;
    #define USE_ECHO              ON
    #define CXX                 &quot;g++&quot;
    #define CXXFLAGS            &quot;-Wall -Werror -O2&quot;
    #define IH                  &quot;.ih&quot;
    #define MULTICOMP           &quot;jobs -q&quot;
    #define SPCH                &quot;&quot;
    #define REFRESH
    #define LDFLAGS             &quot;&quot;
    #define ADD_LIBRARIES       &quot;bobcat&quot;
    #define ADD_LIBRARY_PATHS   &quot;&quot;
    
    #define DEFCOM              &quot;program&quot;
        </pre>
 <h2>SEE ALSO</h2>
<p><b>icmake</b>(1), <b>icmconf</b>(7), <b>icmstart</b>(1), <b>icmstart.rc</b>(7)</p> <h2>BUGS</h2>
<p>None reported</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
