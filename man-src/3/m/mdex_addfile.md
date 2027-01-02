---
title: "mdex_addfile(3)"
name: "mdex_addfile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdex_addfile/"
description: "mdex_add, mdex_addfile, mdex_alias – index data, files and directories"
---

<p>mdex_add, mdex_addfile, mdex_alias – index data, files and directories</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mdex.h&gt;
int mdex_add(mdex_t *mdex, void *data, size_t len, q_t *q, int flags);
int mdex_addfile(mdex_t *mdex, const char *path, q_t *q, int flags);
int mdex_alias(mdex_t *mdex, unsigned char *alias, size_t aliaslen,
               unsigned char *hash, size_t hashlen);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mdex_add</b> function builds a merkle tree from <i>data</i> with length <i>len</i> and adds entries for both the tree and chunks to <i>mdex</i>.</p>
<p>The <b>mdex_addfile</b> function builds a merkle tree from the file or directory at <i>path</i> and adds entries for the trees and chunks to <i>mdex</i>.</p>
<p>The <b>mdex_alias</b> function adds an entry <i>alias</i> of length <i>aliaslen</i> which points to the entry <i>hash</i> of length <i>hashlen</i> which must already exist in <i>mdex</i>.</p>
<p>If <i>q</i> is not NULL, it must point to a queue <i>q_t</i> structure previously initialized with <b>q_init</b>(3). This will be passed through to <b>mtree_build</b>(3) to build the merkle tree. This is normally used in conjunction with a threadpool created with <b>q_pool_create</b>(3) with threads all calling <b>q_job_seek</b>(3).</p>
<p>The <i>flags</i> argument is the bitwise OR of zero of more of the following flags:</p>
<dl> 
<dt><b>MDEX_ALIAS</b></dt> 
<dd>Entry is a pointer to another entry.</dd>
</dl>
<p><b>MDEX_RAND</b> Entry should be sent using random symbols.</p>
<p><b>MDEX_RECURSE</b> Recursively index all files and directories below <i>path</i>. (mdex_addfile)</p>
<p><b>MDEX_MOUNT</b> If set, stay within the same filesystem (i.e., do not cross mount points).</p>
<dl> 
<dt><b>MDEX_SYMLINK</b></dt> 
<dd>Follow symbolic links when recursively indexing.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>These function return zero on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument. Both <i>mdex</i> and <i>hash</i> are required (not NULL), and <i>hashlen</i> &gt; 0.</dd>
</dl>
<p><b>ENOMEM</b> Not enough space/cannot allocate memory (POSIX.1-2001).</p> <h2>SEE ALSO</h2>
<p><b>mdex_init</b>(3), <b>mdex_free</b>(3), <b>mdex_get</b>(3), <b>mdex_put</b>(3), <b>mdex_del</b>(3), <b>mtree_build</b>(3), <b>q_init</b>(3), <b>q_pool_create</b>(3), <b>q_job_seek</b>(3) <b>lc_share</b>(3)</p>
