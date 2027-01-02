---
title: "econf_getGroups(3)"
name: "econf_getgroups"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_getgroups/"
description: "econf_getGroups – retrieve all groups from a configuration file"
---

<p>econf_getGroups – retrieve all groups from a configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_getGroups(econf_file *kf, size_t *length, char ***groups);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_getGroups</b>() function retrieves a list of all groups (sections) defined in the configuration file object specified by <i>kf</i>.</p>

<p>Upon successful return, <i>length</i> will contain the number of groups found, and <i>groups</i> will point to a newly allocated array of strings (group names). The memory for this array and the strings within it is allocated by the function and must be freed by the caller using <b>econf_freeArray</b>().</p>
 <h2>RETURN VALUE</h2>
<p>If successful, <b>ECONF_SUCCESS</b> is returned. Otherwise, an error code is returned to indicate the error.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_ARGUMENT_IS_NULL_VALUE</b></p>
<p><br/> The value specified by <i>kf</i>, <i>length</i>, or <i>groups</i> is NULL.</p> <p><b>ECONF_NOGROUP</b></p>
<p><br/> Group not found.</p> <p><b>ECONF_NOMEM</b></p>
<p><br/> Insufficient memory was available to allocate the groups array.</p>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_getKeys</b>(3), <b>econf_freeArray</b>(3), <b>econf_errString</b>(3)</p>
