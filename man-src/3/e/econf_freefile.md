---
title: "econf_freeFile(3)"
name: "econf_freefile"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_freefile/"
description: "econf_freeFile – free memory allocated for a configuration file object"
---

<p>econf_freeFile – free memory allocated for a configuration file object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
void econf_freeFile(econf_file *key_file);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_freeFile</b>() function releases the memory allocated for the configuration file object specified by <i>key_file</i>.</p>

<p>The <i>key_file</i> parameter is a pointer to the <b>econf_file</b> structure that was previously allocated by functions such as <b>econf_readFile</b>(3), <b>econf_readConfig</b>(3), or <b>econf_newIniFile</b>(3).</p>

<p>After this function is called, the pointer <i>key_file</i> is invalid and should not be accessed.</p>
 <h2>RETURN VALUE</h2>
<p>The <b>econf_freeFile</b>() function returns no value.</p>
 <h2>SEE ALSO</h2>
<p><b>econf_freeFilep</b>(3), <b>econf_readFile</b>(3), <b>econf_readConfig</b>(3), <b>econf_newIniFile</b>(3), <b>libeconf</b>(3)</p>
