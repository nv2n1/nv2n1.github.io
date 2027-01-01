---
title: "af_note(3)"
name: "af_note"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_note/"
description: "af_note – read and modify note attribute"
---

<p>af_note – read and modify note attribute</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
in af_snote (Af_key *aso, char *buf)
char *af_rnote (Af_key *aso)</code></pre><h2>DESCRIPTION</h2>
<p><i>af_snote</i> sets the given text (in <i>buf</i>) as change note of the specified ASO. Text must be null terminated. af_snote requires a lock (see af_lock(3)) set on the specified ASO.</p>
<p><i>Af_rnote</i> returns a pointer to the note attribute of the specified ASO. The note text is returned in memory allocated by <a href="/docs/linux/man/3-malloc/">malloc</a>(3). Use <a href="/docs/linux/man/3-free/">free</a>(3) to make the space available for further allocation.</p> <h2>SEE ALSO</h2>
<p>af_lock(3), <a href="/docs/linux/man/3-free/">free</a>(3)</p> <h2>DIAGNOSTICS</h2>
<p>Upon error, -1 or a nil pointer (depending on the return type) is returned and <i>af_errno</i> is set to the corresponding error number.</p>
