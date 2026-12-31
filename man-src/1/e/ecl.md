---

title: "ecl(1)"
name: "ecl"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecl/"
description: "ecl – Embeddable Common Lisp"
---

<p>ecl -- Embeddable Common Lisp</p>
 <h2>SYNOPSIS</h2>
<pre><code>ecl [-? | --help] [-v | --version] [--debug | --nodebug]
[--dir dir] [--load file] [--shell file] [--eval expr] [--rc | --norc]
[--c-stack size] [--lisp-stack size] [--heap-size size]
[--frame-stack size]
[[-o ofile] [-c [cfile]] [-h [hfile]] [--data [datafile]] [-s] [-q]
--compile file]
[[-o ofile] --link file+]
[--input-encoding external-format] [--output-encoding external-format]
[--error-encoding external-format] [--encoding external-format]
[--trap-fpe | --no-trap-fpe]</code></pre><h2>DESCRIPTION</h2>
<p>ECL (Embeddable Common-Lisp) is an interpreter of the Common-Lisp language as described in the X3J13 ANSI specification, featuring CLOS (Common-Lisp Object System), conditions, loops, etc. plus a translator to C, which can produce standalone executables.</p>
<p>ECL supports the operating systems Linux, FreeBSD, NetBSD, OpenBSD, OS X, Solaris and Windows, running on top of the Intel, Sparc, Alpha, PowerPC and ARM processors.</p>

<p>The current ECL implementation features:</p>
<ul> <li>A bytecode compiler and interpreter.</li> <li>Compiles Lisp also with any C/C++ compiler</li> <li>Can build standalone executables and libraries</li> <li>ASDF, Sockets, Gray streams, MOP, and other useful components</li> <li>Extremely portable</li> <li>A reasonable license</li>
</ul>
<p><b>ecl</b> without any argument starts the interactive lisp session.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Shows the help prompt without running the ECL.</dd> 
<dt><b>-v, --version,</b></dt> 
<dd>Prints the current version of ECL, without running the ECL.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turned on by default, this enables the debugging in the setup phase, so that you can debug your files.</dd> 
<dt><b>--nodebug</b></dt> 
<dd>Run without debugging setup phase, meaning that errors prevent ECL from starting up.</dd> 
<dt><b>--dir <i>directory</i></b></dt> 
<dd>Use <i>directory</i> as a system directory.</dd> 
<dt><b>--load <i>file</i></b></dt> 
<dd>Load source <i>file</i> before loading the <b>.rc</b> file and starting the toplevel.</dd> 
<dt><b>--shell <i>file</i></b></dt> 
<dd>Executes the given <i>file</i> and exits, without providing a read-eval-print loop. If you want to use lisp as a scripting language, you can write <b>#!${exec_prefix}/bin/ecl --shell</b> on the first line of the file to be executed, and then ECL will be automatically invoked.</dd> 
<dt><b>--eval <i>file</i></b></dt> 
<dd>Evaluate the <i>file</i> before loading the <b>.rc</b> file and starting the Top Level.</dd> 
<dt><b>--rc</b></dt> 
<dd>Load configuration files at startup (default).</dd> 
<dt><b>--norc</b></dt> 
<dd>Do not load configuration files at startup.</dd> 
<dt><b>--c-stack <i>size</i></b></dt> 
<dd>Set C stack <i>size</i> in bytes for C compiler.</dd> 
<dt><b>--lisp-stack <i>size</i></b></dt> 
<dd>Set stack <i>size</i> in bytes for bytecodes interpreter.</dd> 
<dt><b>--heap-stack <i>size</i></b></dt> 
<dd>Set heap <i>size</i> in bytes.</dd> 
<dt><b>--frame-stack <i>size</i></b></dt> 
<dd>Set frame stack <i>size</i> in bytes for runtime control structures.</dd> 
<dt><b>-o <i>file</i></b></dt> 
<dd>Provide the output target <i>file</i> for compilation.</dd> 
<dt><b>-c <i>cfile</i></b></dt> 
<dd>When compiling name the intermediary <i>*.c</i> file <i>cfile</i> and do not delete it afterwards.</dd> 
<dt><b>-h <i>hfile</i></b></dt> 
<dd>When compiling name the intermediary <i>*.h</i> file <i>hfile</i> and do not delete it afterwards.</dd> 
<dt><b>--data [<i>datafile</i>]</b></dt> 
<dd>Dumps compiler data into <i>datafile</i> or, if not supplied, into a file named after the source file, but with <i>.data</i> as extension.</dd> 
<dt><b>-s</b></dt> 
<dd>Produce a linkable object file. It cannot be loaded with <b>(load)</b>, but it can be used to build libraries or standalone executable programs.</dd> 
<dt><b>-q</b></dt> 
<dd>Short for quiet -- produce less notes.</dd> 
<dt><b>--compile <i>file</i></b></dt> 
<dd>Translates <i>file</i> to C and invokes the local C compiler to produce a native code program.</dd> 
<dt><b>--link <i>file+</i></b></dt> 
<dd>Create standalone executable from Lisp files <i>file+</i>.</dd> 
<dt><b>--input-encoding <i>encoding</i></b></dt> 
<dd>Specify the external  <i>encoding</i> for standard input.</dd> 
<dt><b>--output-encoding <i>encoding</i></b></dt> 
<dd>Specify the external  <i>encoding</i> for standard output.</dd> 
<dt><b>--error-encoding <i>encoding</i></b></dt> 
<dd>Specify the external  <i>encoding</i> for standard error.</dd> 
<dt><b>--encoding <i>encoding</i></b></dt> 
<dd>Specify the external  <i>encoding</i> for standard input, output, trace and error.</dd> 
<dt><b>--trap-fpe</b></dt> 
<dd>Make ECL debugger catch floating point exception.</dd> 
<dt><b>--no-trap-fpe</b></dt> 
<dd>Disable ECL debugger floating point exception catching.  </dd>
</dl> <h2>AUTHORS</h2>
<p>The original version was developed by Giuseppe Attardi starting from the Kyoto Common Lisp implementation by Taiichi Yuasa, Masami Hagiya. Further development was lead by Juan Jose Garcia Ripoll. The current maintainers of ECL are Daniel Kochmański and Marius Gerbershagen, who can be reached at the ECL mailing list.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>~/.ecl, ~/.eclrc</i></dt> 
<dd>Default initialization files loaded at startup unless the option <b>--norc</b> is provided (if they exist).  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
 
<dd>ANSI Common Lisp standard X3.226-1994</dd> 
 
<dd>The Common Lisp HyperSpec  </dd>
</dl> <h2>BUGS</h2>
<p>Unfortunately it is possible that there are some bugs in the program. In case you find any bug, please report it as an issue (after making sure that it hasn't been reported or fixed) to official gitlab repository: <a href="https://gitlab.com/embeddable-common-lisp/ecl/issues">https://gitlab.com/embeddable-common-lisp/ecl/issues</a></p>
 <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
<p>Please report bugs, comments, suggestions to the ecl mailing list: <a href="mailto:ecl-devel@common-lisp.net">ecl-devel@common-lisp.net</a> (or use gitlab).</p>
