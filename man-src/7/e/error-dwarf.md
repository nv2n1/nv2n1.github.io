---
title: "error::dwarf(7)"
name: "error-dwarf"
section: "7"
letter: "e"
url: "/docs/linux/man/7-error-dwarf/"
description: "error::dwarf – dwarf debuginfo quality problems"
---

<p>error::dwarf – dwarf debuginfo quality problems</p>
 <h2>DESCRIPTION</h2>
<p>Systemtap sometimes relies on ELF/DWARF debuginfo for programs being instrumented to locate places to probe, or context variables to read/write, just like a symbolic debugger does. Even though examination of the program's source code may show variables or lines where probes may be desired, the compiler must preserve information about them for systemtap (or a debugger such as gdb) to get pinpoint access to the desired information. If a script requires such data, but the compiler did not preserve enough of it, pass-2 errors may result.</p>
<p>Common conditions that trigger these problems include:</p>

<dl> 
<dt>debuginfo missing or mismatching</dt> 
<dd>Sometimes debuginfo is installed, but does not match the binaries being probed. See the <i>warning::debuginfo</i> man page for more help for locating correct debuginfo.  </dd> 
<dt>compiler version</dt> 
<dd>Prior to GCC version 4.5, debuginfo quality was fairly limited. Often developers were advised to build their programs with <i>-O0 -g</i> flags to disable optimization. GCC version 4.5 introduced a facility called &quot;variable-tracking assignments&quot; that allows it to generate high-quality debuginfo under full <i>-O2 -g</i> optimization. It is not perfect, but much better than before. Note that, due to another gcc bug (PR51358) <i>-O0 -g</i> can actually sometimes make debuginfo quality worse than for <i>-O2 -g</i>. <p>Another related problem involves debuginfo quality for the prologue area of a function (PR15123), wherein a program compiled with CFLAGS=-mfentry (especially the kernel, for ftrace) may lack accurate debuginfo for the entry instructions for gcc prior to version 4.8. If able, arrange to compile your programs with <i>-grecord-gcc-switches</i> CFLAGS, and/or try rerunning systemtap with <i>$PR15123_ASSUME_MFENTRY=1</i>.</p>  </dd> 
<dt>linux kbuild damaging debuginfo quality</dt> 
<dd>An upstream kernel commit #2062afb4f804a put -fno-var-tracking-assignments into KCFLAGS, dramatically reducing debuginfo quality, which can cause debuginfo failures. The simplest fix is to <b>erase, excise, nay, eradicate</b> this line from the top level linux Makefile: <p>KBUILD_CFLAGS += [...] -fno-var-tracking-assignments [...]</p>  </dd> 
<dt>function inlining</dt> 
<dd>Even modern gcc sometimes has problems with parameters for inlined functions. It may be necessary to change the script to probe at a slightly different place. Try a <i>.statement()</i> probe, instead of a <i>.function()</i> probe, somewhere a few source lines into the body of the inlined function. Or try putting a probe at the call site of the inlined function. Or use the <i>if @defined($var) { ... }</i> script language construct to test for the resolvability of the context variable before using it.  </dd> 
<dt>instruction reordering</dt> 
<dd>Heavily optimized code often smears the instructions from multiple source statements together. This can leave systemtap with no place to choose to place a probe, especially a statement probe specified by line number. Systemtap may advise to try a nearby line number, but these may not work well either. Consider placing a probe by a statement wildcard or line number range.  </dd> 
<dt>elfutils configuration</dt> 
<dd>It is possible that the DWARF debuginfo being sought is available, but not in a format acceptable to the copy of elfutils used by systemtap. For example, your copy of gcc might produce compressed debuginfo (<i>.zdebug_*</i> ELF sections or <i>.xz</i> files) while your copy of elfutils might lack appropriate decompression capabilities. Unfortunately, there is no easy way to tell if this is the problem. If you're building your own copy of elfutils, ensure all decompression library headers/libraries are available at build time.  </dd> 
<dt>debuginfo configuration</dt> 
<dd>Some tools may generate debuginfo that is unsupported by systemtap, such as the linux kernel CONFIG_DEBUG_INFO_SPLIT (<i>.dwo</i> files) option. Stick with plain ELF/DWARF (optinally split, Fedora-style), if possible.   </dd>
</dl> <h2>ALTERNATIVES</h2>
<p>In order to reduce reliance on ELF/DWARF debuginfo, consider the use of statically compiled-in instrumentation, such as kernel tracepoints, or <i>&lt;sys/sdt.h&gt;</i> userspace markers. Such instrumentation hook sites are relatively low cost (just one NOP instruction for sdt.h), and nearly guarantee the availability of parameter data and a reliable probe site, all without reliance on debuginfo.</p>
 <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>http://dwarfstd.org/</i>,
<i>http://sourceware.org/systemtap/wiki/TipContextVariables</i>,
<i>http://gcc.gnu.org/wiki/Var_Tracking_Assignments</i>,
<i>warning::debuginfo</i>(7stap),
<i>warning::buildid</i>(7stap),
<i>error::reporting</i>(7stap)</pre>
