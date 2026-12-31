---
title: "pack_fclose(3)"
name: "pack_fclose"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_fclose/"
description: "pack_fclose – Closes a stream previously opened. Allegro game programming library."
---

<p>pack_fclose – Closes a stream previously opened. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int pack_fclose(PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Closes the stream `f' previously opened with pack_fopen() or pack_fopen_vtable(). After you have closed the stream, performing operations on it will yield errors in your application (e.g. crash it) or even block your OS.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success. On error, returns an error code which is also stored in `errno'. This function can fail only when writing to files: if the file was opened in read mode, it will always succeed.</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fopen</b>(3alleg4), <b>pack_fopen_vtable</b>(3alleg4), <b>packfile_password</b>(3alleg4), <b>expackf</b>(3alleg4)</p>
