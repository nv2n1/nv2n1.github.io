---
title: "binfmtasm-interpreter(1)"
name: "binfmtasm-interpreter"
section: "1"
letter: "b"
url: "/docs/linux/man/1-binfmtasm-interpreter/"
description: "binfmtasm-interpreter – binfmt_misc Assembly handler"
---

<p>binfmtasm-interpreter – binfmt_misc Assembly handler</p> <h2>SYNOPSIS</h2>
<pre><code>binfmtasm-interpreter Assembly-source-file-name [command-line options ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>binfmtasm-interpreter</b> compiles an assembly source file specified on the command-line using gas compiler, and executes the resulting file.</p>
<p>It is designed to be used as a handler for <b>binfmt_misc</b> handler, which is a system used in Linux for handling arbitrary files as executables.</p>
<p>The command-line options are passed on to the compiled binary.</p>
 <h2>FILE MAGIC</h2>
<p>There is a requirement for C++ source files to have the magic characters <b>/*BINFMTASMCPP:</b> at the beginning of the file.</p>
<p>That line also is used to specify the additional command-line options for the assmebler.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GAS</b></dt> 
<dd>The compiler used. The default is to use <b>gcc</b>  </dd> 
<dt><b>AS</b></dt> 
<dd>The compiler used, if <b>GAS</b> variable is not set. <p>Will fall back to using <b>GCC</b> and <b>CC</b></p>  </dd> 
<dt><b>BINFMTCTMPDIR</b></dt> 
<dd> <p>Temporary directory used for binary and execution.</p> <p>Falls back to <b>$TMPDIR</b> <b>$TEMPDIR</b> or <b>/tmp</b></p>  </dd> 
<dt><b>BINFMTC_DEBUG</b></dt> 
<dd>enables debug output if set.  </dd> 
<dt><b>BINFMTASM_GAS_OPTS</b></dt> 
<dd>Additional G++ options. Use <b>BINFMTC_DEBUG</b> to verify the options being passed on to g++. <p>The default is <b> -O2 -Wall </b></p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Junichi Uekawa (dancer@debian.org)</p>
<p>Upstream page is available at <b>http://www.netfort.gr.jp/~dancer/software/</b></p>
 <h2>SEE ALSO</h2>
<p><b>binfmtc-interpreter</b>(1), <b>binfmtcxx-interpreter</b>(1), <b>binfmtf-interpreter</b>(1), <b>binfmtf95-interpreter</b>(1), <b>binfmtgcj-interpreter</b>(1) </p>
