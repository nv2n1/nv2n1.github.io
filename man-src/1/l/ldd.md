---

title: "ldd(1)"
name: "ldd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldd/"
description: "ldd – print shared object dependencies"
---

<p>ldd – print shared object dependencies</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ldd</code></td> <td>[<i>option</i> ...] <i>file</i> ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>ldd</b> prints the shared objects (shared libraries) required by each program or shared object specified on the command line. An example of its use and output is the following:</p>

<pre>$<b> ldd /bin/ls</b>;
    linux-vdso.so.1 (0x00007ffcc3563000)
    libselinux.so.1 =&gt; /lib64/libselinux.so.1 (0x00007f87e5459000)
    libcap.so.2 =&gt; /lib64/libcap.so.2 (0x00007f87e5254000)
    libc.so.6 =&gt; /lib64/libc.so.6 (0x00007f87e4e92000)
    libpcre.so.1 =&gt; /lib64/libpcre.so.1 (0x00007f87e4c22000)
    libdl.so.2 =&gt; /lib64/libdl.so.2 (0x00007f87e4a1e000)
    /lib64/ld-linux-x86-64.so.2 (0x00005574bf12e000)
    libattr.so.1 =&gt; /lib64/libattr.so.1 (0x00007f87e4817000)
    libpthread.so.0 =&gt; /lib64/libpthread.so.0 (0x00007f87e45fa000)
</pre><p>In the usual case, <b>ldd</b> invokes the standard dynamic linker (see <b>ld.so</b>(8)) with the <b>LD_TRACE_LOADED_OBJECTS</b> environment variable set to 1. This causes the dynamic linker to inspect the program's dynamic dependencies, and find (according to the rules described in <b>ld.so</b>(8)) and load the objects that satisfy those dependencies. For each dependency, <b>ldd</b> displays the location of the matching object and the (hexadecimal) address at which it is loaded. (The <i>linux-vdso</i> and <i>ld-linux</i> shared dependencies are special; see <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7) and <b>ld.so</b>(8).)</p> <h3>Security</h3>
<p>Be aware that in some circumstances (e.g., where the program specifies an ELF interpreter other than <i>ld-linux.so</i>), some versions of <b>ldd</b> may attempt to obtain the dependency information by attempting to directly execute the program, which may lead to the execution of whatever code is defined in the program's ELF interpreter, and perhaps to execution of the program itself. (Before glibc 2.27, the upstream <b>ldd</b> implementation did this for example, although most distributions provided a modified version that did not.)</p>
<p>Thus, you should <i>never</i> employ <b>ldd</b> on an untrusted executable, since this may result in the execution of arbitrary code. A safer alternative when dealing with untrusted executables is:</p>

<pre>$<b> objdump -p /path/to/program | grep NEEDED</b>;
</pre><p>Note, however, that this alternative shows only the direct dependencies of the executable, while <b>ldd</b> shows the entire dependency tree of the executable.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version number of <b>ldd</b>.</dd> 
<dt><b>--verbose</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Print all information, including, for example, symbol versioning information.</dd> 
<dt><b>--unused</b></dt> 
 
<dt><b>-u</b></dt> 
<dd>Print unused direct dependencies. (Since glibc 2.3.4.)</dd> 
<dt><b>--data-relocs</b></dt> 
 
<dt><b>-d</b></dt> 
<dd>Perform relocations and report any missing objects (ELF only).</dd> 
<dt><b>--function-relocs</b></dt> 
 
<dt><b>-r</b></dt> 
<dd>Perform relocations for both data objects and functions, and report any missing objects or functions (ELF only).</dd> 
<dt><b>--help</b></dt> 
<dd>Usage information.</dd>
</dl> <h2>BUGS</h2>
<p><b>ldd</b> does not work on a.out shared libraries.</p>
<p><b>ldd</b> does not work with some extremely old a.out programs which were built before <b>ldd</b> support was added to the compiler releases. If you use <b>ldd</b> on one of these programs, the program will attempt to run with <i>argc</i> = 0 and the results will be unpredictable.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pldd/">pldd</a></b>(1), <b><a href="/docs/linux/man/1-sprof/">sprof</a></b>(1), <b>ld.so</b>(8), <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a></b>(8)</p>
