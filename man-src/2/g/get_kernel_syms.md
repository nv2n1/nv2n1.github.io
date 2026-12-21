---

title: "get_kernel_syms(2)"
name: "get_kernel_syms"
section: "2"
letter: "g"
url: "/docs/linux/man/2-get_kernel_syms/"
description: "get_kernel_syms – retrieve exported kernel and module symbols"
---

<p>get_kernel_syms – retrieve exported kernel and module symbols</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/module.h&gt;
[[deprecated]] int get_kernel_syms(struct kernel_sym *table);</code></pre><h2>DESCRIPTION</h2>
<p><b>Note</b>: This system call is present only before Linux 2.6.</p>
<p>If <i>table</i> is NULL, <b>get_kernel_syms</b>() returns the number of symbols available for query. Otherwise, it fills in a table of structures:</p>

<pre>struct kernel_sym {
    unsigned long value;
    char          name[60];
};
</pre><p>The symbols are interspersed with magic symbols of the form <b>#</b><i>module-name</i> with the kernel having an empty name. The value associated with a symbol of this form is the address at which the module is loaded.</p>
<p>The symbols exported from each module follow their magic module tag and the modules are returned in the reverse of the order in which they were loaded.</p> <h2>RETURN VALUE</h2>
<p>On success, returns the number of symbols copied to <i>table</i>. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>There is only one possible error return:</p>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd><b>get_kernel_syms</b>() is not supported in this version of the kernel.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Removed in Linux 2.6.</p>
<p>This obsolete system call is not supported by glibc. No declaration is provided in glibc headers, but, through a quirk of history, glibc versions before glibc 2.23 did export an ABI for this system call. Therefore, in order to employ this system call, it was sufficient to manually declare the interface in your code; alternatively, you could invoke the system call using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h2>BUGS</h2>
<p>There is no way to indicate the size of the buffer allocated for <i>table</i>. If symbols have been added to the kernel since the program queried for the symbol table size, memory will be corrupted.</p>
<p>The length of exported symbol names is limited to 59 characters.</p>
<p>Because of these limitations, this system call is deprecated in favor of <b><a href="/docs/linux/man/2-query_module/">query_module</a></b>(2) (which is itself nowadays deprecated in favor of other interfaces described on its manual page).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-create_module/">create_module</a></b>(2), <b><a href="/docs/linux/man/2-delete_module/">delete_module</a></b>(2), <b><a href="/docs/linux/man/2-init_module/">init_module</a></b>(2), <b><a href="/docs/linux/man/2-query_module/">query_module</a></b>(2)</p>
