---
title: "atCloseExpand(3)"
name: "atcloseexpand"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atcloseexpand/"
description: "atOpenExpand, atReadExpand, atCloseExpand – read version objects with attribute citations expanded atGetWriteName – get bound version name of a version object opened with atOpenExpand"
---

<p>atOpenExpand, atReadExpand, atCloseExpand – read version objects with attribute citations expanded <br/> atGetWriteName - get bound version name of a version object opened with atOpenExpand</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;atfstk.h&gt;
int atOpenExpand(char *version, int expand_busy) ;
int atReadExpand(int desc, char *bufp, int nbytes) ;
void atCloseExpand(int desc) ;
char *atGetWriteName(int desc) ;
extern int atBindError ;
extern char atBindErrorMsg[] ;</code></pre><h2>DESCRIPTION</h2>
<p><i>atOpenExpand</i>, <i>atReadExpand</i>, and <i>atCloseExpand</i> are designed as a nearly plug-compatible replacement for the system calls <i><a href="/docs/linux/man/2-open/">open</a></i>(2), <i><a href="/docs/linux/man/2-read/">read</a></i>(2), and <i><a href="/docs/linux/man/2-close/">close</a></i>(2) for reading of AtFS version objects with attribute citations expanded.</p>
<p><i>atOpenExpand</i> opens the file or AtFS version object <i>version</i> for reading with <i>atReadExpand</i>. <i>Version</i> points to the pathname of a file or AtFS version object. If the flag <i>expand_busy</i> is non-zero, attribute citations are expanded in busy versions also. <i>atOpenExpand</i> returns a descriptor that is valid as argument to successive calls to <i>atReadExpand</i> and <i>atCloseExpand</i>.</p>
<p><i>atReadExpand</i> attempts to read <i>nbytes</i> of data from the object referenced by the descriptor <i>desc</i> into the buffer pointed to by <i>bufp</i>. If <i>desc</i> is zero, <i>atReadExpand</i> reads from the standard input. <i>atReadExpand</i> returns the number of bytes actually read.</p>
<p><i>atCloseExpand</i> frees the resources associated with the descriptor <i>desc</i>.</p>
<p><i>atGetWriteName</i> returns a pointer to the bound version name of the version object for which <i>atOpenExpand</i> returned the descriptor <i>desc</i>.</p> <h2>DIAGNOSTICS</h2>
<p>On error <i>atOpenExpand</i> and <i>atReadExpand</i> return -1 and set <i>errno</i> appropriately. If one of these returns an error and <i>errno</i> is set to ENOMEM, the application may retry the operation, possibly after freeing some memory.</p>
<p>If <i>atOpenExpand</i> returns an error and <i>atBindError</i> has a non-zero value, the string <i>version</i> did not select a version object or not a unique version object. In this case <i>atBindErrorMsg</i> contains an appropriate error message.</p>
<p>Possible Values of errno after a call to <i>atOpenExpand</i>: <br/>
</p>
<dl> 
<dt>ENOMEM</dt> 
<dd>Not enough memory could be allocated.</dd> 
<dt>EMFILE</dt> 
<dd>All available descriptors are in use.</dd>
</dl>
<p>All errno values returned by <i><a href="/docs/linux/man/2-open/">open</a></i>(2) or <i><a href="/docs/linux/man/2-read/">read</a></i>(2).</p>
<p>Possible Values of errno after a call to <i>atReadExpand</i>:</p>
<dl> 
<dt>ENOMEM</dt> 
<dd>Not enough memory could be allocated.</dd> 
<dt>EBADF</dt> 
<dd>Invalid descriptor.</dd>
</dl> <h2>BUGS</h2>
<p>Since <i>atOpenExpand</i> reads the complete contents of <i>version</i> into memory, it fails on very large version objects.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-intro/">intro</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-close/">close</a>(2), <a href="/docs/linux/man/3-errno/">errno</a>(3), atattribute(3), atbind(3).</p>
