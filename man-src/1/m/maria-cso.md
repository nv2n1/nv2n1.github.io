---
title: "maria-cso(1)"
name: "maria-cso"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maria-cso/"
description: "maria-cso – shared library generator for maria"
---

<p>maria-cso – shared library generator for maria</p> <h2>SYNOPSIS</h2>
<pre><code>maria-cso directory library.so ﬁle.c...
maria-cso directory library.so ﬁle.c</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents brieﬂy the <b>maria-cso</b> command.</p>
<p><b>maria-cso</b> is a shell script invoked by <b>maria</b> in order to compile generated C code into dynamically loadable shared object ﬁles. The script invokes the C compiler and the linker, and it calculates checksums in order to avoid compiling unmodiﬁed modules. <br/> The <i>directory</i> argument speciﬁes the location of the source ﬁles. When the script is invoked with one <i>ﬁle</i><b>.c</b> argument, it translates the ﬁle to the shared object <i>library.so</i>. <br/> When <b>maria-cso</b> is invoked with multiple <i>ﬁle</i><b>.c</b> arguments, it computes a checksum of a ﬁle named <b>multiset.h</b> and of each argument. When the header ﬁle <b>multiset.h</b> has been changed since the previous invocation of <b>maria-cso</b>, everything will be recompiled. Otherwise only those <i>ﬁle</i><b>.c</b> modules that have been modified will be recompiled. The checksum ﬁles are <b>multiset.sum</b> and <b>c.sum</b>.</p> <h2>SEE ALSO</h2>
<p><b>maria</b>(1), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1).</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><i>CC</i></dt> 
<dd>Name of the C compiler</dd> 
<dt><i>CFLAGS</i></dt> 
<dd>Command-line switches to be passed to the C compiler</dd> 
<dt><i>DEFINES</i></dt> 
<dd>Preprocessor macro definitions to be passed to the C compiler</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/maria/runtime/*.h</i></dt> 
<dd>Header files for the run-time library</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Marko Mäkelä &lt;msmakela@tcs.hut.fi&gt;. The <b>maria-cso</b> script and the compilation option were designed and implemented by <b>Marko Mäkelä.</b> Please see the copyright file in <i>/usr/share/doc/maria</i> for details.</p>
