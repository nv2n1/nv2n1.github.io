---
title: "binfmtf95-interpreter(1)"
name: "binfmtf95-interpreter"
section: "1"
letter: "b"
url: "/docs/linux/man/1-binfmtf95-interpreter/"
description: "binfmtf-interpreter – binfmt_misc fortran handler"
---

<p>binfmtf-interpreter – binfmt_misc fortran handler</p> <h2>SYNOPSIS</h2>
<pre><code>binfmtf-interpreter fortran-source-file-name [command-line options ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>binfmtf95-interpreter</b> compiles a fortran source file specified on the command-line using the gfortran compiler, and executes the resulting file.</p>
<p>It is designed to be used as a handler for <b>binfmt_misc</b> handler, which is a system used in Linux for handling arbitrary files as executables.</p>
<p>The command-line options are passed on to the compiled binary.</p>
 <h2>FILE MAGIC</h2>
<p>There is a requirement for Fortran source files to have the magic characters <b>! BINFMTF95:</b> at the beginning of the file.</p>
<p>That line also is used to specify the additional command-line options for Fortran compiler.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GFORTRAN</b></dt> 
<dd>The compiler used. The default is to use <b>gfortran</b>  </dd> 
<dt><b>BINFMTCTMPDIR</b></dt> 
<dd> <p>Temporary directory used for binary and execution.</p> <p>Falls back to <b>$TMPDIR</b> <b>$TEMPDIR</b> or <b>/tmp</b></p>  </dd> 
<dt><b>BINFMTC_DEBUG</b></dt> 
<dd>enables debug output if set.  </dd> 
<dt><b>BINFMTC_GFORTRAN_OPTS</b></dt> 
<dd>Additional Gfortran options. Use <b>BINFMTC_DEBUG</b> to verify the options being passed on to gfortran. <p>The default is <b> -O2 -Wall </b></p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Junichi Uekawa (dancer@debian.org)</p>
<p>Upstream page is available at <b>http://www.netfort.gr.jp/~dancer/software/</b></p>
 <h2>SEE ALSO</h2>
<p><b>binfmtasm-interpreter</b>(1), <b>binfmtc-interpreter</b>(1), <b>binfmtcxx-interpreter</b>(1), <b>binfmtf-interpreter</b>(1), <b>binfmtgcj-interpreter</b>(1)</p>
