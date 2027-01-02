---
title: "econf_freeExtValue(3)"
name: "econf_freeextvalue"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_freeextvalue/"
description: "econf_freeExtValue – free an econf_ext_value structure"
---

<p>econf_freeExtValue – free an econf_ext_value structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf_ext.h&gt;
void econf_freeExtValue(econf_ext_value *val);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_freeExtValue</b>() function is used to free the memory that was dynamically allocated for the <b>econf_ext_value</b> structure pointed to by <i>val</i>, typically obtained from a previous call to <b>econf_getExtValue</b>(3).</p>

<p>All internal members of the structure, including the value string and any associated extended data, are also freed.</p>

<p>If <i>val</i> is <b>NULL</b>, the function does nothing.</p>
 <h2>RETURN VALUE</h2>
<p>The <b>econf_freeExtValue</b>() function returns no value.</p>
 <h2>SEE ALSO</h2>
<p><b>econf_getExtValue</b>(3), <b>econf_freeFile</b>(3), <b>libeconf</b>(7)</p>
