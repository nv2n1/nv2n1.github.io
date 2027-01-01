---
title: "i386_get_ldt(2)"
name: "i386_get_ldt"
section: "2"
letter: "i"
url: "/docs/linux/man/2-i386_get_ldt/"
description: "i386_get_ldt, i386_set_ldt – manage i386 per-process Local Descriptor Table entries"
---

<p><code>i386_get_ldt</code>, <code>i386_set_ldt</code> – manage i386 per-process Local Descriptor Table entries</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;machine/segments.h&gt;
#include &lt;machine/sysarch.h&gt;
int
i386_get_ldt(int start_sel, union descriptor *descs, int num_sels);
int
i386_set_ldt(int start_sel, union descriptor *descs, int num_sels);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>i386_get_ldt</code>() system call returns a list of the i386 descriptors in the current process' LDT. The <code>i386_set_ldt</code>() system call sets a list of i386 descriptors in the current process' LDT. For both routines, <var>start_sel</var> specifies the index of the selector in the LDT at which to begin and <var>descs</var> points to an array of <var>num_sels</var> descriptors to be set or returned.</p>
<p>Each entry in the <var>descs</var> array can be either a segment_descriptor or gate_descriptor and are defined in <code>&lt;i386/segments.h&gt;</code>. These structures are defined by the architecture as disjoint bit-fields, so care must be taken in constructing them.</p>
<p>If <var>start_sel</var> is <i>LDT_AUTO_ALLOC</i>, <var>num_sels</var> is 1 and the descriptor pointed to by <var>descs</var> is legal, then <code>i386_set_ldt</code>() will allocate a descriptor and return its selector number.</p>
<p>If <var>num_descs</var> is 1, <var>start_sels</var> is valid, and <var>descs</var> is NULL, then <code>i386_set_ldt</code>() will free that descriptor (making it available to be reallocated again later).</p>
<p>If <var>num_descs</var> is 0, <var>start_sels</var> is 0 and <var>descs</var> is NULL then, as a special case, <code>i386_set_ldt</code>() will free all descriptors.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>i386_get_ldt</code>() returns the number of descriptors currently in the LDT. The <code>i386_set_ldt</code>() system call returns the first selector set on success. If the kernel allocated a descriptor in the LDT, the allocated index is returned. Otherwise, a value of -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>i386_get_ldt</code>() and <code>i386_set_ldt</code>() system calls will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An inappropriate value was used for <var>start_sel</var> or <var>num_sels</var>.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>The caller attempted to use a descriptor that would circumvent protection or cause a failure.</dd>
</dl> <h2>SEE ALSO</h2>
<p>i386 Microprocessor Programmer's Reference Manual, Intel</p> <h2>WARNING</h2>
<p>You can really hose your process using this.</p>
