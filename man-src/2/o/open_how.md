---
title: "open_how(2)"
name: "open_how"
section: "2"
letter: "o"
url: "/docs/linux/man/2-open_how/"
description: "open_how – how to open a pathname"
---

<p>open_how – how to open a pathname</p> <h2>LIBRARY</h2>
<p>Linux kernel headers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/openat2.h&gt;
struct open_how {
    u64  flags;    /* O_* flags */
    u64  mode;     /* Mode for O_{CREAT,TMPFILE} */
    u64  resolve;  /* RESOLVE_* flags */
    /* ... */
};</code></pre><h2>DESCRIPTION</h2>
<p>Specifies how a pathname should be opened.</p>
<p>The fields are as follows:</p>
<dl> 
<dt><i>flags</i></dt> 
<dd>This field specifies the file creation and file status flags to use when opening the file.</dd> 
<dt><i>mode</i></dt> 
<dd>This field specifies the mode for the new file.</dd> 
<dt><i>resolve</i></dt> 
<dd>This is a bit mask of flags that modify the way in which <i>all</i> components of a pathname will be resolved (see <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7) for background information).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Extra fields may be appended to the structure, with a zero value in a new field resulting in the kernel behaving as though that extension field was not present. Therefore, a user <i>must</i> zero-fill this structure on initialization.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-openat2/">openat2</a></b>(2)</p>
