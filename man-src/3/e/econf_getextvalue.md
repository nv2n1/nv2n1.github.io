---
title: "econf_getExtValue(3)"
name: "econf_getextvalue"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_getextvalue/"
description: "econf_getExtValue – get a key's value and extended metadata from a configuration file"
---

<p>econf_getExtValue – get a key's value and extended metadata from a configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
#include &lt;libeconf_ext.h&gt;
econf_err econf_getExtValue(econf_file *key_file, const char *group, const char *key, struct econf_ext_value **value);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_getExtValue</b>() function searches for the specified <i>key</i> within the given <i>group</i> in the parsed configuration file structure <i>key_file</i>. If the key is found, the function returns a pointer to an econf_ext_value structure via the <i>value</i> argument.</p>

<p>The <i>group</i> parameter may be <b>NULL</b> or an empty string for keys in the global section.</p>

<p>The caller is responsible for freeing the returned structure using <b>econf_freeExtValue</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>econf_getExtValue</b>() returns <b>ECONF_SUCCESS</b>.</p>

<p>On error, a non-zero <b>econf_err</b> error code is returned.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_NOKEY</b></p>
<p><br/> The specified key was not found in the given group, or no key was found in the configuration structure at all.</p> <p><b>ECONF_NOMEM</b></p>
<p><br/> Memory allocation failed.</p> <p><b>ECONF_ARGUMENT_IS_NULL_VALUE</b></p>
<p><br/> Given argument is NULL</p> <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_readConfig</b>(3), <b>econf_freeExtValue</b>(3), <b>econf_errString</b>(3)</p>
