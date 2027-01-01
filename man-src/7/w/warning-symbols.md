---
title: "warning::symbols(7)"
name: "warning-symbols"
section: "7"
letter: "w"
url: "/docs/linux/man/7-warning-symbols/"
description: "warning::symbols – systemtap missing-symbols warnings"
---

<p>warning::symbols – systemtap missing-symbols warnings</p>

 <h2>DESCRIPTION</h2>
<p>For some probing operations, where DWARF debugging data is not available, systemtap needs ELF symbols for the relevant binaries. This allows at least probe addresses to be calculated, some variables resolved, and with @cast() and headers, maybe even some types.</p>

<dl> 
<dt>kernel symbol table</dt> 
<dd>Systemtap may need a linux-build style <b>System.map</b> file to find addresses of kernel functions/data. It may be possible to create it by hand:  </dd>
</dl> <pre>% su
# cp /proc/kallsyms /boot/System.map-`uname -r`
or
# nm /lib/modules/`uname -r`/build/vmlinux &gt; /boot/System.map-`uname -r`</pre>

<dl> 
<dt>minisymbols</dt> 
<dd>On some systems, binaries may be compiled with a subset of symbols useful for function tracing and backtraces. This 'Minisymbols' is a xz compressed section labeled .gnu_debugdata. Support for minisymbols relies on elfutils version 0.156 or later.  </dd> 
<dt>compressed symbols</dt> 
<dd>On some systems, symbols may be available, but compressed into <i>.zdebug_*</i> sections. Support for compressed symbols relies on elfutils version 0.153 or later.  </dd>
</dl> <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>stappaths</i>(7),
<i>strip</i>(1),
<i>warning::debuginfo</i>(7stap),
<i>error::dwarf</i>(7stap),
<i>error::reporting</i>(7stap),
<i>http://fedoraproject.org/wiki/Features/MiniDebugInfo</i></pre>
