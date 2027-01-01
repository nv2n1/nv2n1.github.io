---
title: "kldsym(2)"
name: "kldsym"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kldsym/"
description: "kldsym – look up address by symbol name in a KLD"
---

<p><code>kldsym</code> – look up address by symbol name in a KLD</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/linker.h&gt;
int
kldsym(int fileid, int cmd, void *data);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>kldsym</code>() system call returns the address of the symbol specified in <var>data</var> in the module specified by <var>fileid</var>. If <var>fileid</var> is 0, all loaded modules are searched. Currently, the only <var>cmd</var> implemented is <code>KLDSYM_LOOKUP</code>.</p>
<p>The <var>data</var> argument is of the following structure:</p> <pre>struct kld_sym_lookup {
    int         version;        /* sizeof(struct kld_sym_lookup) */
    char        *symname;       /* Symbol name we are looking up */
    u_long      symvalue;
    size_t      symsize;
};</pre> <p>The <var>version</var> member is to be set by the code calling <code>kldsym</code>() to <code>sizeof</code>(<var>struct kld_sym_lookup</var>). The next two members, <var>version</var> and <var>symname</var>, are specified by the user. The last two, <var>symvalue</var> and <var>symsize</var>, are filled in by <code>kldsym</code>() and contain the address associated with <var>symname</var> and the size of the data it points to, respectively.</p> <h2>RETURN VALUES</h2>
<p>The <code>kldsym</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>kldsym</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Invalid value in <var>data-&gt;version</var> or <var>cmd</var>.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The <var>fileid</var> argument is invalid, or the specified symbol could not be found.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kldfind(2), kldfirstmod(2), kldload(2), kldnext(2), kldunload(2), modfind(2), modnext(2), modstat(2), kld(4)</p> <h2>HISTORY</h2>
<p>The <code>kldsym</code>() system call first appeared in FreeBSD 3.0.</p>
