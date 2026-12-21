---

title: "uselib(2)"
name: "uselib"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uselib/"
description: "uselib – load shared library"
---

<p>uselib – load shared library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
[[deprecated]] int uselib(const char *library);</code></pre><h2>DESCRIPTION</h2>
<p>The system call <b>uselib</b>() serves to load a shared library to be used by the calling process. It is given a pathname. The address where to load is found in the library itself. The library can have any recognized binary format.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>In addition to all of the error codes returned by <b><a href="/docs/linux/man/2-open/">open</a></b>(2) and <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), the following may also be returned:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The library specified by <i>library</i> does not have read or execute permission, or the caller does not have search permission for one of the directories in the path prefix. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOEXEC</b></dt> 
<dd>The file specified by <i>library</i> is not an executable of a known type; for example, it does not have the correct magic numbers.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>This obsolete system call is not supported by glibc. No declaration is provided in glibc headers, but, through a quirk of history, glibc before glibc 2.23 did export an ABI for this system call. Therefore, in order to employ this system call, it was sufficient to manually declare the interface in your code; alternatively, you could invoke the system call using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p>
<p>In ancient libc versions (before glibc 2.0), <b>uselib</b>() was used to load the shared libraries with names found in an array of names in the binary.</p>
<p>Since Linux 3.15, this system call is available only when the kernel is configured with the <b>CONFIG_USELIB</b> option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ar/">ar</a></b>(1), <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1), <b><a href="/docs/linux/man/1-ldd/">ldd</a></b>(1), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b>ld.so</b>(8)</p>
