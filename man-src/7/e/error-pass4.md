---
title: "error::pass4(7)"
name: "error-pass4"
section: "7"
letter: "e"
url: "/docs/linux/man/7-error-pass4/"
description: "error::pass4 – systemtap pass-4 errors"
---

<p>error::pass4 – systemtap pass-4 errors</p>

 <h2>DESCRIPTION</h2>
<p>Errors that occur during pass 4 (compilation) have generally only a few causes:</p>

<dl> 
<dt>kernel or OS version changes</dt> 
<dd>The systemtap runtime and embedded-C fragments in the tapset library are designed to be portable across a wide range of OS versions. However, incompatibilities can occur when some OS changes occur, such as kernel modifications that change functions, types, or macros referenced by systemtap. Upstream (git://sourceware.org/git/systemtap.git) builds of systemtap are often quickly updated to include relevant fixes, so try getting or making an updated build. Reworded: <b>build systemtap from git</b> <b>for use with very young kernels</b>. If the issue persists, report the problem to the systemtap developers.  </dd> 
<dt>buggy embedded-C code</dt> 
<dd>Embedded-C code in your own guru-mode script cannot be checked by systemtap, and is passed through verbatim to the compiler. Errors in such snippets of code may be found during the pass-4 compiler invocation, though may be hard to identify by the compiler errors.  </dd> 
<dt>incompatible embedded-C code</dt> 
<dd>The interface standards between systemtap-generated code and embedded-C code occasionally change. For example, before version 1.8, arguments were passed using macros <i>THIS-&gt;foo</i> and <i>THIS-&gt;__retvalue</i> but from version 1.8 onward, using <i>STAP_ARG_foo</i> and <i>STAP_RETVALUE</i>. Adjust your embedded-C code to current standards, or use the <i>stap --compatible=VERSION</i> option to make systemtap use a different one.  </dd> 
<dt>compiler bugs and mysteries</dt> 
<dd>Messages such as &quot;internal compiler error&quot; suggest compiler problems. These should be reported to the compiler developers in the form of a preprocessed <i>.i</i> file, plus the compiler command line. To gather relevant information, run  </dd>
</dl> <pre>stap -k --vp 0003 -p4 ....</pre><p>Systemtap will report the saved temporary directory, and the compiler command line it attempted. Go to the directory to find he main generated file <i>stap_NNNNN_src.c</i>. Force the compiler to produce a preprocessed file with:</p>
 <pre>make -C /lib/modules/`uname -r`/build M=`pwd` stap_NNNNN_src.i</pre><p>(note the <i>.i</i> suffix), and the compiler command line should be in the file <i>.stap_NNNNN_src.i.cmd</i>.</p>
 <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>error::reporting</i>(7stap)</pre>
