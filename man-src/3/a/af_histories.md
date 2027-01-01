---
title: "af_histories(3)"
name: "af_histories"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_histories/"
description: "af_histories, af_access – AtFS history functions"
---

<p>af_histories, af_access – AtFS history functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
char** af_histories (char *path, char *pattern)
char** af_cachenames (char *path, char *pattern);
int af_access (char *path, char *name, char *type, int mode)</code></pre><h2>DESCRIPTION</h2>
<p><i>af_histories</i> returns a list of source history names from the directory pointed to by <i>path</i>, that match the given <i>pattern</i>. Histories in a directory are represented by at least one version. The pattern must be <a href="/docs/linux/man/1-ed/">ed</a>(1) patterns, processable by <a href="/docs/linux/man/3-re_comp/">re_comp</a>(3) and <a href="/docs/linux/man/3-re_exec/">re_exec</a>(3). The resulting list of af_histories resides in allocated memory. Use <a href="/docs/linux/man/3-free/">free</a>(3) to free the memory for further allocation. af_histories returns an empty list (not a NULL pointer !), when no histories are found.</p>
<p><i>af_cachenames</i> does the same as af_histories but on derived object caches.</p>
<p><i>af_access</i> determines the existence of an object history. If any ASO (any version) with the given <i>path</i>, <i>name</i> and <i>type</i> attributes exists, af_access returns zero, otherwise -1. The <i>mode</i> argument can either be</p>
<dl> 
<dt>AF_CLASS_SOURCE</dt> 
<dd>indicating that only source objects shall be searched or</dd> 
<dt>AF_CLASS_DERIVED</dt> 
<dd>which means that only the derived object cache shall be searched for existence of a matching ASO.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ed/">ed</a>(1), <a href="/docs/linux/man/3-re_comp/">re_comp</a>(3), <a href="/docs/linux/man/3-re_exec/">re_exec</a>(3), <a href="/docs/linux/man/3-free/">free</a>(3)</p> <h2>DIAGNOSTICS</h2>
<p>Upon error, -1 or a null pointer (depending on the return type) is returned and <i>af_errno</i> is set to the corresponding error number.</p>
