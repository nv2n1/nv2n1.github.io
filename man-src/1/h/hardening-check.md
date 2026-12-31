---

title: "hardening-check(1)"
name: "hardening-check"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hardening-check/"
description: "hardening-check – check binaries for security hardening features"
---

<p>hardening-check – check binaries for security hardening features</p> <h2>SYNOPSIS</h2>
<p>hardening-check [options] [ELF ...]</p><p>Examine a given set of ELF binaries and check for several security hardening features, failing if they are not all found.</p><h2>DESCRIPTION</h2>
<p>This utility checks a given list of ELF binaries for several security hardening features that can be compiled into an executable. These features are:</p>
<dl> 
<dt><b>Position Independent Executable</b></dt> 
<dd>This indicates that the executable was built in such a way (PIE) that the &quot;text&quot; section of the program can be relocated in memory. To take full advantage of this feature, the executing kernel must support text Address Space Layout Randomization (ASLR).</dd> 
<dt><b>Stack Protected</b></dt> 
<dd>This indicates that there is evidence that the ELF was compiled with the <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1) option <b>-fstack-protector</b> (e.g. uses <b>__stack_chk_fail</b>). The program will be resistant to having its stack overflowed. <p>When an executable was built without any character arrays being allocated on the stack, this check will lead to false alarms (since there is no use of <b>__stack_chk_fail</b>), even though it was compiled with the correct options.</p> </dd> 
<dt><b>Fortify Source functions</b></dt> 
<dd>This indicates that the executable was compiled with <b>-D_FORTIFY_SOURCE=2</b> and <b>-O1</b> or higher. This causes certain unsafe glibc functions with their safer counterparts (e.g. <b>strncpy</b> instead of <b>strcpy</b>), or replaces calls that are verifiable at runtime with the runtime-check version (e.g. <b>__memcpy_chk</b> insteade of <b>memcpy</b>). <p>When an executable was built such that the fortified versions of the glibc functions are not useful (e.g. use is verified as safe at compile time, or use cannot be verified at runtime), this check will lead to false alarms. In an effort to mitigate this, the check will pass if any fortified function is found, and will fail if only unfortified functions are found. Uncheckable conditions also pass (e.g. no functions that could be fortified are found, or not linked against glibc).</p> </dd> 
<dt><b>Read-only relocations</b></dt> 
<dd>This indicates that the executable was build with <b>-Wl,-z,relro</b> to have ELF markings (RELRO) that ask the runtime linker to mark any regions of the relocation table as &quot;read-only&quot; if they were resolved before execution begins. This reduces the possible areas of memory in a program that can be used by an attacker that performs a successful memory corruption exploit.</dd> 
<dt><b>Immediate binding</b></dt> 
<dd>This indicates that the executable was built with <b>-Wl,-z,now</b> to have ELF markings (BIND_NOW) that ask the runtime linker to resolve all relocations before starting program execution. When combined with RELRO above, this further reduces the regions of memory available to memory corruption attacks.</dd> 
<dt><b>Branch Protection</b></dt> 
<dd>This indicates the executable was built with -mbranch-protection=standard. On ARM processors, this provides additional control flow protections using Branch Target Instructions (BTI) that mark all valid branch locations and Pointer Authentication Codes (PAC) that sign and verify indirect branch targets. This helps prevent the use of exploits that work by causing a program to start executing code at an arbitrary location in memory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--nopie</b>, <b>-p</b></dt> 
<dd>Do not require that the checked binaries be built as PIE.</dd> 
<dt><b>--nostackprotector</b>, <b>-s</b></dt> 
<dd>Do not require that the checked binaries be built with the stack protector.</dd> 
<dt><b>--nofortify</b>, <b>-f</b></dt> 
<dd>Do not require that the checked binaries be built with Fortify Source.</dd> 
<dt><b>--norelro</b>, <b>-r</b></dt> 
<dd>Do not require that the checked binaries be built with RELRO.</dd> 
<dt><b>--nobindnow</b>, <b>-b</b></dt> 
<dd>Do not require that the checked binaries be built with BIND_NOW.</dd> 
<dt><b>--nocfprotection</b>, <b>-x</b></dt> 
<dd>Do not require that the checked binaries be built with control flow protection.</dd> 
<dt><b>--nobranchprotection</b>, <b>-B</b></dt> 
<dd>Do not require that the checked binaries be built with branch protection.</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Only report failures.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Report verbosely on failures.</dd> 
<dt><b>--report-functions</b>, <b>-R</b></dt> 
<dd>After the report, display all external functions needed by the ELF.</dd> 
<dt><b>--find-libc-functions</b>, <b>-F</b></dt> 
<dd>Instead of the regular report, locate the libc for the first ELF on the command line and report all the known &quot;fortified&quot; functions exported by libc.</dd> 
<dt><b>--color</b>, <b>-c</b></dt> 
<dd>Enable colorized status output.</dd> 
<dt><b>--lintian</b>, <b>-l</b></dt> 
<dd>Switch reporting to lintian-check-parsable output.</dd> 
<dt><b>--debug</b></dt> 
<dd>Report some debugging during processing.</dd> 
<dt><b>--help</b>, <b>-h</b>, <b>-?</b></dt> 
<dd>Print a brief help message and exit.</dd> 
<dt><b>--man</b>, <b>-H</b></dt> 
<dd>Print the manual page and exit.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>When all checked binaries have all checkable hardening features detected, this program will finish with an exit code of 0. If any check fails, the exit code with be 1. Individual checks can be disabled via command line options.</p> <h2>AUTHOR</h2>
<p>Kees Cook &lt;kees@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009-2013 Kees Cook &lt;kees@debian.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 or later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), <b>hardening-wrapper</b>(1)</p>
