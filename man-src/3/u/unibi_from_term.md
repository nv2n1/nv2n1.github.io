---
title: "unibi_from_term(3)"
name: "unibi_from_term"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_from_term/"
description: "unibi_from_term – read a terminfo entry for a named terminal"
---

<p>unibi_from_term – read a terminfo entry for a named terminal</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 unibi_term *unibi_from_term(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>This function locates the terminfo file for <i>name</i>, then calls &quot;unibi_from_file&quot;.</p>
<p>It looks in the following places:</p>
<dl> 
<dt>1.</dt> 
<dd>If the environment variable &quot;TERMINFO&quot; is set, it is interpreted as the name of the directory to search for local terminal definitions before checking in the standard place.</dd> 
<dt>2.</dt> 
<dd>Otherwise, &quot;$HOME/.terminfo&quot; is tried.</dd> 
<dt>3.</dt> 
<dd>If that was not successful and &quot;TERMINFO_DIRS&quot; is set, it is interpreted as a colon-separated list of directories to search.</dd> 
<dt>4.</dt> 
<dd>If &quot;TERMINFO_DIRS&quot; is not set, a compiled-in fallback (&quot;unibi_terminfo_dirs&quot;) is used instead.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>See <b>unibi_from_file</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_from_file</b>(3), <b>unibi_terminfo_dirs</b>(3), <b>unibi_destroy</b>(3)</p>
