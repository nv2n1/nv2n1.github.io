---
title: "scheme-elk(1)"
name: "scheme-elk"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scheme-elk/"
description: "elk, scheme-elk – extensible Scheme interpreter"
---

<p>elk, scheme-elk – extensible Scheme interpreter</p> <h2>SYNOPSIS</h2>
<p>elk [ -l file ] [ -h KBytes ] [ -p load-path ] [ -g ] [ -i ] [ -v type ] [[ -- ] args]</p><p>elk...</p><h2>DESCRIPTION</h2>
<p><i>Elk</i> (Extension Language Kit) is a Scheme implementation designed as a general extension language for applications written in C or C++. Normally, <i>Elk</i> is linked with the application it serves, but a stand-alone version of the Scheme interpreter is installed as well (usually under the name <b>elk</b>). This interpreter, together with the standard Scheme toplevel, <i>Elk</i> can be used as an ordinary, stand-alone implementation of the Scheme language.</p>
<p>When called without the <b>-l</b> option, <i>Elk</i> loads the standard “toplevel” to start an interactive session. When called with <b>-l <i>file</i></b>, the contents of the specified file is loaded instead. If a `-' is given as a filename argument, <i>Elk</i> loads from standard input.</p>
<p>The option <b>-p <i>load-path</i></b> can be used to override the standard <i>load-path</i>. The argument is a colon-separated list of directories. If this option is not present and the environment variable ELK_LOADPATH is defined, the value of this variable is used to initialize the <i>load-path</i>. The value of ELK_LOADPATH has the same format as the argument to the <b>-p</b> option.</p>
<p>The <b>-h <i>KBytes</i></b> option is used to specify a non-standard heap size. The default heap size is 512 KBytes.</p>
<p>If the option <b>-i</b> is specified, symbols are mapped to lower case. Normally, <i>Elk</i> is case-sensitive.</p>
<p>The <b>-g</b> option causes the interpreter to run the garbage collector each time memory is allocated on the heap. This is useful for writers of extensions who want to test the garbage collect behavior of an extension. Running <i>Elk</i> with the <b>-g</b> option is likely to reveal GC-related bugs in extensions (such as not properly protected local objects), as it triggers a garbage collection each time an object is allocated on the Scheme heap. A dot is written to standard output each time a garbage collection is performed when <b>-g</b> has been specified.</p>
<p>When called with one or more <b>-v <i>type</i></b> (``verbose'') options, the interpreter prints additional informational messages to standard output, depending on the value of the <i>type</i> argument. If <i>type</i> is <i>load</i>, the linker command and options are printed each time an object file is loaded; if <i>type</i> is <i>init</i>, the names of extension initialization and finalization functions are printed as they are called.</p>
<p>The remaining <i>args</i> are put into a list of strings, and the Scheme variable <b>command-line-args</b> is bound to this list in the global environment. If arguments could be interpreted as options, `--´ can be used to indicate the end of the options.</p> <h2>FILES</h2>
<pre>$TMPDIR/ldXXXXXX           Temporary files</pre> <h2>AUTHOR</h2>
<p>Oliver Laumann</p>
