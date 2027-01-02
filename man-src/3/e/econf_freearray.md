---
title: "econf_freeArray(3)"
name: "econf_freearray"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_freearray/"
description: "econf_freeArray – Free an array of type char** created by econf_getGroups() or econf_getKeys()."
---

<p>econf_freeArray – Free an array of type char** created by <b>econf_getGroups()</b> or <b>econf_getKeys()</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
void econf_freeArray(char **array);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_freeArray</b>() function is used to release the memory allocated for an array of strings (<b>char **</b>) returned by a successful call to <b>econf_getGroups</b>(3) and <b>econf_getKeys</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>The <b>econf_freeArray</b>() function returns nothing (<b>void</b>).</p>
 <h2>ERRORS</h2>
<p>This function does not return an error code.</p>
 <h2>SEE ALSO</h2>
<p><b>econf_getGroups</b>(3), <b>econf_getKeys</b>(3), <b>econf_freeArrayP</b>(3), <b>libeconf</b>(3)</p>
