---

title: "iverilog-vpi(1)"
name: "iverilog-vpi"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iverilog-vpi/"
description: "iverilog-vpi – Compile front end for VPI modules"
---

<p>iverilog-vpi – Compile front end for VPI modules</p>
 <h2>SYNOPSIS</h2>
<pre><code>iverilog-vpi [options] sourcefile...</code></pre><h2>DESCRIPTION</h2>
<p><i>iverilog-vpi</i> is a tool to simplify the compilation of VPI modules for use with Icarus Verilog. It takes on the command line a list of C or C++ source files, and generates as output a linked VPI module. See the <b><a href="/docs/linux/man/1-vvp/">vvp</a></b>(1) man page for a description of how the linked module is loaded by a simulation.</p>
<p>By default the output is named after the first source file. For example, if the first source file is named <i>foo.c</i>, the output becomes <i>foo.vpi</i>.</p>
 <h2>OPTIONS</h2>
<p><i>iverilog-vpi</i> accepts the following options:</p>
<dl> 
<dt><b>-l<i>library</i></b></dt> 
<dd>Include the named library in the link of the VPI module. This allows VPI modules to further reference external libraries.  </dd> 
<dt><b>-L<i>directory</i></b></dt> 
<dd>Add <i>directory</i> to the list of directories that will be searched for library files.  </dd> 
<dt><b>-I<i>directory</i></b></dt> 
<dd>Add <i>directory</i> to the list of directories that will be searched for header files.  </dd> 
<dt><b>-D<i>define</i></b></dt> 
<dd>Define a macro named <i>define</i>.  </dd> 
<dt><b>--name=<i>name</i></b></dt> 
<dd>Normally, the output VPI module will be named after the first source file passed to the command. This flag sets the name (without the .vpi suffix) of the output vpi module.  </dd>
</dl> <h2>PC-ONLY OPTIONS</h2>
<p>When built as a native Windows program (using the MinGW toolchain), by default <i>iverilog-vpi</i> will attempt to locate the MinGW tools needed to compile a VPI module on the system path (as set by the PATH environment variable). As an alternative, the user may specify the location of the MinGW tools via the following option.</p>

<dl> 
<dt><b>-mingw=<i>path</i></b></dt> 
<dd>Tell the program the root of the MinGW compiler tool suite. The <b>vvp</b> runtime is compiled with this compiler, and this is the compiler that <i>iverilog-vpi</i> expects to use to compile your source code. If this option accompanies a list of files, it will apply to the current build only. If this option is provided on its own, <i>iverilog-vpi</i> will save the <i>path</i> in the registry and use that path in preference to the system path for subsequent operations, avoiding the need to specify it on the command line every time.  </dd>
</dl> <h2>INFORMATIONAL OPTIONS</h2>
<p><i>iverilog-vpi</i> includes additional flags to let Makefile gurus peek at the configuration of the <i>iverilog</i> installation. This way, Makefiles can be written that handle complex VPI builds natively, and without hard-coding values that depend on the system and installation. If used at all, these options must be used one at a time, and without any other options or directives.</p>

<dl> 
<dt><b>--install-dir</b></dt> 
<dd>Print the install directory for VPI modules.  </dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags (CFLAGS or CXXFLAGS) needed to compile source code destined for a VPI module.  </dd> 
<dt><b>--ldflags</b></dt> 
<dd>Print the linker flags (LDFLAGS) needed to link a VPI module.  </dd> 
<dt><b>--ldlibs</b></dt> 
<dd>Print the libraries (LDLIBS) needed to link a VPI module.  </dd>
</dl>
<p>Example GNU makefile that takes advantage of these flags:</p>
<dl> 
 
<dd>CFLAGS = -Wall -O $(CFLAGS_$@) <br/> VPI_CFLAGS := $(shell iverilog-vpi --cflags) <br/> CFLAGS_messagev.o = $(VPI_CFLAGS) <br/> CFLAGS_fifo.o = $(VPI_CFLAGS) <br/> messagev.o fifo.o: transport.h <br/> messagev.vpi: messagev.o fifo.o <br/> iverilog-vpi $^  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Steve Williams (steve@icarus.com)
</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-iverilog/">iverilog</a>(1), <a href="/docs/linux/man/1-vvp/">vvp</a>(1), <b>&lt;https://steveicarus.github.io/iverilog/&gt;</b>, <b>&lt;http://mingw-w64.yaxm.org/&gt;</b>,</p>
 <h2>COPYRIGHT</h2>
<pre>Copyright ©  2002-2026 Stephen Williams
This document can be freely redistributed according to the terms of the
GNU General Public License version 2.0</pre>
