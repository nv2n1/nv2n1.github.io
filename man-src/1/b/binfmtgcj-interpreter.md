---
title: "binfmtgcj-interpreter(1)"
name: "binfmtgcj-interpreter"
section: "1"
letter: "b"
url: "/docs/linux/man/1-binfmtgcj-interpreter/"
description: "binfmtgcj-interpreter – binfmt_misc gcj handler"
---

<p>binfmtgcj-interpreter – binfmt_misc gcj handler</p> <h2>SYNOPSIS</h2>
<pre><code>binfmtgcj-interpreter GCJ-java-source-file-name [command-line options ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>binfmtgcj-interpreter</b> compiles a Java source file specified on the command-line using the GCJ compiler, and executes the resulting file.</p>
<p>It is designed to be used as a handler for <b>binfmt_misc</b> handler, which is a system used in Linux for handling arbitrary files as executables.</p>
<p>The command-line options are passed on to the compiled binary.</p>
 <h2>FILE MAGIC</h2>
<p>There is a requirement for Java source files to have the magic characters <b>//BINFMTGCJ:</b> at the beginning of the file.</p>
<p>That line also is used to specify the additional command-line options for C compiler.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GCJ</b></dt> 
<dd>The compiler used. The default is to use <b>gcj</b>  </dd> 
<dt><b>BINFMTCTMPDIR</b></dt> 
<dd> <p>Temporary directory used for binary and execution.</p> <p>Falls back to <b>$TMPDIR</b> <b>$TEMPDIR</b> or <b>/tmp</b></p>  </dd> 
<dt><b>BINFMTC_DEBUG</b></dt> 
<dd>enables debug output if set.  </dd> 
<dt><b>BINFMTC_GCJ_OPTS</b></dt> 
<dd>Additional GCJ options. Use <b>BINFMTC_DEBUG</b> to verify the options being passed on to gcc. <p>The default is <b> -O2 -Wall </b></p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Junichi Uekawa (dancer@debian.org)</p>
<p>Upstream page is available at <b>http://www.netfort.gr.jp/~dancer/software/</b></p>
 <h2>SEE ALSO</h2>
<p><b>binfmtasm-interpreter</b>(1), <b>binfmtc-interpreter</b>(1), <b>binfmtcxx-interpreter</b>(1), <b>binfmtf-interpreter</b>(1), <b>binfmtf95-interpreter</b>(1)</p>
