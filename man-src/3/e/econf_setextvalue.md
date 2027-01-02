---
title: "econf_setExtValue(3)"
name: "econf_setextvalue"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_setextvalue/"
description: "econf_setExtValue – set extended value for a key in a configuration file structure"
---

<p>econf_setExtValue – set extended value for a key in a configuration file structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
#include &lt;libeconf_ext.h&gt;
int econf_setExtValue(econf_file *key_file, const char *group, const char *key, const econf_ext_value *value);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_setExtValue</b>() function adds or modifies a key's value in the configuration file structure referenced by <i>key_file</i>. This function allows setting the value using the full <b>econf_ext_value</b> structure, which includes additional metadata such as the file source, comments and line number.</p>

<p>The function cannot be used for setting the value. Values have to be set via econf_set&lt;Type&gt;Value.</p>

<p>The key will be set within the specified <i>group</i>. If <i>group</i> is NULL or an empty string, the key is set in the global section.</p>

<p>The parameters are defined as:</p>

<p><i>key_file</i></p>
<p><br/> A pointer to the <b>econf_file</b> structure where the key/value pair should be modified.</p> <p><i>group</i></p>
<p><br/> The name of the configuration group (section) to which the key belongs.</p> <p><i>key</i></p>
<p><br/> The name of the key to set.</p> <p><i>value</i></p>
<p><br/> A pointer to the <b>econf_ext_value</b> structure containing additional information.</p>  <h2>RETURN VALUE</h2>
<p>On success, <b>econf_setExtValue</b>() returns <b>ECONF_SUCCESS</b>.</p>

<p>On error, a non-zero error number is returned. The function returns a value from the <b>econf_err</b> enumeration.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_NOMEM</b></p>
<p><br/> Memory allocation failed.</p>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_readConfig</b>(3), <b>econf_errString</b>(3).</p>
