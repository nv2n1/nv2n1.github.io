---
title: "econf_getKeys(3)"
name: "econf_getkeys"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_getkeys/"
description: "econf_getKeys – evaluate all keys of a specific group"
---

<p>econf_getKeys – evaluate all keys of a specific group</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_getKeys(econf_file *kf, const char *group, size_t *length, char ***keys);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_getKeys</b>() function retrieves all keys belonging to a specific <i>group</i> from the configuration file object pointed to by <i>kf</i>.</p>

<p>The <i>group</i> parameter specifies the name of the section (group) to be evaluated. If <i>group</i> is <b>NULL</b>, the function retrieves keys that do not belong to any specific group (entries defined at the beginning of the file).</p>

<p>The total number of keys found is stored in the integer pointed to by <i>length</i>.</p>

<p>The names of the keys are stored in a dynamically allocated array of strings, which is returned via the <i>keys</i> pointer. The memory for this array is allocated by the library and should be freed by the caller using <b>econf_freeArray</b>() or an equivalent method when it is no longer needed.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, the function returns <b>ECONF_SUCCESS</b>.</p>

<p>Otherwise, an error value is returned to indicate the error condition.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_ARGUMENT_IS_NULL_VALUE</b></p>
<p><br/> The value specified by <i>kf</i> or <i>keys</i> is <b>NULL</b>.</p> <p><b>ECONF_NOKEY</b></p>
<p><br/> Keys not found.</p> <p><b>ECONF_NOMEM</b></p>
<p><br/> Insufficient memory could be allocated for the return array.</p>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_getGroups</b>(3), <b>econf_freeArray</b>(3), <b>econf_readFile</b>(3), <b>econf_errString</b>(3).</p>
